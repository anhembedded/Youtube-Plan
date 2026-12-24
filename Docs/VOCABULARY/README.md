# Vocabulary (Từ điển thuật ngữ dự án)

Mỗi thuật ngữ có một cách viết (tiếng Anh) và một ngữ nghĩa thống nhất trong toàn bộ dự án. Các thuật ngữ không dịch sang tiếng Việt mà giữ nguyên tiếng Anh trong các tài liệu dự án để đảm bảo tính chuẩn xác kỹ thuật.

## 1. Channel và Content
| Thuật ngữ | Ý nghĩa trong dự án |
| :--- | :--- |
| **Source story** | Câu chuyện gốc tìm thấy trên social media Trung Quốc (Zhihu, Douyin, Bilibili) làm cơ sở cho video. Chỉ dùng làm ý tưởng kịch bản (Clarify C1). |
| **Remake Asset** | Mô hình xây dựng tài sản số dài hạn: video mới được tạo ra từ cốt truyện ý tưởng, với original script, AI voice và hình ảnh tự tạo/licensed. Tuyệt đối không re-upload footage gốc. |
| **Churn & Burn** | Mô hình re-up video ngắn (Douyin/Kuaishou) lồng tiếng tốc độ cao để hốt tiền AdSense nhanh trước khi kênh bị quét/ban, sau đó đổi tài khoản khác. |
| **Faceless Channel** | Kênh YouTube không lộ mặt người sáng tạo, sử dụng AI voiceover, tư liệu hình ảnh AI hoặc motion graphics để kể chuyện. |
| **Cold Start** | Giai đoạn khởi động kênh từ số 0 (tháng 1–3) khi thuật toán YouTube chưa xác định được tệp khán giả mục tiêu, lượt view thường flatline (<100 view/video). |
| **Niche** | Ngách nội dung chuyên biệt mà channel xuất bản (ví dụ: Zhihu drama, Kỳ án có thật), nhắm đến một tệp khán giả nhất định. |
| **Long video** | Video dài từ 8 đến 15+ phút xuất bản trên feed chính của channel, phục vụ tích luỹ watch hours và chèn mid-roll ads. |
| **Loạt thử (test batch)** | Một loạt video ngắn của một ngách, cùng định dạng (e.g. 20 video trong 6–8 tuần), đăng trên nhiều nền tảng để kiểm chứng ngách bằng KPI-1 đến KPI-8. Dùng chung cho mọi ngách ([Chiến lược kiểm chứng](../Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md), D-012). |
| **Giai đoạn 1 / Giai đoạn 2** | Giai đoạn 1: kiểm chứng một ngách bằng loạt thử (Clarify O5, AC6). Giai đoạn 2: kênh YouTube đạt ngưỡng kiếm tiền (O1, AC1). Video dài, podcast làm sau giai đoạn 2. |
| **Đăng chéo (cross-post)** | Đăng cùng một video tự làm lên nhiều nền tảng. Khác re-up, là đăng lại video của người khác. |
| **Shorts** | Định dạng video ngắn dọc (<60 giây) của YouTube, dùng làm phễu kéo sub và nhận diện thương hiệu. |
| **AI voice / TTS** | Giọng đọc thuyết minh tự động được tạo bởi các công cụ Text-to-Speech (ElevenLabs, Edge-TTS, CapCut TTS). |
| **Hook** | Phần mở đầu 15–30 giây đầu tiên của video, tạo mâu thuẫn hoặc điểm cao trào để giữ chân người xem không lướt qua. |
| **BGM (Background Music)** | Nhạc nền trong video; phải được mix thấp hơn giọng đọc từ -15dB đến -20dB để đảm bảo độ rõ của lời thoại. |
| **LUFS** | Đơn vị đo độ lớn âm thanh tiêu chuẩn; narration của video thường chuẩn hóa ở mức -14 LUFS theo khuyến nghị của YouTube. |
| **Editorial interpretation (diễn giải biên tập)** | Bước giữa dữ kiện và kịch bản của một video: sáu câu hỏi (phát hiện cốt lõi, insight trung tâm, căng thẳng trí tuệ, ranh giới bằng chứng, câu mời người xem, kết nối với Tuyên ngôn), ghi ở mục 1b của kịch bản (D-063) |
| **Editorial Manifesto (Tuyên ngôn Biên tập)** | Cam kết và nguyên tắc của kênh Objects of Asia, trong đó có "thà để ngỏ một câu hỏi còn hơn đưa ra câu trả lời mà bằng chứng không bảo vệ được" (`CH-13`) |
| **The Artifact Showdown** | Định dạng thử của kênh: hai hoặc ba hiện vật cùng thời, cùng loại hoặc cùng chức năng cạnh nhau để người xem chọn; kênh không phán xử thay người xem (`CH-14`, D-064) |
| **CED-01 / Visual Realization Profile** | CED-01 là chuẩn đề xuất Cinematic Editorial 2D, định nghĩa cách thể hiện hình/chuyển động, tách biệt định dạng Short/Long. Chính sách skeletal-free đã được D-181 chấp thuận; hiệu chỉnh sản xuất còn chờ pilot ([CED-01](../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md)). |
| **Master frame / Master keyframe** | Khung hình hoàn chỉnh làm chuẩn bố cục, phối cảnh, ánh sáng và nhận diện khi tạo/ghép các lớp; phương pháp triển khai đang được đề xuất và kiểm định trong [PRO-012](../../Tasks/proposal/PRO-012.md). |
| **Production route / Motion recipe** | Production route là cách có asset cho shot; motion recipe là tổ hợp kỹ thuật camera/layer/FX/sound có thể chỉnh theo ý đồ. Hai khái niệm đang được thiết kế trong [PRO-012](../../Tasks/proposal/PRO-012.md), không phải hai hệ quality gate mới. |

