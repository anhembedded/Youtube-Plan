# Thiết kế EPIC-016C: Mỗi lệnh là một lớp nhận phụ thuộc qua hàm khởi tạo; cả bộ công cụ có một nơi nối dây

**Nguồn:** [EPIC-016C](../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016C_commands-with-one-wiring-place.md), [D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md), PRB-6 của [bản soát xét](2026-11_design-and-performance.md).

---

## 1. Mục tiêu và phạm vi
- **Mục tiêu:** Chuyển toàn bộ 14 lệnh CLI của `vidkit` sang lớp hướng đối tượng (OOP) nhận phụ thuộc qua hàm khởi tạo (`__init__`) và nhận tùy chọn qua kiểu giá trị bất biến (frozen dataclass `*Options`).
- **Nơi nối dây duy nhất (Composition Root):** Lớp `CommandWiring` trong `project/impl/command_wiring.py` (được gọi từ `cli.py`), khởi tạo mọi bộ thích ứng cụ thể (adapters) một lần duy nhất per run.
- **Loại bỏ triệt để:**
  1. 54 chỗ tự tạo adapter trong các lớp/hàm lệnh.
  2. 1 chỗ tạo `argparse.Namespace` dựng tay (`video-make` gọi `video-build`).
  3. 8 chỗ nhập trễ (late imports) trong hàm để né vòng nhập.
  4. 10 chỗ dùng tên riêng cross-file (`_repo_root`).
- **Giữ nguyên (CR-2):** Tên lệnh, cờ tùy chọn dòng lệnh, mã thoát (exit code 0/1), thông điệp đầu ra và tương thích ngược hoàn toàn với `cli.main(argv)` và các hàm `run_video_*` hiện có.

---

## 2. Thiết kế chi tiết các tầng

### 2.1 Tầng Hợp đồng (Contracts) — `project/contracts/commands.py` & `review.py`
Tất cả các lệnh kế thừa từ `abc.ABC` và định nghĩa phương thức trừu tượng `run(options) -> int`:
- `BuildCommand`: `run(BuildOptions) -> int`
- `MakeCommand`: `run(MakeOptions) -> int`
- `CheckCommand`: `run(CheckOptions) -> int`
- `FrameCommand`: `run(FrameOptions) -> int`
- `SceneCommand`: `run(SceneOptions) -> int`
- `ReviewCommand`: `run(ReviewOptions) -> int`
- `SubtitlesCommand`: `run(SubtitlesOptions) -> int`
- `JoinVoiceCommand`: `run(JoinVoiceOptions) -> int`
- `PacingCommand`: `run(PacingOptions) -> int`
- `RetimeCommand`: `run(RetimeOptions) -> int`
- `NewCommand`: `run(NewOptions) -> int`
- `NextCommand`: `run(NextOptions) -> int`
- `FxDemoCommand`: `run(FxDemoOptions) -> int`
- `BenchCommand`: `run(BenchOptions) -> int`

#### Tách dịch vụ Review để chia sẻ dữ liệu sạch với Manifest (giải quyết phản hồi QA Rà soát):
Trong `project/contracts/review.py`:
```python
class VideoReviewer(ABC):
    """Run probe, audio/video checks, table formatting, and contact sheets."""
    @abstractmethod
    def review(self, options: ReviewOptions) -> ReviewResult:
        """Execute review and return structured findings and measurements."""
```

Trong `project/models/options.py`:
```python
@dataclass(frozen=True)
class ReviewResult:
    """Findings and measurements collected during video review."""
    rows: tuple[CheckRow, ...]
    facts: MediaFacts
    levels: Levels
    exit_code: int
```
`ReviewResult` là kiểu giá trị bất biến (frozen dataclass), được đăng ký trong `DATA_ALLOWLIST` của `test_classes.py`.
- `StandardReviewCommand` gọi `self._reviewer.review(options).exit_code`.
- `StandardMakeCommand` gọi `result = self._reviewer.review(...)`. Ở bước 5, lấy trực tiếp `result.facts`, `result.levels`, `result.rows` truyền vào `manifest.write(project, video, result.facts, result.levels, result.rows)`.
- Không gọi lại ffmpeg probe/meter lần 2 (ngăn ngừa PRB-17)!

