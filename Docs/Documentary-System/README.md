# Hệ thống sản xuất phim tài liệu 3 quy trình × 8 tầng (Documentary Directing & Production System)

Tài liệu thiết kế kiến trúc và cây thư mục chuẩn cho quy trình sản xuất video tài liệu chất lượng cao, căn cứ theo quyết định [D-141](../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md) và chương trình [EPIC-017](../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md).

---

## 1. Triết lý vận hành cốt lõi

1. **Tách bạch quy trình chung (`common/`) và luật ngách (`rules/`):**
   - Khối `common/` chứa toàn bộ phương pháp luận, các bước tuần tự (workflows), biểu mẫu chuẩn (templates) và các cổng chất lượng (`QG-0` đến `QG-8`). Khối này dùng chung cho mọi ngách video tài liệu mà không bị phụ thuộc vào chủ đề cụ thể.
   - Khối `rules/` của từng ngách là "Tầng 0" định nghĩa bản sắc, giới hạn biên tập, đạo đức bằng chứng và quy chuẩn phong cách riêng biệt. Quy trình chung luôn trỏ tới và bị ràng buộc bởi luật của ngách đó.
2. **Không bóp cổ đạo diễn:**
   - Người làm đạo diễn và biên kịch (Tầng 3 đến Tầng 6) được toàn quyền thiết kế trải nghiệm cảm xúc và thị giác tối ưu nhất cho người xem, không bị giới hạn trước bởi năng lực công cụ dựng hiện có (`vidkit`, kho ảnh có sẵn...).
   - Khâu sản xuất kỹ thuật (Tầng 7, 8 và công cụ dựng) có trách nhiệm tìm giải pháp hiện thực hóa (săn tư liệu lịch sử, vẽ đồ họa, nâng cấp công cụ) hoặc đề xuất thỏa hiệp minh bạch tại báo cáo phản biện.
3. **Chấp nhận vòng lặp phản hồi (Backtrack):**
   - Khi phát hiện lỗ hổng bằng chứng hoặc thiếu logic ở các tầng sau, quy trình bắt buộc phải quay lui về tầng chịu trách nhiệm gốc (ví dụ: thiếu dữ kiện phải về Tầng 2 để bổ sung vào sổ bằng chứng), tuyệt đối cấm suy diễn hoặc bịa đặt chi tiết.

### 1.1. Phân nhánh theo Loại Ngách (*Genre Profiles — Chống mỏ neo*)

> **Lưu ý tên gọi:** Đường dẫn `Docs/Documentary-System/` là **tên di sản kỹ thuật** từ `D-141` / `EPIC-017` khi dự án bắt đầu với `AMN-8` và phim tài liệu lịch sử `AMN-13`. Khối `common/` **không** ép mọi ngách phải mang giọng phim tài liệu chậm/học thuật. Trong khung Hiến pháp (`.agents/rules/constitution.md`) và các cổng `Tier C` của Owner, **`rules/` và `Workflow/` của ngách đang làm luôn thắng `common/`** về giọng điệu, mức chứng cứ và độ sâu quy trình:

