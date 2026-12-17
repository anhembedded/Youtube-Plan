# DIAGRAM LIÊN KẾT NHÂN VẬT — VẬT PHẨM — TRẠNG THÁI (DONGHUA NHẤT QUÁN)

> Bản đồ trực quan đi kèm `Bo-kit-nhat-quan-donghua.md` (mục 9–12) và `Rule-nhat-quan-donghua-3D.md`.
> Mục đích: nhìn một hình là biết **ai liên quan ai, ai cầm vật gì, vật đang ở đâu, đồ/thương tích đang ở giai đoạn nào,
> cảnh nào gây ra thay đổi, hồi tưởng lấy trạng thái lúc nào, prompt/QC/source của cảnh nằm ở đâu**.
> Mỗi tập copy file này thành `Diagram-tap-XX.md`, thay ví dụ mẫu bằng nhân vật/vật phẩm thật của tập,
> cập nhật diagram **cùng lúc** với ba sổ liên tục — diagram lệch sổ = chưa qua QC.

---

## 0. Cách đọc trong 30 giây

1. **Hộp = thực thể** (nhân vật, vật phẩm, trang phục, thương tích, địa điểm, sự kiện, cảnh, mốc thời gian…).
   Mỗi hộp có **mã ID** cố định, không đổi xuyên tập/loạt.
2. **Mũi tên = liên kết**, nhãn trên mũi tên ghi **quan hệ + cảnh + mốc truyện**: ví dụ
   `NV-01 -- cầm tay phải (c.14, T0) --> VP-01`. Đọc theo chiều mũi tên.
3. **Màu hộp = loại thực thể** (bảng mục 1). **Kiểu nét = trạng thái thời gian**:
   nét liền = hiện tại đang đúng; nét đứt = quá khứ/hồi tưởng/đã kết thúc; nét chấm đỏ = **cấm xuất hiện**
   (đã mất, chưa xuất hiện, tương lai trong hồi tưởng); mũi tên hai đầu = quan hệ qua lại.
4. Muốn biết trạng thái tại một cảnh: tìm hộp cảnh `C-xx` → đi theo mọi mũi tên chạm vào cảnh đó →
   đối chiếu STATE LOCK của cảnh. Muốn biết vì sao vật biến mất: đi ngược mũi tên tới sự kiện `SK-xx` gây ra.
5. Mọi thay đổi trạng thái **phải có một sự kiện gây ra** (mua, cho, mất, bị thương, chữa, vá, tìm lại).
   Không có sự kiện mà trạng thái đổi = lỗi liên tục, tạo lại cảnh hoặc sửa sổ trước.

---

## 1. Ký hiệu: màu, hình, nét, mã ID

### 1.1. Mã ID liên kết chéo giữa các sổ

| Tiền tố | Thực thể | Ví dụ | Sổ/hồ sơ gốc |
|---|---|---|---|
| `NV-` | Nhân vật | `NV-01 Aladdin` | Thẻ nhân vật + bảng tham chiếu |
| `VP-` | Vật phẩm/đạo cụ kể chuyện | `VP-01 Đèn thần` | Sổ vật phẩm |
| `TP-` | Trang phục (mỗi phiên bản một mã) | `TP-01b Áo vá vai trái` | Sổ trang phục |
| `TT-` | Thương tích/dấu vết cơ thể | `TT-01 Sẹo cẳng tay trái` | Sổ thương tích |
| `DD-` | Địa điểm/bối cảnh | `DD-02 Hang kho báu` | Thẻ bối cảnh |
| `SK-` | Sự kiện gây thay đổi trạng thái | `SK-07 Mất đèn` | Kịch bản + ba sổ |
| `C-` | Cảnh (thứ tự chiếu) | `C-14` | Bảng cảnh |
| `TG-` / `T` | Mốc thời gian truyện | `T0`, `T-10 năm`, `T+3 ngày` | Bảng mốc hồi tưởng |
| `G-` | Giọng ghim + màu phụ đề | `G-01` | Hồ sơ giọng 05b |
| `REF-` | Bảng tham chiếu đã duyệt | `REF-NV01` | Hồ sơ tập |
| `PRM-` | Prompt nguyên văn của cảnh | `PRM-C14` | Bảng cảnh |
| `QC-` | Kết quả QC của cảnh/lô | `QC-C14` | Báo cáo QC |
| `SRC-` | Thư mục source gốc Drive | `SRC-nn/03-...` | Mục lục SHA-256 |