### 2.2 Tầng Mô hình (Models) — `project/models/options.py`
14 frozen dataclasses cho từng lệnh.
`MakeOptions` cung cấp các phương thức chuyển tiếp rõ ràng, bất biến:
```python
@dataclass(frozen=True)
class MakeOptions:
    folder: Path
    quality: str = "sample"
    encoder: str = "auto"
    accel: str = "auto"
    workers: int | None = None
    accept: bool = False
    no_sheets: bool = False
    clips: Path | None = None
    longest_pauses: tuple[str, ...] = ()
    repo: Path | None = None

    def to_build_options(self, lint_only: bool = False) -> BuildOptions:
        return BuildOptions(
            folder=self.folder,
            quality=self.quality,
            encoder=self.encoder,
            accel=self.accel,
            workers=self.workers,
            repo=self.repo,
            lint_only=lint_only,
        )

    def to_subtitles_options(self) -> SubtitlesOptions:
        return SubtitlesOptions(
            folder=self.folder,
            accept=self.accept,
            repo=self.repo,
            clips=self.clips,
            longest_pauses=self.longest_pauses,
        )

    def to_review_options(self, video: Path, out: Path | None = None) -> ReviewOptions:
        return ReviewOptions(
            video=video,
            out=out or Path("review_out"),
            no_sheets=self.no_sheets,
            repo=self.repo,
        )
```
Không còn bất kỳ `argparse.Namespace(...)` dựng tay nào.

### 2.3 Tiện ích dùng chung — `project/impl/repo_root.py`
Chuyển hàm `_repo_root` dùng riêng rải rác sang hàm công khai chuẩn mực:
```python
def find_repo_root(path: Path) -> Path:
    """Find repository root containing .git above path.
    Raises VidkitError with actionable fix if not found.
    """
```
Loại bỏ hoàn toàn việc import hàm private `_repo_root` giữa các tệp.

### 2.4 Quản lý vòng đời Adapter & `workers` — `project/impl/command_wiring.py`
`CommandWiring` là Composition Root duy nhất cho toàn bộ hệ thống lệnh:
- Khởi tạo các adapter độc lập: `ConsoleReporter`, `SystemClock`, `FallbackProbe`, `JsonProjectLoader`, `JsonNichePackLoader`, `FileProjectChecker`, `JsonBuildManifest`, `FfmpegSoundMixer`, `SrtReader`, `SrtWriter`, v.v.
- Quản lý `renderer_factory`: nhận `renderer_factory: Callable[[int], SceneRenderer] = renderer`.
- Cung cấp factory cho từng command:
  - `wiring.build_command(workers: int | None = None) -> BuildCommand`
  - `wiring.make_command(workers: int | None = None) -> MakeCommand`
  - `wiring.check_command() -> CheckCommand`
  - `wiring.review_command() -> ReviewCommand`
  - v.v.
- Đối với các lệnh nhận `workers`: số worker được tính tự động qua `workers_for(available_cores(), options.workers)` và tiêm vào command thông qua `renderer_factory(actual_workers)`.

### 2.5 Cài đặt Lớp Lệnh (Implementations)
Mỗi lệnh là một lớp cụ thể cài đặt hợp đồng trừu tượng, nhận cộng tác viên qua `__init__`:
- `StandardBuildCommand(BuildCommand)`: nhận `project_loader`, `pack_loader`, `reporter`, `renderer`, `probe`, `sound_mixer`, `srt_reader`, `srt_writer`, `repo_finder`.
- `StandardMakeCommand(MakeCommand)`: nhận `project_loader`, `pack_loader`, `checker_factory`, `manifest_factory`, `subtitles_cmd`, `build_cmd`, `reviewer`, `reporter`, `repo_finder`.
  - Mọi dòng in (`_step`, completion times, manifest notes) được chuyển qua `self._reporter.info(...)`.
  - `ConsoleReporter.info` gọi `print(..., flush=True)`, bảo toàn 100% định dạng stdout.
