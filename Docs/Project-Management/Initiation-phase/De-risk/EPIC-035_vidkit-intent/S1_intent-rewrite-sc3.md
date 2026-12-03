# EPIC-035 S-1 — AI viết cảnh bằng ý định thì vidkit có dựng ra đúng cảnh đó không, và ngắn hơn bao nhiêu

- **Linked risk:** EPIC-035 chọn hướng "module `intent` dịch ý định thành lớp" mà chưa thử; nếu ý định không diễn tả được một cảnh thật, hay không ngắn hơn, cả epic xây lệch.
- **Question:** Một cảnh thật nhiều lớp của `VP-021_en` có viết lại được bằng ý định ngắn, để một bộ dịch đơn giản bung ra đúng các lớp cũ (cùng điểm ảnh), không?
- **Success rule:** Mức 1 (ý định cộng mặc định, máy quay vẫn ghi số): mọi khung của cảnh có `diff` = 0 so với bản gốc, và phần riêng của cảnh ngắn hơn ít nhất một nửa. Mức 2 (máy quay cũng sinh từ ý định): khung khác có thể chấp nhận bằng mắt, và cảnh không dài thêm.
- **Failure rule:** Mức 1 không ra `diff` = 0 (ý định thiếu thông tin), hay không ngắn hơn một nửa. Khi đó thử: giữ khóa thô, chỉ thêm mặc định ở gói.
- **Timebox:** một buổi (2026-12-02).
- **Verdict:** **Confirmed** cho cảnh thử (chi tiết ở Kết quả); chưa đo cả video.

## Cách làm
- **Cảnh:** `SC-3` của [`VP-021_en`](../../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-021_en/README.md), 12 lớp: bản đồ `map-journey` có tuyến và vùng, hai thẻ `info-card`, bốn dòng nguồn `source-tag`, một clip `footage-clip`, ba ảnh `pan-and-tilt-reveal` (một ảnh phủ trong suốt), một tông đêm `night-grade`; ba máy quay.
- **Bộ dịch tạm** (`expand.py`, ở phụ lục; không vào `tools/vidkit`): đọc ý định của cảnh, mặc định của gói ngách, sổ dữ liệu của video, rồi viết lại `scenes.json` với `SC-3` đã bung. Dữ liệu chia ba tầng:
  1. **Gói ngách** (viết một lần cho AMN-13): kiểu thẻ, vị trí dòng nguồn, kiểu bản đồ, tông "night", luật chuyển động `push`/`pull`.
  2. **Sổ của video** (dùng chung cho mọi cảnh của video): tọa độ địa danh, bảng màu vùng năm 1963, danh sách nguồn (`FRUS-352`…), cỡ ảnh và hộp chủ thể.
  3. **Cảnh** (AI viết): các shot, mỗi shot một câu "đến lời nào", thứ gì hiện, nguồn nào.
- **So:** `video-frame <dự án> --scene SC-3 --count 12 --compare <bản bung>` (tờ hai cột cũ và mới, `diff` từng khung); đếm dòng JSON thụt lề như tệp thật.

## Kết quả

| | Bản gốc | Mức 1 (ý định, máy quay ghi số) | Mức 2 (máy quay từ ý định) |
| :--- | :-: | :-: | :-: |
| Dòng riêng của cảnh (không tính âm thanh) | 487 | 75 | 66 |
| Giảm | — | -85% | -86% |
| Khung `diff` = 0 / 12 | — | **12 / 12** | 9 / 12 (3 khung shot 3 khác) |
| Lớp, máy quay sinh ra giống bản gốc | — | 12/12 lớp, 3/3 máy quay | 12/12 lớp; shot 4 trùng, shot 3 khác |