Quy tắc mã: **không tái dùng mã** cho thực thể khác; phiên bản mới thêm hậu tố chữ (`TP-01 → TP-01b` sau khi vá);
thực thể bị phá hủy/mất vĩnh viễn giữ mã, trạng thái ghi `kết thúc`, không xóa khỏi diagram (để QC biết mà cấm).

### 1.2. Màu và hình hộp (chuẩn toàn loạt)

| Loại | Màu nền | Hình | Ghi chú |
|---|---|---|---|
| Nhân vật chính | Xanh dương nhạt | Bo tròn | Nhân vật phụ: xanh nhạt hơn, viền mỏng |
| Vật phẩm | Vàng nhạt | Chữ nhật | Vật phép/quan trọng: viền vàng đậm |
| Trang phục | Tím nhạt | Chữ nhật | Ghi mã phiên bản trong hộp |
| Thương tích/sẹo | Đỏ nhạt | Chữ nhật | Sẹo cố định: viền đỏ đậm |
| Địa điểm | Xanh lá nhạt | Chữ nhật | Kèm bảng màu/hướng sáng |
| Sự kiện | Cam nhạt | Hình thoi/lục giác | Điểm gây thay đổi trạng thái |
| Cảnh | Xám nhạt | Chữ nhật nhỏ | `C-xx` + mốc truyện |
| Mốc thời gian/hồi tưởng | Nâu vàng nhạt | Bo tròn | Hồi tưởng thêm dấu hiệu hình ảnh chuẩn |
| Giọng/màu phụ đề | Hồng nhạt | Bo tròn nhỏ | Một nhân vật một giọng một màu |
| Prompt/tham chiếu/QC/source | Xám xanh nhạt | Chữ nhật | Khối sản xuất, không phải trong truyện |

### 1.3. Kiểu mũi tên

| Nét | Nghĩa | Ví dụ nhãn |
|---|---|---|
| Liền, một chiều | Quan hệ/trạng thái đang đúng ở hiện tại truyện | `cầm tay phải (c.14)` |
| Liền, hai chiều | Quan hệ qua lại | `vợ chồng`, `đồng minh` |
| Đứt | Đã kết thúc / thuộc quá khứ / hồi tưởng | `từng sở hữu (trước c.20)` |
| Chấm đỏ | Cấm xuất hiện tại cảnh/mốc đó | `CẤM: đã mất ở c.20` |
| Dày | Liên kết khóa cứng (không được đổi) | nhân vật ↔ giọng, nhân vật ↔ mặt tham chiếu |
| Mảnh | Liên kết phụ/tham khảo | cảnh ↔ thumbnail, cảnh ↔ Shorts lấy từ cảnh |

Nhãn mũi tên bắt buộc đủ 3 phần khi là trạng thái: **quan hệ (cảnh bắt đầu–cảnh kết thúc, mốc truyện)**.
Ví dụ: `đeo ngón trỏ phải (c.12–c.31, T0)`, `cất tại DD-03 (c.21–c.40)`, `mất tại SK-07 (c.20)`.

---

## 2. Sơ đồ tổng thể thực thể (bản đồ chính mỗi tập)

```mermaid
flowchart LR
    subgraph NGUOI["NHÂN VẬT & QUAN HỆ"]
        NV1["NV-01 Nhân vật chính"]:::nv
        NV2["NV-02 Người thân"]:::nvphu
        NV3["NV-03 Đồng minh"]:::nvphu
        NV4["NV-04 Đối thủ"]:::nvphu
        NV1 <-->|"gia đình / vợ chồng"| NV2
        NV1 <-->|"đồng minh (từ c.xx)"| NV3
        NV1 <-->|"đối thủ (từ c.xx)"| NV4
        NV2 -.->|"từng thân, nay xa cách"| NV4
    end
    subgraph DO["VẬT PHẨM - TRANG PHỤC - CƠ THỂ"]
        VP1["VP-01 Vật quan trọng"]:::vp
        VP2["VP-02 Vật thường ngày"]:::vp
        TP1["TP-01 Trang phục v1"]:::tp
        TT1["TT-01 Thương tích/sẹo"]:::tt
    end
    subgraph NOI["ĐỊA ĐIỂM"]
        DD1["DD-01 Nhà"]:::dd
        DD2["DD-02 Nơi cất vật"]:::dd
    end
    NV1 -->|"sở hữu / cầm / đeo (c.xx–c.yy)"| VP1
    NV1 -->|"cầm thường ngày"| VP2
    NV3 -->|"giữ hộ (c.aa–c.bb)"| VP1
    VP1 -->|"cất tại (khi không cầm)"| DD2
    NV1 -->|"mặc TP-01 (c.01–c.xx)"| TP1
    NV1 -->|"bị thương vị trí... (từ SK-xx)"| TT1
    TT1 -->|"áo rách trùng vị trí"| TP1
    NV1 -->|"sống / xuất hiện tại"| DD1
    NV4 -.->|"từng chiếm giữ VP-01"| VP1
    classDef nv fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    classDef nvphu fill:#eff6ff,stroke:#60a5fa
    classDef vp fill:#fef3c7,stroke:#d97706,stroke-width:2px
    classDef tp fill:#ede9fe,stroke:#7c3aed
    classDef tt fill:#fee2e2,stroke:#dc2626
    classDef dd fill:#dcfce7,stroke:#16a34a
```