| **Knowledge Engine** | Tổ chức điều người xem cần hiểu, bằng chứng và giới hạn; định nghĩa chuẩn tại WORKFLOW_01 (D-190). |
| **Entertainment Engine** | Thiết kế niềm vui theo dõi qua khám phá, kỳ vọng, cảm xúc, vẻ đẹp, cá tính hoặc humor phù hợp ngách; không đồng nghĩa quota câu đùa (D-190). |
| **Narrative Engine** | Động lực làm hành trình tiến triển, kết nối Knowledge Engine và Entertainment Engine; không chỉ là bảng phân loại kiến thức (D-190). |
| **Edutainment** | Định vị AMN-14 kết hợp giá trị hiểu biết với trải nghiệm thưởng thức, giữ tiêu chuẩn bằng chứng (D-190). |

| **Knowledge Architecture** | Cấu trúc kiến thức nội bộ dùng nghiên cứu/kiểm chứng; không mặc định là trình tự kể (D-192). |
| **Discovery Architecture** | Thứ tự khán giả quan sát, suy luận, kiểm lời giải và thay đổi nhận thức trong hồ sơ hiện có; không phải engine/tầng/quy trình mới (D-192). |
| **Guided Discovery** | Hướng kể AMN-14: kỹ sư dẫn người xem cùng kiểm lời giải, mô hình hình thành dần khi có ích; không giả thí nghiệm/phát hiện hoặc ép mọi tập theo một công thức (D-192). |

## 2. Thuật ngữ YouTube & Kiếm tiền (Monetization)
| Thuật ngữ | Ý nghĩa trong dự án |
| :--- | :--- |
| **YouTube Partner Program (YPP)** | Chương trình Đối tác YouTube chia sẻ doanh thu quảng cáo cho channel khi đạt đủ ngưỡng điều kiện và vượt qua xét duyệt (SRC-3). |
| **Qualified watch hours** | Số giờ xem hợp lệ trên các video dài công khai; lượt xem Shorts, video riêng tư, unlisted hoặc chạy ads không được tính (SRC-3). |
| **Reused content** | Chính sách nội dung tái sử dụng của YouTube: nội dung lấy từ nguồn khác mà không có sự biên tập/bình luận mang tính sáng tạo đáng kể; không được bật kiếm tiền (SRC-5). |
| **Inauthentic content** | Chính sách nội dung không trung thực/hàng loạt (tên cũ là "repetitious content"): nội dung sản xuất hàng loạt bằng template tự động hoặc AI rác; không được bật kiếm tiền (SRC-5). |
| **Copyright claim / Content ID** | Khiếu nại bản quyền tự động qua hệ thống Content ID, có thể chặn video hoặc chuyển doanh thu cho chủ sở hữu bản quyền. |
| **Copyright strike** | Gậy bản quyền trực tiếp từ chủ sở hữu; kênh tích lũy đủ 3 gậy trong 90 ngày sẽ bị xóa sổ vĩnh viễn (channel termination). |
| **Estimated Earnings** | Doanh thu ước tính hiển thị trên YouTube Studio theo thời gian thực; chưa thể rút và có thể bị khấu trừ do traffic ảo. |
| **Finalized Balance** | Số dư doanh thu chính thức được Google đối soát và chuyển vào tài khoản AdSense từ ngày 7 đến ngày 12 hàng tháng. |
| **Payment withholding / Clawback** | Hành vi Google đóng băng, giữ lại tiền chưa thanh toán hoặc thu hồi hoàn tiền cho nhà quảng cáo khi kênh bị terminated (SRC-16, SRC-17). |
| **CTR (Click-Through Rate)** | Tỷ lệ phần trăm người xem nhấp vào video sau khi nhìn thấy thumbnail trên trang chủ hoặc tìm kiếm. |
| **APV (Average Percentage Viewed)** | Tỷ lệ phần trăm thời lượng trung bình mà khán giả xem video; chỉ số quyết định thuật toán có đề xuất tiếp hay không. |
| **RPM (Revenue Per Mille)** | Doanh thu thực tế kênh nhận được trên mỗi 1.000 lượt xem (sau khi YouTube đã trừ phần chia sẻ). |