- **Mức 1:** bung ra đúng y 12 lớp và 3 máy quay (chỉ khác tên máy quay), 12 khung giống từng điểm ảnh. Phần riêng của cảnh từ 487 dòng còn 75 dòng.
- **Mức 2:** `move: pull` (kéo từ 0,9 lên 1,0 bề rộng vừa ảnh) ra đúng khung tay của shot 4 (711, 549, 1756,8 → 1952). `focus: soldiers, move: push` (đẩy từ 1,1 xuống 0,95 bề rộng hộp lính) ra khung khác khung tay của shot 3: tâm (719, 501,5) thay (711, 527), rộng 1511 → 1305 thay 1394 → 1251. Ảnh này chỉ là nền tối dưới tấm đồ họa EP03-GFX03, nên khác biệt chỉ thấy ở nền (`mean` 3,4, 90% điểm ảnh lệch nhẹ).
- **Chi phí một lần, không tính vào cảnh:** gói ngách 82 dòng (một lần cho cả ngách), sổ của video 199 dòng (dùng chung 15 cảnh; 160 dòng là bảng màu vùng, hiện đang chép lại trong từng bản đồ).

### Trước và sau (mức 1, 6 khung của SC-3: trái bản gốc, phải bản bung; mọi khung `diff 0.0`)
![SC-3 trước và sau, mức 1](images/S1_L1_sc3_before-after.jpg)

### Shot 3 ở mức 2 (trái khung tay, phải khung do `focus: soldiers, move: push` sinh ra)
![Shot 3 trước và sau, mức 2](images/S1_L2_shot3_before-after.jpg)

### Bản gốc (trích: một máy quay và ba lớp đầu; bảng màu vùng rút gọn còn 2 trong 11 vùng)
```json
{
 "cameras": {
  "c3_s11": {
   "picture": "VA-29",
   "keys": [
    {
     "t": 0.0,
     "x": 711.0,
     "y": 549.0,
     "w": 1756.8
    },
    {
     "t": "end",
     "x": 711.0,
     "y": 549.0,
     "w": 1952.0
    }
   ]
  }
 },
 "layers": [
  {
   "fx": "map-journey",
   "style": "plate",
   "look": "glass",
   "fill": true,
   "tilt": false,
   "label_scale": 1.35,
   "border_policy": "dashed",
   "subtitle_top": 0.78,
   "span": [
    0.0,
    {
     "say": "But that promise"
    }
   ],
   "window": [
    105.6,
    107.4,
    10.1,
    11.2
   ],
   "places": [
    {
     "name": "Saigon",
     "lon": 106.66,
     "lat": 10.78,
     "side": "right",
     "tier": "major"
    },
    {
     "name": "Long An",
     "lon": 106.4,
     "lat": 10.55,
     "side": "right",
     "tier": "major"
    }
   ],
   "push": 0.06,
   "fig": "",
   "footer": "DEC 1963 AUDIT · REGION 1 FOCUS",
   "map": {
    "layers": [
     "coast",
     "dashed_borders",
     "places",
     "tracks",
     "zones"
    ],
    "names": [
     "Saigon",
     "Long An"
    ]
   },
   "tracks": [
    {
     "points": [
      [
       106.66,
       10.78
      ],
      [
       106.4,
       10.55
      ]
     ],
     "kind": "arc",
     "label": "",
     "bend": -0.25
    }
   ],
   "route_span": [
    0.4,
    3.8
   ],
   "zones": [
    {
     "lon": 106.4,
     "lat": 10.55,
     "radius_km": 18,
     "label": "REGION 1",
     "colour": [
      192,
      57,
      43
     ],
     "start": 0.4
    }
   ],
   "land_dataset": "vn_seasia_10m_land.geojson",
   "border_dataset": "vn_seasia_10m_borders.geojson",
   "region_datasets": [
    "vn_1963_12_south_delta.geojson"
   ],
   "region_styles": {
    "*": {
     "colour": [
      110,
      124,
      145
     ],
     "fill_alpha": 0.14,
     "border_colour": [
      175,
      188,
      204
     ],
     "border_width": 1.2,
     "dashed": true
    },
    "Long An": {
     "colour": [
      192,
      57,
      43
     ],
     "fill_alpha": 0.42,
     "border_colour": [
      248,
      162,
      152
     ],
     "border_width": 2.4,
     "dashed": false
    },
    "…": "9 vùng nữa"
   }
  },
  {
   "fx": "info-card",
   "span": [
    0.0,
    {
     "say": "But that promise"
    }
   ],
   "y": 0.18,
   "size": 36,
   "column": [
    0.58,
    0.94
   ],
   "opacity": 0.92,
   "panel": true,
   "lines": [
    {
     "text": "REGION 1 · LONG AN",
     "style": "accent"
    },
    {
     "text": "Dec 1963 Inspection · Young, MAAG, Major Dao",
     "style": "body"
    }
   ]
  },
  {
   "fx": "source-tag",
   "category": "record",
   "badge": "PRIMARY CABLE",
   "country": "",
   "text": "FRUS IV/352 · Dec 1963",
   "y": 0.018,
   "x": 0.04,
   "size": 19,
   "span": [
    0.0,
    {
     "say": "But that promise"
    }
   ]
  }
 ]
}
```