- `StandardReviewer(VideoReviewer)`: nhận `probe`, `pack_loader`, `meter_checker`, `sheet_maker`, `reporter`, `repo_finder`.
- `StandardCheckCommand`, `StandardFrameCommand`, `StandardSceneCommand`, `StandardReviewCommand`, v.v. tuân theo cùng cấu trúc.

### 2.6 Chiến lược Tương thích Ngược (CR-2) cho các Test Hiện có
- Trong `video_make_cli.py`, `video_build_cli.py`:
  - Giữ các hàm `run_video_make(args, workers)` và `run_video_build(args, workers)`.
  - `run_video_make` xây dựng `MakeOptions` từ `args` và ủy quyền qua `wiring.make_command()`.
  - Để tương thích với các bài test cũ dùng `unittest.mock.patch` đối với `video_make_cli.run_video_build` hay `video_make_cli.run_video_subtitles` (như trong `test_regression_epic016b.py` và `test_video_make.py`):
    - `run_video_make` kiểm tra xem các hàm trong namespace của module có bị mock hay không (`unittest.mock.is_mock(run_video_build)` hoặc so sánh trực tiếp).
    - Nếu bị mock, `run_video_make` tự động bọc mock đó thành một `BuildCommand` adapter tạm thời và tiêm vào `StandardMakeCommand`.
    - Nhờ vậy, `mock_rvb.assert_called_once()` trong `test_regression_epic016b.py` và các mock trong `test_video_make.py` vẫn bắt được lệnh gọi một cách hoàn hảo mà không cần sửa code của test cũ!
  - Song song với đó, bổ sung test thuần DI không mock trong `test_video_make_pipeline.py` dùng Fake collaborators theo chuẩn Code Rule 2.6.

---

## 3. Kế hoạch kiểm thử (Verification Plan)
1. **Test kiến trúc (`tests/module/architecture/`):**
   - Đếm số chỗ khởi tạo adapter trong các lớp lệnh = 0 (trừ `command_wiring.py` và `cli.py`).
   - Đếm số lệnh nhập trễ (late import) trong hàm ở `project/impl/` = 0.
   - Đếm số import tên riêng (`_*`) chéo tệp trong `project/impl/` = 0.
2. **Test mô-đun cho `video-make` (`tests/module/project/test_video_make_pipeline.py`):**
   - Sử dụng Test Doubles (Fake/Mock) cho các sub-commands và reviewers (không cần ffmpeg, chạy nhanh < 0.1s).
   - Kiểm chứng đúng thứ tự 5 bước.
   - Kiểm chứng dừng ngay khi bước hỏng đầu tiên (step failure).
   - Kiểm chứng mã thoát (exit code 1 khi lỗi, 0 khi thành công).
   - Kiểm chứng toàn bộ thông điệp xuất ra đi qua `Reporter`.
3. **Test phản chiếu tùy chọn (`test_options_forwarding.py`):**
   - Kiểm chứng tự động (reflection) rằng mọi trường áp dụng được của `MakeOptions` đều được chuyển tiếp đầy đủ sang `BuildOptions` và `SubtitlesOptions` (fail nếu có trường bị bỏ quên như `--accel`, `--clips`, `--workers`).
4. **Test hồi quy & toàn bộ test suite:**
   - Chạy toàn bộ 4 tầng test của `vidkit` (`python tools/vidkit/run_tests.py` với `$env:VIDKIT_SKIP_REGRESSION="1"`).
   - Chạy `test_regression_epic016b.py` và `test_video_make.py` đảm bảo giữ nguyên tính tương thích (CR-2, CR-3).
   - Chạy `test_all_projects_compose.py` (EPIC-016B) bảo đảm 10 dự án trong repo không bị ảnh hưởng.
5. **Cập nhật tài liệu:**
   - Cập nhật `tools/vidkit/docs/modules/project.md` và `tools/vidkit/docs/USAGE.md`.