| Genre Profile | Ngách tiêu biểu | Các tầng / yêu cầu áp dụng | Những gì **không** ép |
| :--- | :--- | :--- | :--- |
| **1. Documentary / History** | `AMN-13` (EN `Channel/`; kênh VI `Channel-vi/` dùng **2D Comic AI**), `AMN-8` | Đầy đủ 8 tầng + 9 cổng (`QG-0..QG-8`), `02_SOURCE_DOSSIER.md`, hệ `T1–T8`; `Selected Sources` / `Episode-Research-Notes.md` nếu ngách yêu cầu (vd `AMN-13`). | Giữ tính giải trí tự nhiên, không biến VO thành báo cáo học thuật khô cứng; kênh VI của `AMN-13` dùng ngôn ngữ comic/panel. |
| **2. Story / Comic / Learning** | `AMN-15`, `AMN-16` | Khung nhân vật/hội thoại, `03_DIRECTOR_BLUEPRINT` gọn, `05_SCRIPT`, bố cục panel/storyboard, review độc lập (`QG-1, QG-3/HG-1, QG-4..QG-8` theo `rules/` của ngách). | Không ép kiểm toán sử học dày, `PD-USGov`, `Selected Sources`, hay bảng màu/giọng của `AMN-13`. |
| **3. Lean Commentary / Podcast / Comic** | `AMN-17` (hình thức **comic**), ngách nhẹ mới | Luồng gọn theo `rules/` và `Workflow/` của ngách (vd `AMN-17/Workflow/Social-Commentary.md`): `Ý tưởng → Nguồn cốt lõi → Script nói → Voice → Visual / panel comic đơn giản → Review → Đăng`. | Không bắt điền đủ 8 hồ sơ nặng `01..08` nếu ngách chưa cần và Owner chưa yêu cầu; vẫn giữ các cổng `Tier C` của Hiến pháp. |
| **4. Video AI / Generative Visuals** | `AMN-16` (kết hợp **comic + Video AI**), các ngách Video AI mới | Kiểm soát đồng nhất nhân vật/bối cảnh (`reference images`, prompt sheet), gắn nhãn AI (`AI disclosure`), cổng **Owner duyệt gen/credits** & quy định tạo ảnh/video của dự án, QC chuyển động/biến dạng/nhịp dựng ở `QG-6..QG-8`. | Không gán ảnh/video AI thành tư liệu lịch sử thật; không ép tìm footage lưu trữ/PD-USGov khi kịch bản dùng hình tạo sinh; có thể ghép làm *visual layer* cùng Profile 1/2/3. |

**Đạo diễn truyện 2D animation.** Khi tập chọn kể bằng trang comic, blueprint ghi phạm vi và hướng mỹ thuật. Ở Tầng 6, dùng `.agents/skills/visual-director/SKILL.md` để bàn giao [trang truyện, prompt tạo hình và chỉ đạo chuyển động](common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md). Dùng quy chuẩn mỹ thuật của kênh và [chỉ đạo riêng của tập](common/artifact-templates/06_EPISODE_ART_DIRECTION.template.md) khi cần. Với âm thanh của phim minh họa / trang comic, dùng `.agents/skills/audio-director/SKILL.md` khi đã có ý đồ và thứ tự lộ khung. Với prompt/batch tạo hình, dùng `.agents/skills/image-producer/SKILL.md`. [Hồ sơ 06b](common/artifact-templates/06b_AUDIO_DESIGN.template.md) bàn giao mạch nghe và cue cho storyboard và Vidkit. Hồ sơ dựng và duyệt theo ngách đang làm.

---

## 2. Kiến trúc 3 Quy trình × 8 Tầng

```mermaid
flowchart TD
    subgraph L0["TẦNG 0: HIẾN PHÁP & LUẬT NGÁCH (Niche Rules)"]
        R0["00_PROJECT_CONSTITUTION<br/>01_EDITORIAL_RULES<br/>02_EVIDENCE_RULES<br/>03_STYLE_GUIDE"]
    end

    subgraph P1["QUY TRÌNH 1: NỘI DUNG & CHỨNG CỨ (Editorial & Evidence)"]
        L1["Tầng 1: Định hướng biên tập<br/>(01_EDITORIAL_DIRECTION.md)"]
        QG1{"Cổng QG-1"}
        L2["Tầng 2: Sổ bằng chứng & Hồ sơ nguồn<br/>(02_SOURCE_DOSSIER.md: F-n, I-n, H-n, U-n)"]
        QG2{"Cổng QG-2"}
        L1 --> QG1 --> L2 --> QG2
    end

    subgraph P2["QUY TRÌNH 2: ĐẠO DIỄN & SÁNG TÁC (Directing & Creation)"]
        L3["Tầng 3: Bản thiết kế đạo diễn<br/>(03_DIRECTOR_BLUEPRINT.md: 6 module)"]
        HG1{"🔴 CỔNG 1 (Owner Duyệt)<br/>Cổng QG-3"}
        L4["Tầng 4: Cấu trúc chuyện kể<br/>(04_STORY_ARCHITECTURE.md: Sequence & Beat)"]
        QG4{"Cổng QG-4"}
        L5["Tầng 5: Kịch bản hoàn chỉnh<br/>(05_SCRIPT.md: 3 lượt viết & 05b_VOICE)"]
        QG5{"Cổng QG-5"}
        L6["Tầng 6: Phân cảnh hình & âm<br/>(06_VISUAL_STORYBOARD.md & 06b_AUDIO)"]
        QG6{"Cổng QG-6"}
        
        L3 --> HG1 --> L4 --> QG4 --> L5 --> QG5 --> L6 --> QG6
    end

    subgraph P3["QUY TRÌNH 3: SẢN XUẤT & KIỂM ĐỊNH (Production & QC)"]
        L7["Tầng 7: Báo cáo phản biện 5 vai<br/>(07_REVIEW_REPORT.md: 6 trường lỗi)"]
        QG7{"Cổng QG-7 (Thẩm định Tiền kỳ)"}
        HG2{"🔴 CỔNG 2 (Owner Duyệt Gói Tiền kỳ)<br/>Kịch bản, Storyboard & Nghe thử"}
        L8["Sản xuất kỹ thuật & Tầng 8: Kiểm định bản dựng cuối<br/>(Dựng vidkit, 08_FINAL_QC.md & Publish-Pack)"]
        HG3{"🔴 CỔNG 3 (Owner Duyệt Xuất bản)<br/>Nghiệm thu bản dựng .mp4"}
        
        L7 --> QG7 --> HG2 --> L8 --> HG3
    end

    R0 -. Ràng buộc .-> P1
    R0 -. Ràng buộc .-> P2
    R0 -. Ràng buộc .-> P3

    QG2 --> L3
    QG6 --> L7

    QG5 -. Backtrack thiếu chứng cứ .-> L2
    QG7 -. Backtrack hỏng nhịp/cấu trúc .-> L4
```