Đọc bản đồ chính theo 4 câu hỏi: **ai với ai** (cụm trái), **ai giữ vật gì/đang mặc gì/bị thương đâu**
(mũi tên từ nhân vật sang cụm giữa), **vật cất ở đâu** (vật → địa điểm), **quan hệ nào đã kết thúc**
(nét đứt). Cảnh/sự kiện/mốc thời gian nằm ở sơ đồ mục 4–5, không nhồi vào bản đồ chính cho dễ nhìn.

### 2.1. Bảng loại liên kết chuẩn (dùng đúng từ này trên nhãn mũi tên)

| Nhóm | Liên kết | Chiều | Ghi kèm bắt buộc |
|---|---|---|---|
| Quan hệ người | gia đình, vợ chồng, cha mẹ–con, anh em, thầy–trò, chủ–tớ, đồng minh, đối thủ, ân nhân, kẻ thù | hai chiều | từ cảnh nào, có đổi phe không |
| Nhân vật ↔ vật | sở hữu, cầm (tay trái/phải), đeo (vị trí), mang trên lưng, giữ hộ, cho, tặng, bán, trộm, cướp, trả lại | một chiều | cảnh bắt đầu–kết thúc, tay/vị trí |
| Vật ↔ nơi | cất tại, giấu tại, rơi tại, chôn tại, treo tại | một chiều | địa điểm + vị trí cụ thể trong nơi |
| Vật ↔ vật | đựng trong, gắn trên, là chìa khóa của, cặp với | một chiều | ví dụ nhẫn ↔ thần nhẫn, đèn ↔ thần đèn |
| Nhân vật ↔ trang phục | mặc, thay sang, cởi bỏ, được tặng | một chiều | mã phiên bản + cảnh thay đồ |
| Trang phục ↔ tình trạng | rách tại, bẩn tại, ướt, vá tại, giặt sạch | một chiều | vị trí + cảnh gây ra + cảnh xử lý |
| Nhân vật ↔ thương tích | bị thương tại, băng bó, đang lành, thành sẹo | một chiều | bên trái/phải, giai đoạn theo cảnh |
| Nhân vật ↔ địa điểm | sống tại, đến, rời, bị giam tại, trốn tại | một chiều | mốc truyện |
| Sự kiện ↔ mọi thứ | gây ra, làm mất, làm hỏng, chữa lành, tìm lại | một chiều | cảnh sự kiện |
| Cảnh ↔ sản xuất | dùng prompt, dùng tham chiếu, STATE LOCK, QC, source | một chiều | mã PRM/REF/QC/SRC |
| Nhân vật ↔ giọng | giọng ghim, màu phụ đề, thẻ cá tính | dày, hai chiều | mã G + màu hex phụ đề |

---

## 3. Vòng đời và chuyển trạng thái

### 3.1. Vật phẩm (mỗi vật một vòng đời, tại một thời điểm chỉ một trạng thái)