### Bản ý định (cả cảnh, mức 2)
```json
{
 "name": "SC-3",
 "shots": [
  {
   "until": "But that promise",
   "map": {
    "window": [
     105.6,
     107.4,
     10.1,
     11.2
    ],
    "places": [
     "Saigon",
     "Long An"
    ],
    "route": [
     "Saigon",
     "Long An"
    ],
    "zone": {
     "at": "Long An",
     "km": 18,
     "label": "REGION 1"
    },
    "footer": "DEC 1963 AUDIT · REGION 1 FOCUS"
   },
   "card": [
    "REGION 1 · LONG AN",
    "Dec 1963 Inspection · Young, MAAG, Major Dao"
   ],
   "credit": "FRUS-352"
  },
  {
   "until": "There were too few",
   "clip": {
    "id": "VA-24a",
    "from": 5.5
   },
   "credit": "NARA-652988"
  },
  {
   "until": "For many settlements",
   "picture": {
    "id": "VA-29",
    "focus": "soldiers",
    "move": "push"
   },
   "over": "EP03-GFX03",
   "credit": "FRUS-352-p688"
  },
  {
   "until": "end",
   "picture": {
    "id": "VA-29",
    "move": "pull"
   },
   "mood": "night",
   "card": [
    "USOM REPORT · DEC 1963",
    "Relief arrived during daylight hours"
   ],
   "credit": "SC-CC22534"
  }
 ]
}
```

### Mặc định của gói (trích) và sổ của video (trích)
```json
{
 "card": {
  "y": 0.18,
  "size": 36,
  "column": [
   0.58,
   0.94
  ],
  "opacity": 0.92,
  "panel": true,
  "line_styles": [
   "accent",
   "body"
  ]
 },
 "credit": {
  "country": "",
  "y": 0.018,
  "x": 0.04,
  "size": 19,
  "right": {
   "y": 0.014,
   "x": 0.72,
   "size": 18
  }
 },
 "moods": {
  "night": {
   "darken": 0.5,
   "desaturate": 0.7
  }
 },
 "moves": {
  "push": {
   "of": "subject",
   "from": 1.1,
   "to": 0.95
  },
  "pull": {
   "of": "picture",
   "from": 0.9,
   "to": 1.0
  }
 }
}
```
```json
{
 "places": {
  "Saigon": [
   106.66,
   10.78
  ],
  "Long An": [
   106.4,
   10.55
  ]
 },
 "credits": {
  "FRUS-352": {
   "category": "record",
   "badge": "PRIMARY CABLE",
   "text": "FRUS IV/352 · Dec 1963"
  }
 },
 "pictures": {
  "VA-29": {
   "size": [
    1422,
    1098
   ],
   "subjects": {
    "soldiers": [
     32,
     411,
     1406,
     592
    ]
   }
  }
 }
}
```