---

## 3. Cấu trúc thư mục hệ thống

```text
Docs/Documentary-System/
├── README.md                                  # Bản đồ kiến trúc này
├── common/                                    # Tài nguyên & quy trình dùng chung
│   ├── gates/
│   │   └── QUALITY_GATES_QG0_TO_QG8.md        # Định nghĩa 9 cổng kiểm định & quy tắc quay lui
│   ├── workflows/                             # 3 quy trình tuần tự
│   │   ├── P1_editorial-and-evidence/
│   │   │   ├── WORKFLOW_01_EDITORIAL_DIRECTION.md
│   │   │   └── WORKFLOW_02_RESEARCH_AND_EVIDENCE.md
│   │   ├── P2_directing-and-creation/
│   │   │   ├── WORKFLOW_03_DOCUMENTARY_DIRECTING.md
│   │   │   ├── WORKFLOW_04_STORY_ARCHITECTURE.md
│   │   │   ├── WORKFLOW_05_SCRIPTWRITING.md
│   │   │   └── WORKFLOW_06_VISUAL_AND_SOUND.md
│   │   └── P3_production-and-qc/
│   │       ├── WORKFLOW_07_EDITORIAL_REVIEW.md
│   │       └── WORKFLOW_08_PRODUCTION_VALIDATION.md
│   ├── guides/                                # Sổ tay kỹ năng chuyên sâu
│   │   ├── GUIDE_DOCUMENTARY_DIRECTING.md     # Kỹ thuật đạo diễn phim tài liệu
│   │   ├── GUIDE_VISUAL_STORYTELLING.md       # Ngôn ngữ thị giác, cú máy & nhịp phim
│   │   ├── GUIDE_VOICEOVER_WRITING.md         # Nghệ thuật viết văn kể & đạo diễn giọng đọc
│   │   └── GUIDE_EVIDENCE_AUDITING.md         # Kiểm toán sự thật & truy vết nguồn
│   └── artifact-templates/                    # Bộ mẫu hồ sơ bàn giao (templates)
│       ├── 01_EDITORIAL_DIRECTION.template.md
│       ├── 02_SOURCE_DOSSIER.template.md
│       ├── 03_DIRECTOR_BLUEPRINT.template.md
│       ├── 04_STORY_ARCHITECTURE.template.md
│       ├── 05_SCRIPT.template.md
│       ├── 05b_VOICE_PRODUCTION.template.md
│       ├── 06_VISUAL_STORYBOARD.template.md
│       ├── 06b_AUDIO_DESIGN.template.md
│       ├── 07_REVIEW_REPORT.template.md
│       ├── 08_FINAL_QC.template.md
│       ├── TRACKING.template.md
│       ├── DECISIONS.template.md
│       ├── Results.template.md
│       └── Publish-Pack.template.md
├── niche-template/                            # Mẫu thư mục cho một ngách mới
│   ├── rules/                                 # Tầng 0: Hiến pháp & luật ngách
│   │   ├── 00_PROJECT_CONSTITUTION.template.md
│   │   ├── 01_EDITORIAL_RULES.template.md
│   │   ├── 02_EVIDENCE_RULES.template.md
│   │   └── 03_STYLE_GUIDE.template.md
│   ├── channel/                               # Cấu hình kênh, hồ sơ & tài nguyên âm thanh/đồ họa
│   │   ├── Identity-and-Profile.template.md
│   │   ├── Platform-Settings.template.md
│   │   ├── README.md
│   │   └── assets/ {art, bgm, sfx, outro}
│   ├── topic-pool/                            # Bể đề tài & ý tưởng tiềm năng
│   │   └── Topic-Pool.template.md
│   ├── research/                              # Hồ sơ khảo sát & nghiên cứu ngách
│   ├── Evidence/                              # Tài liệu gốc, trích đoạn PDF, trang nguồn đã lưu (dùng chung các video của ngách)
│   │   └── Discover.template.md
│   ├── videos/                                # Nơi chứa các thư mục video
│   │   └── _video-template/                   # Cây mẫu thư mục cho một video mới
│   ├── Niche.template.md                      # Hồ sơ tổng quan ngách
│   ├── TRACKING.template.md                   # Bảng theo dõi tiến độ cấp ngách
│   ├── DECISIONS.template.md                  # Sổ quyết định cấp ngách
│   ├── Channel-Results.template.md            # Số đo phân tích kênh
│   ├── Sources.template.md                    # Danh mục nguồn tài liệu của ngách
│   └── pack.template.json                     # Cấu hình kỹ thuật cho công cụ dựng
└── scripts/                                   # Kịch bản dòng lệnh tự động hóa
    ├── init_video.py                          # Khởi tạo thư mục video từ mẫu
    └── init_niche.py                          # Khởi tạo thư mục ngách từ mẫu
```