```mermaid
stateDiagram-v2
    [*] --> ChuaXuatHien: chưa tới cảnh giới thiệu
    ChuaXuatHien --> DangCam: SK nhận/tìm thấy (c.xx)
    DangCam --> DangDeo: đeo lên (ghi vị trí)
    DangDeo --> DangCam: tháo ra
    DangCam --> CatTaiNoi: cất/giấu (ghi DD + vị trí)
    CatTaiNoi --> DangCam: lấy ra dùng lại (đúng nguyên hình)
    DangCam --> NguoiKhacGiu: cho/gửi/trộm/cướp (ghi NV nhận)
    NguoiKhacGiu --> DangCam: trả lại / lấy lại
    DangCam --> BiMat: SK làm mất (CẤM xuất hiện)
    CatTaiNoi --> BiMat: nơi cất bị lộ/cháy
    BiMat --> DangCam: SK tìm thấy (bắt buộc có cảnh)
    DangCam --> BiPhaHuy: SK phá hủy (CẤM vĩnh viễn)
    BiPhaHuy --> DangCam: chỉ khi SK sửa/tái tạo rõ ràng
    BiPhaHuy --> [*]
```

Luật cứng: trạng thái `BiMat`/`BiPhaHuy`/`ChuaXuatHien` → prompt mọi cảnh sau ghi vào
**Props absent/forbidden**; vật cất lâu lấy ra phải đúng hình dáng/màu/vết xước lần đầu
(đối chiếu ảnh tham chiếu vật, không vẽ lại theo trí nhớ).

### 3.2. Trang phục (phiên bản nối tiếp, không nhảy ngược)

```mermaid
stateDiagram-v2
    [*] --> TPv1_Sach: mặc từ đầu tập
    TPv1_Sach --> TPv1_BanUot: SK bẩn/ướt (ghi vị trí)
    TPv1_BanUot --> TPv1_Sach: giặt + đủ thời gian truyện
    TPv1_Sach --> TPv1_Rach: SK rách (trùng vị trí thương nếu có)
    TPv1_Rach --> TPv1b_Va: vá (đường chỉ khác màu, còn thấy các cảnh sau)
    TPv1_Sach --> TPv2_Moi: SK mua/được tặng + cảnh thay đồ
    TPv1b_Va --> TPv2_Moi: thay bộ mới
    TPv2_Moi --> TPv2_Rach: rách tiếp (phiên bản mới)
    TPv2_Moi --> [*]: cuối tập, kế thừa tập sau
```

Luật cứng: đổi bộ phải có **cảnh thay đồ** hoặc khoảng thời gian hợp lý ghi sổ; đã sang `TPv2`
thì không tự quay lại `TPv1` trừ hồi tưởng/mặc lại có lý do; vết vá/bẩn không tự biến mất giữa hai cảnh nối tiếp.

### 3.3. Thương tích (diễn tiến một chiều theo thời gian truyện)

```mermaid
stateDiagram-v2
    [*] --> LanhLan
    LanhLan --> MoiBiThuong: SK gây thương (vị trí + bên trái/phải)
    MoiBiThuong --> BangBo: băng/thuốc (băng là đạo cụ có trạng thái)
    BangBo --> ThayBang: thay băng theo ngày truyện
    ThayBang --> VetDoNhat: tháo băng
    VetDoNhat --> SeoMo: thành sẹo (ghi vào thẻ nhân vật, xuyên loạt)
    VetDoNhat --> LanhLan: mất hẳn (thương nhẹ + đủ thời gian, chọn 1 trong 2)
    SeoMo --> [*]: giữ xuyên loạt
```

Luật cứng: không nhảy bên trái/phải; không lành trong cùng ngày truyện; áo rách **trùng vị trí** vết thương;
hồi tưởng trước SK gây thương thì **không có** vết thương/sẹo/băng.

### 3.4. Quan hệ nhân vật (đổi phe phải có sự kiện)

```mermaid
stateDiagram-v2
    [*] --> ChuaGap
    ChuaGap --> QuenBiet: SK gặp lần đầu
    QuenBiet --> DongMinh: SK giúp đỡ/kết giao
    QuenBiet --> DoiThu: SK xung đột
    DongMinh --> DoiThu: SK phản bội/hiểu lầm
    DoiThu --> DongMinh: SK hòa giải/cứu mạng
    DongMinh --> GiaDinh: kết hôn/nhận nuôi
    DoiThu --> [*]: chết/bị bắt/rời truyện (ghi cảnh)
    GiaDinh --> [*]
```

---

## 4. Sự kiện ↔ cảnh ↔ mốc thời gian ↔ hồi tưởng