## 3. Thuật ngữ Quản lý dự án (Project Management)
| Thuật ngữ | Ý nghĩa trong dự án |
| :--- | :--- |
| **The owner** | Chủ sở hữu dự án duy nhất (`Nathan Tran`, SH-1), người phê duyệt toàn bộ gate và quyết định cốt lõi một mình (Clarify C7). Xem [Stakeholders](../Project-Management/Stakeholders.md). |
| **Charter** | Văn bản hiến chương dự án ([Clarify](../Project-Management/Initiation-phase/Clarify/Clarify.md)), định nghĩa vấn đề, mục tiêu, deliverables, ràng buộc và tiêu chí nghiệm thu. |
| **Gate** | Điểm chốt kiểm soát ở cuối mỗi giai đoạn (Clarify, Discover, De-risk, Plan, Implement, Validate). Phải có approval của owner mới qua giai đoạn tiếp theo. |
| **Triple Constraint** | Tam giác ràng buộc quản lý dự án gồm Scope/Quality, Cost (ngân sách C2) và Time (thời gian hàng tuần C3, deadline C4). |
| **Growth model** | Mô hình chuỗi tín hiệu tăng trưởng video: Impressions → CTR → Watch time & Retention → Recommendations → Subscribers & Watch hours (Clarify G7). |
| **Source register** | Danh mục đăng ký nguồn dữ liệu chính thức (SRC-n) tại [Docs/README.md](../README.md#7-source-register). |
| **Assumption log** | Nhật ký theo dõi các giả định (A-n) và trạng thái kiểm chứng tại [Docs/README.md](../README.md#6-assumption-log). |
| **Pilot video** | Video sản xuất thử nghiệm đầu tiên từ A-Z để đo đạc thời gian thực tế, chi phí và chất lượng trước khi sản xuất hàng loạt. |
| **Spike** | Thử nghiệm có giới hạn thời gian (time-box) nhằm giải quyết một ẩn số kỹ thuật cụ thể (S-n). |
| **Grey area** | Điểm chưa ngã ngũ trong Clarify (G-n), cần giải quyết bằng dữ liệu ở các giai đoạn sau. |
| **Epic** | Một nhóm các công việc lớn hướng tới một outcome đo lường được (EPIC-nnn). |
| **Proposal** | Đề xuất bổ sung scope hoặc thay đổi quy trình cần owner phê duyệt (PRO-nnn). |

## 4. Thuật ngữ bộ công cụ dựng video (vidkit)
Bộ công cụ nằm ở [`tools/vidkit/`](../../tools/vidkit/docs/README.md) (D-067). Mỗi thuật ngữ giữ cách viết dưới đây trong mọi tài liệu của bộ công cụ.

| Thuật ngữ | Ý nghĩa trong dự án |
| :--- | :--- |
| **Lớp nhóm (`group`, `GroupLayer`)** | Lớp gom nhiều lớp con vẽ lên một tờ trong suốt rồi ghép một lần (VK-142); bộ lọc trong nhóm chỉ tác động lên tờ đó. Không lồng nhóm trong nhóm. |
| **Chuyển động ghép (`ComposedMotion`)** | Các nguồn chuyển động của một lớp (`keys`, `react`, `track`) gộp thành một biến đổi: vị trí cộng, tỉ lệ và độ mờ nhân (VK-141). |
| **Bộ lọc giữ alpha** | `adjust`, `effect`, `warp` và làm mờ độ sâu chạy trên ảnh RGBA và giữ kênh alpha, nên đặt trong nhóm không làm mất nền trong suốt (VK-142). |
| **Âm thanh theo cảnh (`video-sound`)** | Lệnh trộn âm thanh không dựng hình rồi in một bảng theo cảnh (độ to, đỉnh, mức giọng và nhạc, hiệu hai mức `voice_over_music_db`, khoảng lặng, cue) và khóa JSON `sound`; cảnh báo `SOUND-UNDER` (nhạc quá gần giọng) và `SOUND-SILENCE` (lặng trong lời). Dành cho người không nghe được; `VO-1` vẫn là việc của người (D-191 §3.5, D-186, VK-110). |
| **Ước lượng thời gian dựng (`estimate`)** | Dòng `estimate: about N s` và khóa JSON `estimate` `{seconds, method, parts}` mà `video-build` và `video-make` cho trước khi dựng. `history`: lấy từ sổ `run-times.jsonl` của lần dựng gần nhất cùng mức chất lượng, bộ mã hóa và cỡ khung; chưa có lịch sử thì không ước (`none`), lệnh dựng in thời gian còn lại sau 5% số khung. `--estimate-only` chỉ ước lượng, không ghi tệp (D-191 §3.7, D-195, VK-112). |
| **Kiểm môi trường (`video-doctor`)** | Lệnh in một hàng `ENV-n` cho mỗi thứ vidkit cần trên máy này (Python, Pillow và `raqm`, ffmpeg, Node.js và Remotion, bộ mã hóa, phông của gói); `FLAG` là thiếu thứ bắt buộc kèm cách sửa, `INFO` là thiếu thứ tùy chọn (OpenCV; Node.js và `node_modules` của Remotion vì chỉ dự án có `motions` cần, D-193); thoát 1 khi có `FLAG`. `video-check` thêm `CHECK-MOTION-DEPS` khi dự án có `motions` mà Remotion chưa sẵn (D-191 §3.6, VK-111). |
| **So trước sau** | Đã bỏ cùng đường `scenes.json` (D-213, VK-109): vẽ cùng các giây của hai bản bằng `video-frame --at ...` vào hai thư mục `--out` rồi so bằng mắt; so hai `timeline.json` là việc sau. |
| **Hình chính (`subjects`)** | Khóa của tệp cảnh khai vùng chủ thể của mỗi ảnh (`{"VA-01": [[x0, y0, x1, y1]]}`, điểm ảnh của ảnh sau khi cắt); `LINT-SUBJECT` báo chữ đè lên đó (D-191 §3.3, VK-108). |
| **Vùng an toàn của nền tảng (`lint.safe_area`)** | Dải của khung mà nút và chú thích của ứng dụng nền tảng che; do gói ngách khai, không có mặc định; khác lề `safe_left`, `safe_right` của `Theme` (chỗ công cụ đặt chữ); `LINT-SAFE-AREA` (D-191 §3.3, VK-108). |
| **Tương phản chữ (`LINT-CONTRAST`)** | Tỉ số WCAG giữa màu chữ và độ sáng nền quanh nét chữ, một thời điểm mỗi lớp chữ thuần nét; ngưỡng `lint.contrast.min` do gói khai (D-191 §3.3, VK-108). |
| **Ký tự thiếu (`LINT-GLYPH`)** | Ký tự mà mọi phông của dự án (`FontSource.faces()`) đều không có nên hiện thành ô trống (D-191 §3.3, VK-108). |
| **Gốc của lớp (`LayerOrigin`)** | Chỗ một lớp được viết trong tệp cảnh: tệp (tính từ thư mục dự án) và JSON Pointer (RFC 6901); dạng chung `"<tệp>#<pointer>"`, ví dụ `scenes/SC-3/scene.json#/layers/2`. `video-frame --info` in nó và phát hiện lint sẽ dùng nó (D-191 §3.2, VK-107). |
| **Dữ liệu của khung (`FrameInfo`, `LayerInfo`)** | Những gì có trên khung ở một giây, dưới dạng dữ liệu: cảnh, các lớp đang hiện kèm chữ, hộp điểm ảnh, gốc, và phụ đề; khóa `frames` của `video-frame --info` (D-191 §3.2, VK-107). |
| **Dải khung (`video-frame --from/--scene/--join`)** | Cách chọn nhiều giây trong một lệnh: khoảng và bước, cảnh, hay chỗ nối hai cảnh; `--sheet` ghép chúng thành một tờ có nhãn giây và cảnh, trần `--max-frames` chặn lệnh gõ nhầm (D-191 §3.1, VK-106). |
| **vidkit** | Bộ công cụ Python dựng video của dự án (Pillow và ffmpeg), khổ và độ dài bất kỳ, dùng được cho mọi ngách; không có giả định cứng của kênh (D-067, D-076). |
| **Tham chiếu ảnh (`PictureReference`)** | Kích thước có sẵn cho camera và lớp. Bộ cài đặt `FilePicture` đọc pixel từ tệp lúc dùng, qua bộ đệm ảnh có giới hạn `PictureCache` của tiến trình dựng (VK-164, VK-168). |
| **Gói ngách** (niche pack) | Một mô-đun riêng gom mọi thứ của một ngách (hồ sơ, hồ sơ mã hóa, bộ quy tắc kiểm định, tình huống mẫu), đăng ký theo tên và cắm vào bộ dựng mà không sửa lõi (D-077). Gói đầu tiên là AMN-8. |
| **Dự án video** (video project) | Một bản dựng có số `VP-nnn` của một video bằng một ngôn ngữ: thư mục `produce/VP-nnn_<tên>/` trong thư mục của video, có `project.json` (đầu vào, khổ khung, nơi ra) và `README.md` theo dõi tiến độ chuyển cảnh (D-079, D-080). |
| **Thư mục dựng** (`produce/`) | Thư mục trong thư mục của mỗi video, chứa các dự án video của nó (D-080). |
| **Hiệu ứng** (FX) | Một thành phần trực quan của bộ công cụ, có mã `FX-nn` vĩnh viễn, một lớp kế thừa `Effect` và một hàng ở bảng danh mục `tools/vidkit/docs/fx/README.md` (D-078). Khác với danh mục hiệu ứng của một kênh, chỉ dùng để tra chéo. |
| **Walking skeleton** | Lát cắt mỏng nhất chạy xuyên cả mười mô-đun (một lệnh dựng clip 2 giây từ một ảnh), dựng trước khi đào sâu từng mô-đun (D-071). |
| **Mô-đun (module)** | Một trong mười gói của vidkit: `core`, `scene`, `fx`, `assets`, `audio`, `media`, `render`, `qa`, `niche`, `project` (SAD §4). Mỗi mô-đun có `contracts/`, `models/`, `impl/`. |
| **Cổng (port)** | Lớp trừu tượng (`abc.ABC`) do mô-đun cần nó khai báo; bộ cài đặt (adapter) kế thừa nó (D-072, CONTRACTS §5). |
| **Bộ cài đặt (adapter / implementation)** | Lớp cụ thể kế thừa một cổng, ví dụ `FfmpegEncoder` cài `Encoder`. Chỉ `project` được nhập các bộ cài đặt của `media`, `assets`, `audio`. |
| **Gốc ghép nối (composition root)** | Nơi duy nhất nối các bộ cài đặt vào các mô-đun cần chúng: mô-đun `project` (D-069). |
| **Tiêm phụ thuộc (dependency injection)** | Lớp nhận cộng tác viên qua hàm khởi tạo, không tạo hay tra cứu toàn cục (D-069). |
| **Hợp đồng (contract)** | Mô tả một cổng hay kiểu dùng chung: chữ ký, tiền điều kiện, hậu điều kiện, bất biến, lỗi, đơn vị ([CONTRACTS](../../tools/vidkit/docs/CONTRACTS.md)). |
| **Hợp đồng đích** | Hợp đồng đã chốt trong tài liệu nhưng mã chưa theo; task nêu bên cạnh làm cho mã khớp. |
| **Lớp (layer)** | Một thứ vẽ được trong cảnh, có khoảng thời gian và siêu dữ liệu cho lint (`Layer`): ảnh, chữ, dòng nguồn, chuyển cảnh hay lớp bọc mã cũ. |
| **Cảnh (scene)** | Khung hình như hàm thuần của thời gian (`Scene.frame(t, ctx)`); gồm các lớp xếp từ dưới lên, hay một chuỗi cảnh. |
| **Khung (frame)** | Ảnh RGBA đục của Pillow, 1080 × 1920; khung `i` ứng với `t = i / fps`. |
| **Thời gian video, thời gian cảnh** | Hai hệ thời gian, đơn vị giây: từ đầu video (mốc phụ đề, âm thanh) và từ đầu cảnh (`Scene.frame`, `Layer.span`); độ lệch giữa chúng là số khung nguyên (CONTRACTS §1.1). |
| **Chuyển cảnh (transition)** | Cách trộn hai khung theo `u` từ 0 đến 1 (`Transition`); dùng trong một cảnh (`DissolveLayer`) hay giữa hai cảnh (`Join`). |
| **Cắt cứng (hard cut)** | Nối hai cảnh không trộn (`Join` có 0 khung), như video 07 đang nối. |
| **Lịch cảnh (schedule)** | Dãy `Slot` (khung bắt đầu, số khung) đổi từ biên cảnh theo giây thực (`Scheduler`). |
| **Lớp mờ (opaque layer)** | Lớp bọc hàm cũ (`FnLayer`) mà siêu dữ liệu không đáng tin; kiểm chất lượng chỉ cảnh báo, không kết luận. |
| **Camera** | Đường đi của vùng cắt trên ảnh nguồn theo thời gian, dùng chung cho mọi lớp cần thẳng hàng (VK-06, [core](../../tools/vidkit/docs/modules/core.md)). |
| **Đoạn phim (FX-17)** | Hiệu ứng phát một đoạn của tệp video trong khung (`FootageLayer`, VK-63): giây vào, tốc độ, vừa khung, hạt phim, tối góc, mờ vào ra; tiếng gốc bỏ. Nguồn đoạn phim là cổng `FootageSource` (`core`) cài bằng `FfmpegFootageSource` (`media`), trả `FootageClip`: một dãy khung theo số thứ tự ([fx](../../tools/vidkit/docs/modules/fx.md)). |
| **Sa bàn động (FX-18)** | Hiệu ứng vẽ đường đi động lên sơ đồ hay bản đồ có sẵn (`TrackAnimation`, VK-66): `trail` (tàu: đường dài dần sau một chấm, giữ lại) và `shot` (ngư lôi, đạn: đoạn sáng ngắn chạy rồi mờ); khóa `snap` dùng `RidgeSnapper` (cổng `TrackSnapper`) để đặt điểm đo bằng mắt lên đúng nét in của ảnh. Chỉ vẽ thêm đường, không thêm số liệu vào sơ đồ ([fx](../../tools/vidkit/docs/modules/fx.md), D-115). |
| **Thẻ nguồn (FX-19)** | Hiệu ứng vẽ thẻ nguồn tư liệu (`SourceTag`, VK-70, D-112): thẻ nhỏ đặt góc an toàn, màu theo loại nguồn (`source_testimony`, `source_record`, `source_photo`, `source_today`), nhãn loại nguồn in hoa đậm với giãn chữ, nước xuất xứ in đậm, chi tiết nguồn dùng phông có chân/không chân. |
| **Dòng định vị (FX-20)** | Hiệu ứng vẽ dòng định vị địa danh và thời gian mở cảnh (`Dateline`, VK-70, D-112): in hoa đậm với giãn chữ `caps_tracking`, căn giữa hoặc căn trái, chuyển động mờ vào ra ở đầu cảnh. |
| **Chú thích hiện vật (FX-22)** | Hiệu ứng vẽ chú thích nói hiện vật là gì và ở đâu (`ObjectCaption`, VK-74): vạch vàng ngắn, tên hiện vật chữ có chân, các dòng chữ không chân bên dưới (bảo tàng và thành phố, số hiệu, nguồn ảnh); chữ trơn ở lề trái, không hộp (D-121). |
| **Mini map (FX-23)** | Hiệu ứng vẽ bản thu nhỏ cả ảnh dài (cuộn tranh) thành dải mỏng gần đỉnh khung, có khung vàng đánh dấu đoạn camera đang chiếu và đi theo cú lia (`MiniMap`, VK-75, D-124): người xem luôn biết mình ở đâu trên cuộn. Hai nhãn hai đầu dải là tùy chọn, chữ trơn không hộp (D-121); cảnh tắt mini map bằng `span`. |
| **Lia đều (`ease: linear`)** | Cách nối các khóa của một camera bằng một tốc độ đều, không dừng ở từng khóa (VK-76, D-125); mặc định `smooth` dừng mềm ở mỗi khóa nên cú lia dài nhiều khóa bị giật. |
| **Quỹ đạo cong (`ease: curve`)** | Cách nối các khóa của camera bằng một đường cong trơn đi qua mọi khóa, vận tốc liên tục nên không dừng và không gãy góc (`HermiteCropPath`, VK-77, D-125); `through` kéo camera đi tiếp qua đoạn nối sang cảnh sau. |
| **Thẻ kết hồ sơ (FX-21)** | Hiệu ứng vẽ thẻ kết của video (`EndCard`, VK-73): nhãn giấy chân khung có đề mục, tên hiện vật, lưới trường (nhãn và giá trị), tên bảo tàng, dòng ghi công, dòng cam kết của kênh và thanh Follow nền mực; chữ tối thiểu 40 px dọc, 32 px ngang. Nội dung do cảnh khai, không do lõi. |
| **Thước thời gian (FX-15)** | Hiệu ứng thang thời gian kiểu thước (`RulerTimeline`, mở rộng `FX-15`, VK-71, D-111): thước ngang với vạch chia năm, đoạn đứt tỉ lệ (scale break), vùng im lặng của hồ sơ với gạch chéo xiên (silence interval), đường kích thước có hai đầu mũi tên, các mốc sự kiện xếp tầng với nhãn in hoa giãn chữ và chú thích. |
| **Tấm bản đồ bảo tàng (FX-08)** | Hiệu ứng bản đồ kiểu tấm nhãn bảo tàng (`MapPlate`, mở rộng `FX-08`, VK-72, VK-89, D-022, D-108): đường bờ biển Natural Earth, vạch tọa độ graticule, thanh tỉ lệ, tuyến đường đứt đoạn, địa danh có nhãn hoa; đa giác địa phận hành chính từ `regions`/`region_datasets`/`region_styles` (GeoJSON cục bộ hoặc trực tiếp, hỗ trợ `start`/`until`, `VK-89`, `PRO-008`); chính sách biên giới (`border_policy`: `none` cho AMN-8, `dashed` cho AMN-13); không chặn khung quét qua Hoàng Sa/Trường Sa (D-147); nguồn dữ liệu `MapSource` đọc cục bộ theo `search_dirs` hoặc tải kèm đệm đĩa; hỗ trợ chiến lược màu `MapStyle` (`PaperMapStyle` nền giấy sáng, `DarkMapStyle` nền than chiến sự). |
| **Kính chiến thuật (`GlassMapStyle`)** | Kiểu màu và hoàn thiện của `MapPlate` (EPIC-018H): nền than `#0F1216`, tuyến ngà `#E0D4BA`, quầng và viền vát đồng `#D6A84E`, nghiêng 5 độ; chỉ cho bản đồ không nhãn trận do vidkit vẽ. |
| **Vellum mực cổ (`VellumMapStyle`)** | Kiểu màu và hoàn thiện của `MapPlate` (VK-90): nền giấy vellum `[243, 226, 196]` có vân nổi địa hình đa quãng tám (`textured_relief`), biển xám ô-liu `[168, 163, 150]` kèm bóng đổ bờ biển, và vùng tiếp xúc hổ phách bán trong suốt phẳng (`zone_fill_alpha`). |
| **Cầu nối đồ họa động (`MotionRenderer`, `MotionCache`, `bridge-manifest.json`)** | Cổng trừu tượng ở `core` và bộ đệm định danh nội dung `ContentAddressedMotionCache` ở `media` (VK-91, PRO-009, D-171): kết xuất chuỗi khung PNG 0-based không suy hao (`000000.png`..., `srgb_bt709`, `opaque` hoặc `straight_rgba`) kèm tệp kê khai `bridge-manifest.json` và hộp bao bố cục `layout_boxes` để `FootageLayer` (`FX-17`) ghép alpha thẳng và `TextOverlapRule` kiểm va chạm tự động. |
| **Động cơ đồ họa bổ trợ Remotion (`RemotionMotionRenderer`, `HistoricalMap`)** | Bộ cài đặt `MotionRenderer` chạy `tools/vidkit/remotion/` không đầu (VK-92, PRO-009, D-171): đọc trực tiếp token thiết kế từ `pack.json` và tài nguyên phông/GIS/ngách cục bộ ngoại tuyến, gồm `HistoricalMap`, bộ template bảo tàng `AMN-8` (`ArtifactHeroShowcase`, `TwoObjectComparison`, `ArchivalPairedPlates`, `TimelineEventCard`), lớp WebGL `Three.js` (`WEBFX-01..03`, D-174), và vai trò phông chữ `display` trong `FONT_ROLES`. |
| **Hồ sơ dựng (`RenderProfile`)** | Giá trị duy nhất quyết định khổ, fps, hậu tố tệp và quyền ghi `build-manifest.json` của một lần dựng, từ `--quality` (`preview`, `sample`, `final`) và `--draft-scale` (VK-94). `preview` là 480p, 10 fps, hậu tố `_preview`. |
| **Pha dựng chuyển động (`MotionPreparer`, `MotionSettings`)** | Bước dựng lần lượt mọi chuỗi PNG trước khi vẽ khung, rồi dọn đệm theo dung lượng và ghim chuỗi đang dùng (VK-95); `MotionSettings` mang backend GL (`--gl`) và trần đệm (VK-96). |
| **Tách nền hiện vật (`ArtifactMatter`, `CutoutReport`, `CutoutSheet`)** | Lệnh `video-cutout` (VK-93): mặt nạ từ model cục bộ, khử màu nền ở viền, giữ nguyên pixel đục của ảnh gốc, kèm báo cáo mặt nạ và tờ đối chiếu để người duyệt. |
| **Cổng mặt nạ và màu viền (`AlphaPredictor`, `ForegroundEstimator`, `MattingUnavailable`)** | Hai cổng con của `ArtifactMatter` (VK-93): một nói pixel nào thuộc hiện vật, một khử màu nền ở viền; `MattingUnavailable` là lỗi thiếu nhóm tùy chọn `[matting]` hay model. |
| **Đệm chuyển động dự phòng (`FallbackMotionCache`)** | Đệm hỏi bộ dựng thứ hai (GL `null`) khi bộ dựng chính lỗi, dưới khóa riêng (VK-96). |
| **Cú hạ bản đồ (`descend_from`)** | Khóa của `MapPlate`: cửa sổ bản đồ co từ khung rộng xuống `window` trong thời gian hiển thị, bản đồ tràn khung (`fill`). |
| **Tông ảnh hải đồ (`ChartTone`)** | Cách đổi tông (hạ sáng, mực ngà trên nền than), cắt hoặc che nhãn in của ảnh hải đồ in nền trắng, khai trong `picture_tones` của `scenes.json`; không vẽ lại nét hay chữ. |
| **Gạch chân & tô sáng tài liệu (FX-24)** | Hiệu ứng chú thích theo mốc lời đọc trên ảnh tài liệu (`DocumentHighlight`, `HighlightMark`, PRO-006, D-145): hỗ trợ gạch chân (`underline`), tô sáng bán trong suốt (`highlight`) và khung viền (`box`) bám theo `Camera`. |
| **Chớp sáng nhịp pháo (FX-25)** | Hiệu ứng chớp sáng tỏa tròn theo danh sách thời điểm `bursts` và tắt dần bậc hai (`ArtilleryFlash`, PRO-006, D-145) dùng cho cảnh bắn pháo ban đêm. |
| **Chỉnh màu đêm (FX-26)** | Hiệu ứng hạ sáng, giảm màu và phủ tông lạnh lên những lớp đã vẽ trước nó (`NightGrade`, VK-81), để ảnh ban ngày thành cảnh đêm mà không thêm gì vào ảnh. |
| **Vòng sonar (FX-27)** | Hiệu ứng các vòng tròn lan từ một điểm của khung và mờ dần, không cần ảnh hay camera (`SonarRings`, VK-81). |
| **Lưới ô (FX-28)** | Hiệu ứng lưới `total` ô vuông trong đó `lit` ô sáng lần lượt, đồ họa của một phép đếm (`CellGrid`, VK-81); vị trí ô sáng không mang nghĩa. |
| **Tiêu đề điện ảnh (FX-29)** | Màn hình tựa tập 2.39:1 với hai dải letterbox, viền đồng mảnh, chữ serif căn giữa (`EditorialTitle`). |
| **Thẻ biên tập (`editorial`)** | Kiểu vẽ thẻ không viền bo tròn, dùng nền chữ nhật mờ và vạch đồng trên đầu (`EditorialCardPainter`) cho `card_style: "editorial"`. |
| **Kiểm tỷ lệ phim gốc (`LINT-FOOTAGE-FIT`)** | Quy tắc kiểm `FX-17` dùng chế độ `fit` đúng với `lint.footage_fit` của gói ngách (`FootageFitRule`, VK-84, mức `warning` để tương thích gói cũ), giúp giữ tỷ lệ phim tài liệu 4:3 thay vì crop. |
| **Trần âm lượng hiệu ứng (`LINT-SFX-CEILING`)** | Kiểm tra trong `ProjectAudioPlanner` (VK-84) chặn mọi SFX vượt `lint.sound_max_offset_db` (như tiếng phòng nền/gió đồng) bằng `VidkitError` trước khi phối âm. |
| **Ghép lại âm thanh nhanh (`--audio-only` remux)** | Chế độ của `video-make` (`VK-85`, D-154): giữ nguyên luồng hình `.mp4` sẵn có (`MediaRemuxer`, `-c:v copy`), chỉ trộn lại giọng/nhạc/SFX và cập nhật manifest. |
| **Nhạc nối cảnh (`until` theo cảnh)** | Mở rộng `ProjectAudioPlanner` (`VK-86`, D-154): cho phép cue nhạc đặt `until: {"scene": "SC-n", "at": ...}` hoặc `continue: true` để phát liền qua nhiều cảnh mà không reset về `0:00`. |
| **Ảnh lớp trong suốt (`ImageLayer transparent`)** | Tùy chọn `transparent: true` trên `ImageLayer` `FX-01`/`FX-02` (`VK-87`, D-154): ghép alpha thẳng (`canvas.composite`) lên video `FX-17` phía dưới thay vì ghi đè kín khung. |
| **Kiểm chồng HUD bản đồ (`MapPlate` HUD clearance)** | Mở rộng `TextOverlapRule` (`VK-88`, D-154) kiểm nhãn trong `FX-08` (`label_rects`) không giao vùng HUD trên (`FX-19`/`FX-20`), kèm cấu hình `border_colour`/`border_width`. |
| **Thẻ không khung (`panel: false`)** | Thẻ chữ FX-07, FX-09, FX-10 chỉ vẽ chữ, không khung giấy (`BareCardPainter`, VK-81). |
| **Bố cục hai cột (FX-06 `layout: columns`, thẻ `column`)** | Hai ảnh của FX-06 đứng cạnh nhau với vạch chia dọc, hoặc một thẻ chữ nằm trong một cột của khung (`ColumnCardPainter`, `ColumnCanvas`, VK-58); hai thẻ `left` và `right` đứng cạnh nhau. Nhấn FX-24 trong khung chia là `marks` của FX-06. |
| **Chú thích đặt cạnh vật thể (FX-22 `at`)** | Chú thích FX-22 đặt bằng điểm `at` của khung và `align`, trong vùng an toàn, cỡ chữ đọc được trên điện thoại (VK-74). |
| **Dòng nguồn đặt riêng (`source_y`, `source_column`)** | Dòng nguồn của mục hay của cảnh đặt thấp hơn hoặc trong một cột, để không đè dòng chữ đầu của trang tài liệu hay để mỗi ảnh có dòng nguồn riêng (VK-16). |
| **Chớp trên chân trời (FX-25 `horizon`)** | Kiểu chớp nhỏ thấp tại các điểm của một đường chân trời thay cho quầng toàn khung; luôn kèm nhãn minh họa (VK-81). |
| **Nhấn cụm chữ của thẻ (card emphasis)** | Khả năng của thẻ chữ FX-07, FX-09, FX-10 (VK-80, EPIC-018H): `emphasis` đổi một cụm chữ sang màu nhấn và độ mờ đầy đủ từ một giây hoặc một cụm lời (`{"say": ...}`), kèm `opacity` làm mờ cả thẻ hoặc từng dòng; không glow, ảnh cũ không đổi khi không khai. |
| **Mảnh ảnh (ImagePatch)** | Kiểu giá trị bất biến đại diện cho một mảnh ảnh nhỏ đặt tại tọa độ nguyên `(x, y)` trên khung (`ImagePatch`, PRB-4, EPIC-016E): mang ảnh điểm, tọa độ đặt, cờ đặc `opaque`, và hộp mực `ink_bounds`. Thay thế triệt để các thuộc tính riêng gắn vá lên ảnh Pillow (`_patch`, `_opaque`, `_ink_bounds`); giúp bộ vẽ chữ chỉ cấp phát vùng có mực thay vì ảnh to bằng cả khung (giảm >95% bộ nhớ đệm). |
| **Lint tĩnh** | Kiểm lỗi trên mô tả cảnh mà không dựng khung (đứng yên quá lâu, thiếu dòng nguồn, chồng chữ). |
| **Ảnh vàng (golden frame)** | Khung đã lưu để so với khung dựng ra; đổi ảnh vàng cần lý do ghi cùng commit. |
| **Bốn tầng test** | unit, module, integration, regression, mỗi tầng chứng minh một việc khác nhau (quy tắc mã §3). |
| **Mã `VK-nn`** | Yêu cầu của bộ công cụ ([SPEC](../../tools/vidkit/docs/SPEC.md)). |
| **Mốc M0 đến M5** | Các mốc cài đặt của vidkit (D-067, D-071); M0 là walking skeleton. |
| **Dấu vân tay của cảnh / đệm theo cảnh** | Dấu vân tay: băm mọi thứ làm đổi khung của một cảnh (`VK-145`, [D-205](../Decisions/D-205_vidkit-scene-cache-syntax-infra.md) §3.1). Đệm theo cảnh: đoạn khung không mất dữ liệu của một cảnh, lưu trong `build/cache/scenes/` và dùng lại khi dấu vân tay không đổi (`VK-147`). |
| **Tên hiệu ứng** | Tên kebab-case của một hiệu ứng trong bộ công cụ (`micro-push`, `map-journey`), dùng trong tệp cảnh và tài liệu thay mã `FX-nn`; mã vẫn đọc được và là chỗ tra tên trong `tools/vidkit/docs/fx/README.md`. Một hiệu ứng có đúng một tên và một mã; tên không trùng `group`, `adjust`, `effect`, `warp`, `particles`, `null` (VK-149, D-205, Q-053) |
| **Mô-đun `intent` (`IntentExpander`, `ExpansionReport`)** | Mô-đun thuần không I/O của `vidkit` (`D-196`, `VK-113`): dịch cảnh viết bằng ý định (`shots`, `pack`, `registry`) thành lớp/máy quay cấp thấp và xuất báo cáo `ExpansionReport` cho `video-frame --info`. |
| **Timeline dựng (`timeline.json`, mô-đun `timeline`)** | Tệp của một lần dựng (`VP-nnn`) ghi video thành các track (`video`, `overlay`, `voice`, `sfx`, `bgm`), mỗi clip có giây bắt đầu và độ dài rõ; là gốc thời gian duy nhất của video mới (D-211, `VK-162`). Mô-đun thuần `timeline` tính giây, kiểm lỗi `TL-nn` và biên dịch xuống mô hình cảnh; kiểu của nó mang tiền tố `Edit` (`EditTimeline`, `EditClip`, `EditTrack`, `PlacedClip`, `CompiledEdit`). Không nhầm với hiệu ứng thước thời gian `timeline` (FX-15) hay `VoiceTimeline` (đặt câu lên giọng dài ở đường cũ). |
| **Clip và track (timeline dựng)** | Track là một đường của timeline dựng, thứ tự track là thứ tự chồng hình; clip là một mục trên track (hình, lớp chồng, một câu thoại, một tiếng động, nhạc) có `id` để clip khác tham chiếu (`after`, `with`). Mỗi câu thoại là một clip trên track `voice` (D-212). |
| **Đường dựng timeline (`TimelineVideoBuilder`, `TimelineAnalyst`)** | Đường của mô-đun `project` dựng một video có `inputs.timeline` (D-211, `VK-168`): `TimelineAnalyst` đọc `timeline.json`, kiểm sổ tài sản, đo tệp, giải giờ và kiểm `TL-nn`; `TimelineVideoBuilder` biên dịch, ghép giọng thành một tệp, sinh phụ đề từ `text` của câu thoại rồi dựng cảnh bằng bộ dựng chung. Lệnh `video-timeline` chỉ chạy phần phân tích, không dựng hình. |
| **Mô-đun truyện tranh (`vidkit.comic`)** | Mô-đun thuần không I/O của `vidkit` ([D-207](../Decisions/D-207_vidkit-comic-module-and-character-bundles.md), `EPIC-040`): áp dụng kiến trúc **Master-Frame-First & Layer Decomposition** (*cắt ô đa giác, vượt viền khung, tách lớp chuyển động `2.5D` từ `MasterFrame` đồng nhất, bong bóng thoại bật theo nhịp thoại, neo `manpu` theo đơn vị đầu `U` và hiệu ứng chữ ký gọi theo tên*) dùng chung cho mọi ngách minh họa mà không chứa hằng số riêng của kênh (`D-076`). |
| **Gói nhân vật (`Character Bundle`)** | Thư mục dữ liệu và preset đóng gói độc lập cho từng nhân vật dưới hồ sơ ngách (`Channel/characters/<id>/`, [D-207](../Decisions/D-207_vidkit-comic-module-and-character-bundles.md)): chứa số đo hình học chuẩn (`profile.json`), danh sách hiệu ứng chữ ký mặc định (`signature_fx.json`), cấu hình giọng (`voice.json`) cùng ảnh tham chiếu chuẩn hóa (`ref_plates/`) phục vụ sinh `MasterFrame`, tách biệt hoàn toàn khỏi mã nguồn `vidkit.comic`. |
| **Quy tắc timeline (`TimelineRule`) và góc nhìn timeline (`TimelineView`)** | Cổng và giá trị thuần của `qa` (EPIC-051, VK-178): một quy tắc đọc `TimelineView` (các clip, lớp phủ, mối nối, nhạc nền đã giải ra giây, nguồn gốc và `pointer`) thay vì `Scene`; khác mô-đun `timeline` (nhập `timeline.json`) và `Item` của `qa` (dòng thời gian phẳng của một cảnh). [thiết kế](../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §3. |
| **Nguồn gốc của tấm (`origin`)** | Mã `VA-nn` hoặc `VF-nn` mà một tấm `PL-*` xuất phát, đọc từ cột Source của sổ tài sản rồi tên tệp; không đọc được thì `None` và tấm không vào `LINT-DWELL` ([thiết kế](../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §3.2). |
| **Luật BP-08 (`LINT-DWELL`, `LINT-DOUBLE-CROP`, `LINT-TEXT-MOTION`, `LINT-CAMERA-MIX`, `LINT-JOIN-MIX`, `LINT-BED-DB`)** | Sáu quy tắc timeline kiểm chuẩn `BP-08` của ngách (ngâm một ảnh quá lâu, cắt hai lần, chữ dính camera, chuyển động một họ, chuyển cảnh một kiểu, mức nhạc nền); mặc định `warning`, khóa `bp08_level` nâng thành `error` ([thiết kế](../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §3.3). |
| **Dựng nháp theo fps (`--draft-fps`)** | Cờ hạ số khung hình giây của bản `sample` mà giữ nguyên khổ (VK-179): rà khung và chữ ở `1080p` nhanh, không dùng để xem chuyển cảnh; tệp ra không bao giờ là bản giao (`delivers = False`) ([thiết kế](../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §4). |
| **Lớp vùng an toàn (`--safe-zone`, `lint.safe_zone`)** | Dải đỏ mờ vẽ bằng bộ lọc `drawbox` khi mã hóa bản nháp, lấy số đo (điểm ảnh khung tham chiếu) từ khóa `lint.safe_zone` của gói ngách; chỉ để mắt soi, không bật luật `LINT-SAFE-AREA` (VK-182) ([thiết kế](../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) §5). |

## 5. Thuật ngữ đã ngừng sử dụng (Retired terms)
| Thuật ngữ | Ngày ngừng | Lý do | Thay thế bằng |
| :--- | :--- | :--- | :--- |
| **The owners** | 2026-11-02 | Chuyển từ dự án 2 người sang dự án 1 người (solo owner) theo quyết định D-001 | The owner |