---

## 4. Cấu trúc thư mục của một video (`_video-template/`)

Một thư mục video được tổ chức chặt chẽ theo 3 cấp độ:
1. **Cấp đề tài dùng chung (Gốc):** Chứa tài liệu nghiên cứu, bằng chứng nguồn, ảnh tư liệu phân giải cao, sổ theo dõi tiến độ video và nhật ký quyết định sáng tạo.
2. **Cấp định dạng (`long/` 16:9 và `short/` 9:16):** Chứa bản thiết kế đạo diễn, cấu trúc nhịp, phân cảnh hình ảnh, thiết kế âm thanh, báo cáo phản biện và kiểm định kỹ thuật cho định dạng tương ứng.
3. **Cấp ngôn ngữ (`en/` và `vi/` bên trong từng định dạng):** Chứa bản kịch bản thoại chi tiết, cấu hình đọc AI, thư mục render của công cụ dựng, các đoạn cắt video và gói phát hành (`Publish-Pack.md`).

```text
[niche]/Videos/[video-slug]/
├── 01_EDITORIAL_DIRECTION.md                  # Tầng 1: Góc nhìn & trọng tâm biên tập
├── 02_SOURCE_DOSSIER.md                       # Tầng 2: Sổ bằng chứng F-n, I-n, H-n, U-n
├── TRACKING.md                                # Tiến độ các cổng QG-0..QG-8 & giờ làm
├── DECISIONS.md                               # Nhật ký quyết định sáng tạo nội bộ của video
├── Results.md                                 # Số đo hiệu quả sau xuất bản
├── assets/
│   ├── images/                                # Ảnh tư liệu gốc phân giải cao
│   └── audio/                                 # Âm thanh đặc thù của đề tài (nếu có)
├── proposals/                                 # Các đề xuất kỹ thuật hoặc thử nghiệm
├── owner-review/                              # Bản ghi chép các lượt duyệt của owner
├── long/                                      # Bản tài liệu dài (16:9)
│   ├── 03_DIRECTOR_BLUEPRINT.md               # Tầng 3: Thiết kế đạo diễn 16:9
│   ├── 04_STORY_ARCHITECTURE.md               # Tầng 4: Cấu trúc Sequence & Beat 16:9
│   ├── 06_VISUAL_STORYBOARD.md                # Tầng 6: Phân cảnh hình ảnh 16:9
│   ├── 06b_AUDIO_DESIGN.md                    # Tầng 6b: Thiết kế âm thanh 16:9
│   ├── 07_REVIEW_REPORT.md                    # Tầng 7: Báo cáo phản biện 5 vai 16:9
│   ├── storyboard/                            # Khung hình mẫu/mockup phân cảnh
│   ├── en/                                    # Nhánh tiếng Anh bản dài
│   │   ├── 05_SCRIPT.md                       # Tầng 5: Kịch bản tiếng Anh
│   │   ├── 05b_VOICE_PRODUCTION.md            # Cấu hình giọng đọc tiếng Anh
│   │   ├── 08_FINAL_QC.md                     # Tầng 8: Kiểm định bản dựng tiếng Anh
│   │   ├── clips/                             # Các clip render trung gian
│   │   ├── produce/                           # Thư mục làm việc của công cụ dựng
│   │   └── publish/                           # Gói đăng bài tiếng Anh (Publish-Pack)
│   └── vi/                                    # Nhánh tiếng Việt bản dài
│       ├── 05_SCRIPT.md                       # Tầng 5: Kịch bản tiếng Việt
│       ├── 05b_VOICE_PRODUCTION.md            # Cấu hình giọng đọc tiếng Việt
│       ├── 08_FINAL_QC.md                     # Tầng 8: Kiểm định bản dựng tiếng Việt
│       ├── clips/                             # Các clip render trung gian
│       ├── produce/                           # Thư mục làm việc của công cụ dựng
│       └── publish/                           # Gói đăng bài tiếng Việt (Publish-Pack)
└── short/                                     # Bản video ngắn (9:16)
    ├── 03_DIRECTOR_BLUEPRINT.md               # Tầng 3: Thiết kế đạo diễn 9:16
    ├── 04_STORY_ARCHITECTURE.md               # Tầng 4: Cấu trúc Hook & Beat 9:16
    ├── 06_VISUAL_STORYBOARD.md                # Tầng 6: Phân cảnh hình ảnh 9:16
    ├── 06b_AUDIO_DESIGN.md                    # Tầng 6b: Thiết kế âm thanh 9:16
    ├── 07_REVIEW_REPORT.md                    # Tầng 7: Báo cáo phản biện 5 vai 9:16
    ├── storyboard/                            # Khung hình mẫu 9:16
    ├── en/                                    # Nhánh tiếng Anh bản ngắn
    │   ├── 05_SCRIPT.md                       # Tầng 5: Kịch bản tiếng Anh 9:16
    │   ├── 05b_VOICE_PRODUCTION.md            # Cấu hình giọng đọc
    │   ├── 08_FINAL_QC.md                     # Tầng 8: Kiểm định bản dựng ngắn EN
    │   ├── clips/                             # Các clip render
    │   ├── produce/                           # Thư mục công cụ dựng
    │   └── publish/                           # Gói đăng YouTube Shorts / Reels
    └── vi/                                    # Nhánh tiếng Việt bản ngắn
        ├── 05_SCRIPT.md                       # Tầng 5: Kịch bản tiếng Việt 9:16
        ├── 05b_VOICE_PRODUCTION.md            # Cấu hình giọng đọc
        ├── 08_FINAL_QC.md                     # Tầng 8: Kiểm định bản dựng ngắn VI
        ├── clips/                             # Các clip render
        ├── produce/                           # Thư mục công cụ dựng
        └── publish/                           # Gói đăng YouTube Shorts / Reels
```

---

## 5. Hướng dẫn sử dụng kịch bản dòng lệnh

1. **Khởi tạo thư mục video mới:**
   ```bash
   python Docs/Documentary-System/scripts/init_video.py \
       --target-dir Docs/Niches/[Mã_Ngách]/videos \
       --slug [slug-video] \
       --title "[Tiêu đề tập phim]" \
       --formats long,short \
       --langs en,vi
   ```
2. **Khởi tạo thư mục ngách mới:**
   ```bash
   python Docs/Documentary-System/scripts/init_niche.py \
       --target-dir Docs/Niches \
       --id AMN-xx \
       --slug [Niche-Slug] \
       --title "[Tên ngách phim tài liệu]"
   ```