```mermaid
flowchart LR
    subgraph CHIEU["THỨ TỰ CHIẾU TRÊN VIDEO"]
        C1["C-01"]:::c --> C2["C-02"]:::c --> C3["C-03 HỒI TƯỞNG"]:::ht --> C4["C-04 về hiện tại"]:::c --> C5["C-05"]:::c
    end
    subgraph MOC["MỐC THỜI GIAN TRUYỆN"]
        T0["T0 hiện tại"]:::tg
        Ttru["T-10 năm"]:::tg
    end
    C1 -->|"mốc"| T0
    C2 -->|"mốc"| T0
    C3 -->|"mốc (trạng thái quá khứ)"| Ttru
    C4 -->|"mốc (khớp khung C-02)"| T0
    C5 -->|"mốc"| T0
    SK1["SK-01 Vật kích hoạt nhớ"]:::sk -->|"mở hồi tưởng"| C3
    C3 -->|"neo đóng: trở lại khung C-02"| C4
    classDef c fill:#f3f4f6,stroke:#6b7280
    classDef ht fill:#fef3c7,stroke:#b45309,stroke-width:2px
    classDef tg fill:#ffedd5,stroke:#ea580c
    classDef sk fill:#ffedd5,stroke:#ea580c,stroke-width:2px
```

Bảng tra nhanh hồi tưởng (điền mỗi tập):

| Cảnh chiếu | Mốc truyện | Tuổi/diện mạo | Trang phục | Vật có mặt | Vật/thương CẤM (tương lai) | Dấu hiệu hình ảnh |
|---|---|---|---|---|---|---|
| C-03 | T-10 năm | trẻ hơn 10 tuổi, chưa râu | TP-00 đồ thời trẻ | VP-02 | VP-01, TT-01, TP-02 | màu ấm ngả vàng + viền mờ + âm vang xa |

Luật cứng: trạng thái lấy theo **mốc truyện**, không theo thứ tự chiếu; khung đầu tiên sau hồi tưởng
khớp khung cuối trước hồi tưởng; một bộ dấu hiệu hồi tưởng cố định toàn loạt.

### 4.1. Dòng sự kiện gây thay đổi (timeline trạng thái)

```mermaid
flowchart LR
    SKa["SK-01 Nhận vật<br/>c.05"]:::sk --> SKb["SK-02 Bị thương<br/>c.18"]:::sk --> SKc["SK-03 Mất vật<br/>c.20"]:::sk --> SKd["SK-04 Chữa + vá áo<br/>c.24"]:::sk --> SKe["SK-05 Tìm lại vật<br/>c.41"]:::sk
    SKa -.->|"VP-01: chưa có → cầm"| VPx["VP-01"]:::vp
    SKb -.->|"TT-01: lành → máu+băng; TP-01 rách"| TTx["TT-01 / TP-01"]:::tt
    SKc -.->|"VP-01: cầm → mất (CẤM c.21–c.40)"| VPx
    SKd -.->|"TT-01: băng → vết đỏ; TP-01 → TP-01b vá"| TTx
    SKe -.->|"VP-01: mất → cầm (đúng nguyên hình)"| VPx
    classDef sk fill:#ffedd5,stroke:#ea580c,stroke-width:2px
    classDef vp fill:#fef3c7,stroke:#d97706
    classDef tt fill:#fee2e2,stroke:#dc2626
```

Mỗi mũi tên đứt từ sự kiện phải ghi **trạng thái trước → sau**. QC liên tục rà timeline này trước:
cảnh nào trạng thái không khớp đoạn timeline tương ứng là cảnh sai.

---

## 5. Cảnh ↔ prompt / tham chiếu / STATE LOCK / QC / source

```mermaid
flowchart TD
    C["C-14 Cảnh<br/>mốc T0, DD-02"]:::c
    C --> PRM["PRM-C14 Prompt nguyên văn<br/>CHARACTER + SCENE + STATE LOCK<br/>chỉ thay ACTION/CAMERA"]:::sx
    C --> REF["REF-NV01 mặt 3/4 + REF-DD02 bối cảnh<br/>đính kèm khi tạo"]:::sx
    C --> SL["STATE LOCK sinh từ 3 sổ<br/>mặc TP-01b · cầm VP-01 tay phải<br/>CẤM VP-03 · TT-01 vết đỏ"]:::sx
    C --> CLIP["Clip cảnh gốc<br/>cắt khựng 0,8–2s đầu<br/>khung cuối = khung đầu C-15"]:::sx
    CLIP --> QC["QC-C14 đạt/lệch/sửa<br/>mặt · liên tục · nối cảnh"]:::qc
    QC -->|"lệch: tạo lại cảnh, QC lại 2 nối kề"| CLIP
    QC -->|"đạt"| TEST["Ghép test → chủ kênh duyệt"]:::qc
    TEST --> FINAL["Final Full HD + Shorts sau duyệt"]:::qc
    C --> SRC["SRC Drive 09-Source-goc<br/>02 prompt/sổ · 03 clip gốc<br/>04 giọng · 06 QC/timing"]:::sx
    classDef c fill:#f3f4f6,stroke:#6b7280,stroke-width:2px
    classDef sx fill:#e0e7ff,stroke:#4f46e5
    classDef qc fill:#dcfce7,stroke:#16a34a
```

