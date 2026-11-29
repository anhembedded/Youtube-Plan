# EPIC-029E — Giản đồ JSON, `KEYS.md` và lệnh `video-describe` sinh ra từ danh mục; USAGE §4 trỏ tới chúng

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — hai bộ sinh theo luật đã viết; một lệnh theo mẫu lệnh có sẵn.
**Readiness:** Blocked — chờ [EPIC-029D](EPIC-029D_review-a-to-c.md) (danh mục đã rà); owner đã duyệt `project.DescribeOptions` (Q-038, SRC-522).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢
**Size:** M
**Epic:** [EPIC-029](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-029C, EPIC-029D; Q-038 (đã duyệt); [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) §3.3

---

## 1. Context and problem

### 1.1 Context
D-178 §3.3. AI và trình soạn thảo cần giản đồ để kiểm kiểu khi đang viết; người cần một bảng khóa đúng với mã.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bảng khóa ở USAGE §4 lệch mã | Viết tay | VK-98 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) | §3.3 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/models/scene_keys.py` | danh mục | Authoritative | sau D |
| `tools/vidkit/vidkit/project/impl/video_new_cli.py` | mẫu một lệnh (`add_*_arguments`, lớp `Standard*Command`, `run_video_*`) | Reference | `27711f60` |
| `tools/vidkit/vidkit/project/contracts/commands.py`, `project/models/options.py` | mẫu cổng lệnh và `*Options` | Reference | `27711f60` |
| `tools/vidkit/vidkit/project/impl/cli.py` | đăng ký lệnh | Authoritative | theo commit của task trước |
| `tools/vidkit/docs/USAGE.md` §4 | bảng `\| Mã \| Khóa \|` | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** `project/impl/scene_schema.py` (mới); lệnh `video-describe` (`project/impl/video_describe_cli.py` mới, cổng `DescribeCommand` trong `commands.py`, `DescribeOptions` trong `options.py`, mục `DATA_ALLOWLIST`); tệp sinh ra `tools/vidkit/docs/schema/scenes.schema.json`, `scene.schema.json`, `tools/vidkit/docs/fx/KEYS.md`; test `tests/module/project/test_scene_schema.py`; USAGE §2 (hàng lệnh) và §4; `docs/fx/README.md` (liên kết `KEYS.md`).
- **Out-of-scope:** kiểm `scenes.json` bằng giản đồ (bộ đọc làm việc đó).
- **Invariants to preserve:** không thêm gói; tệp sinh ra ổn định (cùng danh mục cho cùng byte); các gạch đầu dòng của USAGE §4 giữ nguyên chữ.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không lệch | Test sinh lại và so byte ba tệp | PRB-1 |
| CR-2 | Đúng | 21 `scenes.json` thật hợp giản đồ theo một bộ kiểm nhỏ trong test (chỉ `type`, `enum`, `items`, `properties`, `allOf`/`if`/`then`, `anyOf`, `$ref` nội bộ) | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-describe FX-03` in bảng khóa của FX-03; `--all --markdown` in `KEYS.md`; `--schema <thư mục>` ghi hai giản đồ. (CR-1)
- [ ] 2. Ba tệp sinh ra nằm trong Git; test so byte xanh. (CR-1)
- [ ] 3. 21 dự án thật hợp giản đồ (CR-2).
- [ ] 4. USAGE §4 thay bảng khóa bằng liên kết `KEYS.md` và `video-describe`; `scenes.json` có thể khai `"$schema"` trỏ tới `scenes.schema.json` (ghi ở USAGE). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-178 §3.3.
- **Rationale:** D-178 §2.
- **Decision / authority reference:** [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `scene_schema.py` | `KIND_SCHEMAS`: hàm `kind_schema(kind) -> dict` (`number` → `{"type": "number"}`, `integer` → `{"type": "integer"}`, `rgb` → mảng 3 `integer` 0..255, `box` → mảng 4 `number`, `point` → mảng 2 `number`, `moment` → `anyOf` [number, `{"const": "end"}`, object có `say` (string, bắt buộc) và `plus` (number), object có `scene` (string) và `at`], `span` → mảng 2 `$ref moment`, `list` → `{"type": "array"}`, `object` → `{"type": "object"}`, `any` → `{}`); `property(k)` = `{"anyOf": [kind_schema(k.kind) (+ "enum": choices), {"$ref": "#/$defs/lang"}], "description": k.doc}` (+ `"default"` nếu có) | Có hàm |
| 2 | `scene_schema.py` | `scene_schema()`: object với `properties` từ `SCENE_KEYS`; `layers.items` = object `properties` từ `COMMON_LAYER_KEYS` + `allOf` một khối `if/then` mỗi FX; `cameras` là object có `additionalProperties` = camera; `sfx`, `music`, `title`, `subtitle` theo bảng. `scene_file_schema()`: `$schema` draft 2020-12, `properties` từ `TOP_KEYS`, `scenes.items` = `anyOf` [`$ref scene`, object `include` (string, bắt buộc) + `comment`]; `$defs` gồm `lang` (`{"type": "object", "required": ["$lang"]}`), `moment`, `scene` | Hai giản đồ |
| 3 | `video_describe_cli.py` | Lệnh theo mẫu `video-new`: `video-describe [FX-nn ...] [--all] [--markdown] [--schema DIR] [--json]`. Chữ: mỗi FX một bảng `key  kind  default  meaning`. `--markdown`: `# Khóa của các hiệu ứng (sinh từ danh mục, không sửa tay)`, rồi mỗi FX một `## FX-nn` và bảng Markdown 4 cột. `--schema`: ghi `scenes.schema.json`, `scene.schema.json` bằng `json.dumps(indent=2, ensure_ascii=False, sort_keys=True) + "\n"`, `record_output("schema", ...)` nếu EPIC-030A đã có. FX không biết: lỗi `VidkitError` có `fix` liệt kê mã | Lệnh chạy |
| 4 | `options.py`, `commands.py`, `test_classes.py`, `cli.py` | `DescribeOptions` (frozen: `effects: tuple[str, ...]`, `all: bool`, `markdown: bool`, `schema: Path \| None`); cổng `DescribeCommand(ABC)` với `run(options) -> int`; `DATA_ALLOWLIST` thêm `"project.DescribeOptions": "immutable value (EPIC-029, VK-98; owner Q-038)"`; đăng ký lệnh ở `_add_video_commands` và `_run_video_command` | Đăng ký |
| 5 | Tệp sinh ra | Từ `tools/vidkit`: `python -m vidkit video-describe --schema docs/schema`; `python -m vidkit video-describe --all --markdown > docs/fx/KEYS.md` (UTF-8, dòng Unix) | Ba tệp |
| 6 | `test_scene_schema.py` | `test_generated_files_are_up_to_date` (sinh vào thư mục tạm, so byte với ba tệp trong Git; thông báo nêu lệnh ở bước 5); `test_real_projects_match_the_schema` (bộ kiểm nhỏ như CR-2, viết trong test, chạy trên 21 dự án đã `localize`); `test_describe_unknown_effect_names_the_known_ones` | 3 test xanh |
| 7 | USAGE §4 | Thay bảng `\| Mã \| Khóa \|` bằng: một câu "Khóa, kiểu và mặc định của từng hiệu ứng: `KEYS.md` (`fx/KEYS.md`), hay `vidkit video-describe FX-nn`. Giản đồ cho trình soạn thảo: `docs/schema/scenes.schema.json` (khai `"$schema"` ở đầu `scenes.json`)."; trước khi xóa, chắc rằng mỗi câu hướng dẫn trong bảng cũ (không phải tên khóa) đã có trong `doc` của danh mục hay trong một gạch đầu dòng của §4 | USAGE ngắn lại |
| 8 | USAGE §2 | Hàng `video-describe` | Có |
| 9 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** một dự án thật không hợp giản đồ ở bước 6 vì một dạng giá trị hợp lệ mà giản đồ chưa có: sửa `kind_schema` cho nhận dạng đó (không sửa dự án), ghi vào Notes. Một câu hướng dẫn của bảng cũ không có chỗ trong `doc` (quá dài): chuyển thành gạch đầu dòng ở §4.
- **Stop conditions:** cần thêm gói.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/scene_schema.py`, `video_describe_cli.py`; `contracts/commands.py`, `models/options.py`, `impl/cli.py` | Mới, đăng ký |
| `tools/vidkit/docs/schema/*.json`, `tools/vidkit/docs/fx/KEYS.md` | Sinh ra |
| `tools/vidkit/tests/module/project/test_scene_schema.py`, `tests/module/architecture/test_classes.py` | Test, ngoại lệ |
| `tools/vidkit/docs/USAGE.md` §2, §4; `docs/fx/README.md` | Trỏ tới tệp sinh ra |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m vidkit video-describe FX-03` (trong `tools/vidkit`) | Bảng khóa FX-03 | Not done | Not done |
| 2, 3 | `python -m unittest tests.module.project.test_scene_schema -v` | 3 OK | Not done | Not done |
| 4 | Đọc USAGE §4 | Có liên kết, không còn bảng khóa | Not done | Not done |
| — | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-029H](EPIC-029H_review-e-to-g.md).

## Notes (written when done)