## Phát hiện
1. **Ý định diễn tả được cả một cảnh thật nhiều lớp** mà không mất thông tin: mức 1 cho cùng điểm ảnh. Phần còn phải viết là nội dung thật (chữ trên thẻ, khung bản đồ, nguồn nào, đến lời nào), không còn kiểu dáng hay tọa độ.
2. **Phần lớn độ dài cũ là thứ lặp lại hay tra được:** kiểu dáng (về gói), bảng màu vùng và tọa độ địa danh (về sổ video, viết một lần), chữ của dòng nguồn (về sổ nguồn), màu của vùng sáng lấy từ bảng màu vùng của chính tỉnh đó.
3. **Máy quay từ ý định làm được cho chuyển động đơn giản** (`pull` ra đúng khung tay). Khung chặt vào chi tiết cần hộp chủ thể khai một lần trong sổ; luật `push` chung cho khung hơi khác khung tay, nên cần cách chỉnh nhẹ (ví dụ `tight`) hay vẫn dùng khóa thô.
4. **Bộ dịch cần thứ mà vidkit chưa có:** sổ nguồn (nay chữ nguồn nằm trong từng `source-tag`), bảng địa danh, hộp chủ thể theo ảnh (đã có khóa `subjects` cho lint của EPIC-034F, nhưng theo tệp cảnh, không theo ảnh), bảng màu vùng theo video.
5. **Công cụ:** `video-frame --compare` không dùng chung với `--scenes`; spike phải so theo chiều ngược (bản bung làm "cũ"). Nên cho dùng chung.

## Giới hạn
Một cảnh, một video, một ngách (AMN-13, bản dài 16:9); chưa thử video dọc, ngách AMN-8, cảnh có `motions` hay lời Việt. Số dòng cả tệp chưa đo: đích "giảm một nửa cả tệp" là ngoại suy từ một cảnh, chưa phải số đo. Mức 2 chỉ thử hai kiểu chuyển động. Bộ dịch là mã tạm, chưa có test, chưa kiểm lỗi đầu vào.

## Ảnh hưởng tới EPIC-035
- Task A dùng ba tầng dữ liệu (gói, sổ video, cảnh) và cú pháp shot ở trên làm điểm xuất phát; sổ nguồn, bảng địa danh, hộp chủ thể theo ảnh là đầu vào mới của thiết kế.
- Thêm cho task B hay task con: `--compare` dùng được với `--scenes`.