### 5.1. Nhân vật ↔ giọng / màu phụ đề (khóa cứng)

```mermaid
flowchart LR
    NV1["NV-01"]:::nv ===|"G-01 giọng ghim xuyên loạt<br/>màu phụ đề #FFD966"| G1["Giọng + màu 1"]:::g
    NV2["NV-02"]:::nv ===|"G-02 · màu #7FDBCA"| G2["Giọng + màu 2"]:::g
    NV3["NV-03"]:::nv ===|"G-03 · màu #F4A7B9"| G3["Giọng + màu 3"]:::g
    classDef nv fill:#dbeafe,stroke:#2563eb
    classDef g fill:#fce7f3,stroke:#db2777
```

Một nhân vật một giọng một màu phụ đề; người dẫn một màu riêng không trùng nhân vật;
đổi giọng/màu giữa tập = lỗi, sửa bằng tạo lại dòng/cảnh, không đổi bảng gán.

---

## 6. Dòng sản xuất DG0–DG7 và vòng sửa lỗi QC

```mermaid
flowchart TD
    DG0["DG0 Kịch bản 56–72 cảnh<br/>mốc truyện + thẻ diễn xuất"] --> DG1["DG1 Khóa tài sản<br/>thẻ + tham chiếu + 3 sổ + diagram này"]
    DG1 -->|"chủ kênh duyệt tạo hình"| DG2["DG2 Bảng cảnh<br/>prompt + STATE LOCK từng cảnh"]
    DG2 --> DG3["DG3 Tạo theo lô 5–8 cảnh<br/>song song, khung cuối→khung đầu"]
    DG3 --> DG4{"DG4 QC lô<br/>mặt + liên tục + nối"}
    DG4 -->|"lệch mặt/trạng thái"| FIX["Sửa sổ nếu sổ sai → tạo lại cảnh<br/>QC lại cảnh sửa + 2 nối kề"]
    FIX --> DG4
    DG4 -->|"đạt 100%"| DG5["DG5 Ghép test thấp<br/>giọng/phụ đề/nhạc/watermark"]
    DG5 --> DG6{"DG6 Chủ kênh duyệt test"}
    DG6 -->|"chưa duyệt: sửa theo góp ý"| DG2
    DG6 -->|"duyệt"| DG7["DG7 Final Full HD + Shorts + thumbnail<br/>zip VI+EN + Drive source gốc + SHA-256"]
```

Điểm diagram được cập nhật: **DG1** dựng bản đồ chính + timeline sự kiện; **DG2** sinh STATE LOCK từ diagram/sổ;
**DG4** QC đối chiếu diagram; kịch bản đổi ở bất kỳ cổng nào → cập nhật sổ + diagram trước, rà cảnh bị ảnh hưởng sau.

---

## 7. Sơ đồ thư mục source gốc Drive (09-Source-goc)

```mermaid
flowchart TD
    TAP["Thư mục tập trên Drive"]:::root
    TAP --> F1["01–07 Video dài/Shorts VI-EN<br/>thumbnail · tài liệu · nhạc · ảnh gốc"]:::f
    TAP --> SRC["09-Source-goc<br/>(toàn bộ source, bắt buộc)"]:::src
    SRC --> S1["01-Kich-ban<br/>VI/EN cuối + thẻ diễn xuất"]:::f
    SRC --> S2["02-Prompt-tham-chieu-so-lien-tuc<br/>prompt nguyên văn · thẻ/tham chiếu<br/>3 sổ · diagram liên kết · mốc hồi tưởng"]:::f
    SRC --> S3["03-Anh-clip-canh-goc<br/>độ phân giải gốc · bản cắt khựng<br/>khung đầu/cuối"]:::f
    SRC --> S4["04-Giong<br/>từng câu VI/EN + hồ sơ 05b"]:::f
    SRC --> S5["05-Nhac-phu-de<br/>nhạc gốc + ASS/SRT"]:::f
    SRC --> S6["06-Du-lieu-dung-QC<br/>timing · điểm cắt/hòa · QC"]:::f
    SRC --> S7["07-Thumbnail-goc-tai-lieu-dang"]:::f
    SRC --> IDX["Mục lục SHA-256<br/>thiếu mục ghi rõ lý do"]:::idx
    classDef root fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    classDef src fill:#fef3c7,stroke:#d97706,stroke-width:2px
    classDef f fill:#f3f4f6,stroke:#6b7280
    classDef idx fill:#dcfce7,stroke:#16a34a
```

Diagram của tập lưu tại `02-Prompt-tham-chieu-so-lien-tuc/Diagram-tap-XX.md` (+ bản HTML xem nhanh nếu có),
nằm cùng chỗ với ba sổ để mở một thư mục là thấy toàn bộ liên kết.

---

## 8. Ví dụ mẫu điền sẵn: Aladdin — đèn, nhẫn, trang phục, thương tích

> Ví dụ minh họa cách đọc (cảnh số tượng trưng theo cấu trúc truyện; tập thật thay bằng số cảnh thật).

```mermaid
flowchart LR
    subgraph NV["NHÂN VẬT"]
        ALA["NV-01 Aladdin"]:::nv
        ME["NV-02 Mẹ Aladdin"]:::nvphu
        PS["NV-03 Pháp sư"]:::nvphu
        CC["NV-04 Công chúa"]:::nvphu
        ALA <-->|"mẹ – con"| ME
        ALA <-->|"đối thủ (từ SK-01 lừa vào hang)"| PS
        ALA <-->|"vợ chồng (từ c.28)"| CC
    end
    DEN["VP-01 Đèn thần<br/>khói xanh từ đèn"]:::vp
    NHAN["VP-02 Nhẫn thần<br/>khói bạc-vàng từ nhẫn"]:::vp
    TP1["TP-01 Đồ nghèo vá vai"]:::tp
    TP2["TP-02 Đồ giàu sau khi cưới"]:::tp
    TT1["TT-01 Trầy cẳng tay trái<br/>c.12 máu → c.16 vết đỏ"]:::tt
    HANG["DD-01 Hang kho báu"]:::dd
    NHA["DD-02 Nhà Aladdin"]:::dd
    ALA -->|"cầm/đeo nhẫn ngón trỏ phải (c.12–cuối)"| NHAN
    ALA -->|"sở hữu đèn (c.14–c.30)"| DEN
    PS -->|"cướp đèn SK-09 (c.31–c.35)"| DEN
    ALA -->|"lấy lại đèn SK-11 (c.36)"| DEN
    DEN -->|"cất tại nhà khi không dùng"| NHA
    ALA -->|"mặc (c.01–c.27)"| TP1
    ALA -->|"thay đồ cưới SK-08 (c.28–cuối)"| TP2
    ALA -->|"bị thương trong hang SK-03"| TT1
    TT1 -->|"tay áo TP-01 rách trùng vị trí"| TP1
    ALA -->|"vào hang c.10–c.13"| HANG
    ALA -.->|"CẤM: hồi tưởng T-5 năm chưa có đèn/nhẫn/sẹo/TP-02"| DEN
    classDef nv fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    classDef nvphu fill:#eff6ff,stroke:#60a5fa
    classDef vp fill:#fef3c7,stroke:#d97706,stroke-width:2px
    classDef tp fill:#ede9fe,stroke:#7c3aed
    classDef tt fill:#fee2e2,stroke:#dc2626
    classDef dd fill:#dcfce7,stroke:#16a34a
```

Đọc ví dụ: tại **c.32** (pháp sư đã cướp đèn) STATE LOCK của Aladdin phải là:
mặc `TP-02`, đeo `VP-02` nhẫn tay phải, **CẤM `VP-01` đèn trong tay Aladdin** (đèn đang ở pháp sư),
`TT-01` đã vết đỏ/sẹo mờ, không băng. Tại **hồi tưởng T-5 năm**: mặc `TP-01` nguyên vẹn,
không đèn, không nhẫn, không sẹo — mũi tên chấm đỏ nhắc QC chặn rò trạng thái tương lai.
Thần đèn chỉ hiện từ `VP-01` khói xanh, thần nhẫn chỉ từ `VP-02` khói bạc-vàng, pháp sư người thật không khói:
liên kết vật ↔ nhân vật thần ghi ngay trên hộp vật để không nhầm như lỗi cảnh thần nhẫn trước đây.