## Phụ lục: bộ dịch tạm dùng cho spike
```python
"""Throwaway spike expander (EPIC-035 S-1): intent scene -> the low-level scene vidkit already draws. Not product code."""
import json, sys

def say(x):
    return x if x == "end" else {"say": x}

def card(lines, pack, span):
    c = pack["card"]
    return {"fx": "info-card", "span": span, "y": c["y"], "size": c["size"], "column": c["column"], "opacity": c["opacity"], "panel": c["panel"],
            "lines": [{"text": t, "style": c["line_styles"][min(i, 1)]} for i, t in enumerate(lines)]}

def credit(cid, pack, reg, span):
    r, c = reg["credits"][cid], pack["credit"]
    pos = c["right"] if r.get("at") == "right" else c
    return {"fx": "source-tag", "category": r["category"], "badge": r["badge"], "country": c["country"], "text": r["text"], "y": pos["y"], "x": pos["x"], "size": pos["size"], "span": span}

def map_layer(m, pack, reg, span):
    p = pack["map"]
    places = [{"name": n, "lon": reg["places"][n][0], "lat": reg["places"][n][1], "side": "right", "tier": "major"} for n in m["places"]]
    out = {"fx": "map-journey", "style": p["style"], "look": p["look"], "fill": p["fill"], "tilt": p["tilt"], "label_scale": p["label_scale"], "border_policy": p["border_policy"],
           "subtitle_top": p["subtitle_top"], "span": span, "window": m["window"], "places": places, "push": p["push"], "fig": p["fig"], "footer": m["footer"],
           "map": {"layers": p["base_layers"] + ["places"] + (["tracks"] if m.get("route") else []) + (["zones"] if m.get("zone") else []), "names": m["places"]}}
    if m.get("route"):
        a, b = (reg["places"][n] for n in m["route"])
        out["tracks"] = [{"points": [a, b], "kind": "arc", "label": "", "bend": p["route_bend"]}]
        out["route_span"] = p["route_span"]
    if m.get("zone"):
        z = m["zone"]; lon, lat = reg["places"][z["at"]]
        out["zones"] = [{"lon": lon, "lat": lat, "radius_km": z["km"], "label": z["label"], "colour": reg["regions"]["styles"][z["at"]]["colour"], "start": p["route_span"][0]}]
    out.update({"land_dataset": p["land_dataset"], "border_dataset": p["border_dataset"], "region_datasets": reg["regions"]["datasets"], "region_styles": reg["regions"]["styles"]})
    return out

def framing(pic, pack, reg):
    """The camera of a named move: `push` from/to a multiple of the subject box width, centred on it; `pull` of the width that shows the whole picture (16:9 frame)."""
    meta, move = reg["pictures"][pic["id"]], pack["moves"][pic["move"]]
    pw, ph = meta["size"]
    if move["of"] == "subject":
        x0, y0, x1, y1 = meta["subjects"][pic["focus"]]
        cx, cy, base = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0
    else:
        cx, cy, base = pw / 2, ph / 2, max(pw, ph * 16 / 9)
    return round(cx, 1), round(cy, 1), round(base * move["from"], 1), round(base * move["to"], 1)

def expand(intent, pack, reg):
    layers, cameras, start = [], {}, 0.0
    for n, shot in enumerate(intent["shots"], 1):
        span = [start, say(shot["until"])]
        if "map" in shot:
            layers.append(map_layer(shot["map"], pack, reg, span))
        if "clip" in shot:
            c = shot["clip"]; layers.append({"fx": "footage-clip", "clip": c["id"], "from": c["from"], "speed": pack["clip"]["speed"], "fit": pack["clip"]["fit"], "push": pack["clip"]["push"], "span": span})
        if "picture" in shot:
            pic = shot["picture"]; cam = f"{intent['name']}_s{n}"
            x, y, w0, w1 = pic["frame"] if "frame" in pic else framing(pic, pack, reg)
            cameras[cam] = {"picture": pic["id"], "keys": [{"t": 0.0, "x": float(x), "y": float(y), "w": float(w0)}, {"t": "end", "x": float(x), "y": float(y), "w": float(w1)}]}
            layer = {"fx": "pan-and-tilt-reveal", "camera": cam, "picture": pic["id"], "span": span}
            if "over" not in shot and n == len(intent["shots"]):
                layer = {"fx": "pan-and-tilt-reveal", "camera": cam, "picture": pic["id"], "backdrop": pack["picture"]["backdrop"], "span": span}
            layers.append(layer)
        if "over" in shot:
            cam = f"{intent['name']}_s{n}_over"
            cameras[cam] = {"picture": shot["over"], "keys": [{"t": 0.0, "x": 960.0, "y": 540.0, "w": 1920.0}, {"t": "end", "x": 960.0, "y": 540.0, "w": 1920.0}]}
            layers.append({"fx": "pan-and-tilt-reveal", "camera": cam, "picture": shot["over"], "span": span, "transparent": pack["over"]["transparent"]})
        if "mood" in shot:
            layers.append({"fx": "night-grade", "span": span, **pack["moods"][shot["mood"]]})
        if "card" in shot:
            layers.append(card(shot["card"], pack, span))
        if "credit" in shot:
            layers.append(credit(shot["credit"], pack, reg, span))
        start = say(shot["until"])
    return {"name": intent["name"], "cameras": cameras, "layers": layers}

if __name__ == "__main__":
    intent, pack, reg, original, out = sys.argv[1:6]
    scene = expand(*(json.load(open(f, encoding="utf-8")) for f in (intent, pack, reg)))
    data = json.load(open(original, encoding="utf-8"))
    idx = next(i for i, s in enumerate(data["scenes"]) if s["name"] == scene["name"])
    scene.update({k: v for k, v in data["scenes"][idx].items() if k in ("sfx", "music")})
    data["scenes"][idx] = scene
    json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

```