### 8.1. Bảng tra trạng thái theo cảnh (kèm diagram, điền mỗi tập)

| Cảnh | Mốc | NV-01 mặc | NV-01 cầm/đeo | CẤM xuất hiện | TT-01 | Địa điểm |
|---|---|---|---|---|---|---|
| C-05 | T0 | TP-01 sạch | — | VP-01, VP-02 | chưa bị thương | DD-02 |
| C-12 | T0 | TP-01 rách tay trái | VP-02 nhẫn tay phải | VP-01 trong tay | máu + chưa băng | DD-01 |
| C-20 | T0 | TP-01 vá (TP-01b) | VP-01 đèn, VP-02 nhẫn | — | vết đỏ nhạt | DD-02 |
| C-32 | T0 | TP-02 | VP-02 nhẫn | VP-01 trong tay Aladdin | sẹo mờ | DD-02 |
| C-HT | T-5 năm | TP-01 nguyên vẹn | — | VP-01, VP-02, TT-01, TP-02 | không có | DD-02 |

Bảng này là bản rút gọn của STATE LOCK toàn tập: QC quét từng dòng đối chiếu khung hình cảnh tương ứng.

---

## 9. Quy trình cập nhật diagram (ai sửa, sửa khi nào)

1. **DG1 khóa tài sản:** dựng bản đồ chính (mục 2) + timeline sự kiện (mục 4.1) từ kịch bản và ba sổ;
   mọi vật/trang phục/thương tích trong sổ phải có hộp trong diagram và ngược lại.
2. **Kịch bản đổi:** thêm/sửa sự kiện `SK-xx` trước → cập nhật sổ → cập nhật mũi tên + bảng tra cảnh →
   rà mọi cảnh sau điểm đổi, sinh lại STATE LOCK các cảnh bị ảnh hưởng.
3. **QC DG4:** đối chiếu khung đầu/giữa/cuối từng cảnh với bảng tra trạng thái; lệch ghi mã thực thể
   (ví dụ `VP-01 sai tay cầm C-14`) trong báo cáo QC để truy vết nhanh.
4. **Cuối tập DG7:** diagram bản cuối + ba sổ + bảng tra lưu vào source gốc Drive mục 02;
   thực thể kế thừa loạt (sẹo, vật còn giữ, quan hệ) đánh dấu `kế thừa` để tập sau mở diagram là nối tiếp được.
5. **Cấm:** xóa hộp/mũi tên của trạng thái đã kết thúc (chuyển nét đứt/chấm đỏ thay vì xóa);
   đổi mã ID giữa chừng; để diagram và sổ lệch nhau khi giao test/final.

## 10. Mẫu trống copy cho tập mới

```mermaid
flowchart LR
    NV1["NV-01 "]:::nv <-->|"quan hệ (từ c..)"| NV2["NV-02 "]:::nvphu
    NV1 -->|"cầm/đeo (c..–c..)"| VP1["VP-01 "]:::vp
    VP1 -->|"cất tại"| DD1["DD-01 "]:::dd
    NV1 -->|"mặc (c..–c..)"| TP1["TP-01 "]:::tp
    NV1 -->|"thương tích (từ SK-..)"| TT1["TT-01 "]:::tt
    NV1 -.->|"CẤM (đã mất/chưa có)"| VP2["VP-02 "]:::vp
    classDef nv fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    classDef nvphu fill:#eff6ff,stroke:#60a5fa
    classDef vp fill:#fef3c7,stroke:#d97706,stroke-width:2px
    classDef tp fill:#ede9fe,stroke:#7c3aed
    classDef tt fill:#fee2e2,stroke:#dc2626
    classDef dd fill:#dcfce7,stroke:#16a34a
```

Checklist mở tập mới: [ ] bản đồ chính đủ nhân vật/vật/đồ/thương/địa điểm ·
[ ] timeline sự kiện phủ mọi thay đổi trạng thái · [ ] bảng tra cảnh đủ 56–72 dòng ·
[ ] hồi tưởng có bảng cấm tương lai · [ ] giọng/màu phụ đề khóa cứng · [ ] diagram lưu source gốc mục 02.
