#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tao-dashboard.py — Demo skill business-analytics trên dữ liệu MÔ PHỎNG Sáu Phố.

    python tao-dashboard.py [đường-dẫn-thư-mục-du-lieu]

Mặc định đọc ../../../hoc-lieu/du-an-sau-pho/du-lieu. Script tự tính mọi con số từ
CSV (không chép số), in bảng đối chiếu với các con số kiểm soát của học liệu,
rồi ghi dashboard-ch03.html (tự chứa, không cần mạng).

Theo skill: Bước 3 (mô tả + chẩn đoán) → Bước 4 (dashboard cấp phân tích cho
giám đốc vận hành) → Bước 5 (con số kiểm soát, khối giới hạn).
"""
import json
import os
import sys

import numpy as np
import pandas as pd

GOC = os.path.dirname(os.path.abspath(__file__))
DL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(GOC, "..", "..", "..", "hoc-lieu", "du-an-sau-pho", "du-lieu")
RA = os.path.join(GOC, "dashboard-ch03.html")

# Giả định của dự án Sáu Phố (sổ giả định) — giữ đúng như học liệu.
GIA_VON_LY = 13_500
HOA_HONG_UD = 0.25          # A2: chưa kiểm độ nhạy → đưa thành thanh trượt trên dashboard
PHU_THU_UD = 1.15
LUONG_CA = 140_000
CA = ["Sáng", "Trưa", "Chiều", "Tối"]
DOI_CHUNG = ["CH01", "CH02", "CH06"]
TRUOC = ("2025-01-01", "2025-06-30")
SAU = ("2025-07-01", "2025-09-30")


def so(x, le=0):
    return f"{x:,.{le}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def pt(x, le=1):
    x = round(x, le) + 0.0          # tránh "-0,0%"
    return so(x, le) + "%"


# ── Bước 2 (O): đọc, gộp, con số kiểm soát ─────────────────────────────
d = pd.read_csv(os.path.join(DL, "ca-lam-viec.csv"), parse_dates=["ngay"])
ch = pd.read_csv(os.path.join(DL, "cua-hang.csv"))
don = pd.read_csv(os.path.join(DL, "don-ung-dung-ch03.csv"), parse_dates=["ngay"])
d = d.merge(ch[["ma_cua_hang", "ten_cua_hang", "loai_khu_vuc", "gia_tb_tai_quay_vnd"]], on="ma_cua_hang")
d["thang"] = d["ngay"].dt.month
d["ly_nhu_cau"] = d["ly_tai_quay"] + d["ly_ud_dat"]
d["tai"] = d["ly_nhu_cau"] / (d["so_nhan_vien"] * 4)
so_dong, tong_dt = len(d), d["doanh_thu_vnd"].sum()
thieu = int(d.isna().sum().sum())

# ── Chặng 1 (mô tả): DT bình quân/ngày mở cửa theo kỳ, hủy theo tháng ──
def ky(x):
    return "H1" if x <= pd.Timestamp("2025-06-30") else ("Q3" if x <= pd.Timestamp("2025-09-30") else "Q4")

d["ky"] = d["ngay"].map(ky)
k = d.groupby(["ma_cua_hang", "ky"]).agg(dt=("doanh_thu_vnd", "sum"), n=("ngay", "nunique"))
dtn = (k["dt"] / k["n"]).unstack()
doi_q3 = (100 * (dtn["Q3"] / dtn["H1"] - 1)).sort_values()
doi_q4 = 100 * (dtn["Q4"] / dtn["H1"] - 1)
t = d.groupby(["ma_cua_hang", "thang"]).agg(h=("don_ud_huy", "sum"), dat=("don_ud_dat", "sum"))
huy_thang = (100 * t["h"] / t["dat"]).unstack()

# ── Chặng 2 (chẩn đoán): phân rã theo ca, sai biệt-trong-sai biệt, cơ chế ─
w = d[d["ngay"].between(*TRUOC) | d["ngay"].between(*SAU)].copy()
w["gd"] = np.where(w["ngay"] <= pd.Timestamp(TRUOC[1]), "truoc", "sau")
c3, dc = w[w["ma_cua_hang"] == "CH03"], w[w["ma_cua_hang"].isin(DOI_CHUNG)]


def huy(g):
    return 100 * g["don_ud_huy"].sum() / g["don_ud_dat"].sum()


theo_ca = []
for c in CA:
    r = {"ca": c}
    for gd in ("truoc", "sau"):
        g = c3[(c3["ca"] == c) & (c3["gd"] == gd)]
        r[f"huy_{gd}"] = huy(g)
        r[f"nv_{gd}"] = g["so_nhan_vien"].mean()
        r[f"tg_{gd}"] = g["tg_chuan_bi_tb_phut"].mean()
        r[f"dat_{gd}"] = g["don_ud_dat"].sum() / g["ngay"].nunique()
    theo_ca.append(r)

tr = lambda g, gd: g[(g["ca"] == "Trưa") & (g["gd"] == gd)]
kep_huy = (huy(tr(c3, "sau")) - huy(tr(c3, "truoc"))) - (huy(tr(dc, "sau")) - huy(tr(dc, "truoc")))
# Xu hướng song song: khoảng cách CH03 − đối chứng theo TỪNG tháng, không chỉ mức trung bình
cach = {}
for th in range(1, 10):
    a, b = (g[(g["ca"] == "Trưa") & (g["thang"] == th)] for g in (c3, dc))
    cach[th] = huy(a) - huy(b)
cach_truoc = [cach[m] for m in range(1, 7)]
cach_sau = [cach[m] for m in range(7, 10)]
q = {f"{a}_{gd}": tr(g, gd)["ly_tai_quay"].mean() for a, g in (("c3", c3), ("dc", dc)) for gd in ("truoc", "sau")}
kep_quay = 100 * (q["c3_sau"] / q["c3_truoc"] - q["dc_sau"] / q["dc_truoc"])
o = {f"{a}_{gd}": tr(g, gd)["don_ud_dat"].mean() for a, g in (("c3", c3), ("dc", dc)) for gd in ("truoc", "sau")}
kep_dat = 100 * (o["c3_sau"] / o["c3_truoc"] - o["dc_sau"] / o["dc_truoc"])

don["nhom"] = pd.cut(don["tg_cho_phut"], [0, 5, 8, 11, 14, 1e9], labels=["< 5", "5–8", "8–11", "11–14", "> 14"])
cho = don.groupby("nhom", observed=True).agg(n=("ma_don", "size"), h=("trang_thai", lambda s: 100 * (s == "Hủy").mean()))

# Thiệt hại CH03 ca Trưa 01/7–31/12 (cùng công thức với học liệu)
full_tr = d[(d["ma_cua_hang"] == "CH03") & (d["ca"] == "Trưa") & (d["ngay"] >= "2025-07-01")]
so_ngay = full_tr["ngay"].nunique()
gia = float(full_tr["gia_tb_tai_quay_vnd"].iloc[0])
ly_ud_them = kep_huy / 100 * full_tr["ly_ud_dat"].sum()
ly_quay_mat = -kep_quay / 100 * q["c3_truoc"] * so_ngay
bp_quay = gia - GIA_VON_LY
bp_ud = gia * PHU_THU_UD * (1 - HOA_HONG_UD) - GIA_VON_LY
mat_tuan = (ly_ud_them * bp_ud + ly_quay_mat * bp_quay) / (so_ngay / 7)
luong_tuan = LUONG_CA * 7

# ── Bước 5: đối chiếu với con số kiểm soát của học liệu ────────────────
kiem = [
    ("Số dòng ca làm việc", so(so_dong), "8.688"),
    ("Doanh thu toàn chuỗi 2025 (tỷ đồng)", so(tong_dt / 1e9, 2), "50,13"),
    ("CH03: DT/ngày Q3 so với H1", pt(doi_q3["CH03"]), "-3,9%"),
    ("DiD tỷ lệ hủy ca Trưa (điểm %)", so(kep_huy, 1), "18,9"),
    ("Khoảng cách từng tháng T1–T6 (điểm %)", f"{so(min(cach_truoc), 1)}..{so(max(cach_truoc), 1)}", "-0,9..1,8"),
    ("Khoảng cách từng tháng T7–T9 (điểm %)", f"{so(min(cach_sau), 1)}..{so(max(cach_sau), 1)}", "17,2..22,5"),
    ("Thiệt hại CH03 ca Trưa (triệu đồng/tuần)", so(mat_tuan / 1e6, 2), "5,03"),
]
print("Đối chiếu với con số kiểm soát (học liệu Sáu Phố, 01-mo-ta.py / 02-chan-doan.py):")
lech = 0
for ten, tinh, chuan in kiem:
    ok = tinh == chuan
    lech += not ok
    print(f"  {'OK ' if ok else 'LỆCH'}  {ten:<45} tính được {tinh:>8}   kiểm soát {chuan:>8}")
if lech:
    sys.exit(f"Có {lech} con số lệch — dừng lại, không dựng dashboard (Bước 5 của skill).")

# ── Bước 4 (R): dựng dashboard ─────────────────────────────────────────
# Màu theo skill: một màu trung tính + một màu nhấn (cam), thang tuần tự một sắc độ.
def thang_mau(v, lo=3.0, hi=17.0):
    a = max(0.0, min(1.0, (v - lo) / (hi - lo)))
    return f"color-mix(in srgb, var(--accent) {round(a * 100)}%, var(--cell))"


# 1) Bản đồ nhiệt tỷ lệ hủy cửa hàng × tháng
hm = ['<table class="hm"><thead><tr><th></th>' + "".join(f"<th>T{m}</th>" for m in range(1, 13)) + "</tr></thead><tbody>"]
for ma in huy_thang.index:
    ten = ch.set_index("ma_cua_hang").loc[ma, "loai_khu_vuc"]
    o_ = "".join(
        f'<td style="background:{thang_mau(v)}" class="{"hot" if v >= 10 else ""}" title="{ma} tháng {m}: {pt(v)}">{so(v, 1)}</td>'
        for m, v in huy_thang.loc[ma].items())
    hm.append(f'<tr class="{"focus" if ma == "CH03" else ""}"><th>{ma}<small>{ten}</small></th>{o_}</tr>')
hm.append("</tbody></table>")
heatmap = "".join(hm)

# 2) Thanh: thay đổi DT/ngày Q3 so với H1, xếp theo giá trị
W, H, L, Rr = 360, 190, 44, 20
lo_, hi_ = -26, 6
x0 = L + (0 - lo_) / (hi_ - lo_) * (W - L - Rr)
bars = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Thay đổi doanh thu bình quân mỗi ngày quý III so với nửa đầu năm theo cửa hàng">']
for i, (ma, v) in enumerate(doi_q3.items()):
    y = 12 + i * 28
    x = L + (min(v, 0) - lo_) / (hi_ - lo_) * (W - L - Rr)
    wv = abs(v) / (hi_ - lo_) * (W - L - Rr)
    cls = "bar accent" if ma == "CH03" else "bar"
    bars.append(f'<text x="{L - 8}" y="{y + 14}" class="lbl" text-anchor="end">{ma}</text>')
    bars.append(f'<rect x="{x:.1f}" y="{y}" width="{wv:.1f}" height="18" class="{cls}"/>')
    tx = x - 4 if v < 0 else x + wv + 4
    bars.append(f'<text x="{tx:.1f}" y="{y + 14}" class="val" text-anchor="{"end" if v < 0 else "start"}">{pt(v)}</text>')
bars.append(f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="6" y2="{H - 6}" class="axis"/></svg>')
bar_svg = "".join(bars)

# 3) Phân rã theo ca: tỷ lệ hủy trước → sau (biểu đồ dốc)
W2, H2 = 400, 210
mx = 30
sl = [f'<svg viewBox="0 0 {W2} {H2}" role="img" aria-label="Tỷ lệ hủy đơn ứng dụng của CH03 theo ca, trước và sau 1/7">']
yy = lambda v: H2 - 28 - v / mx * (H2 - 50)
xa, xb = 90, 270
sl.append(f'<text x="{xa}" y="{H2 - 8}" class="lbl" text-anchor="middle">T1–T6</text><text x="{xb}" y="{H2 - 8}" class="lbl" text-anchor="middle">T7–T9</text>')
for r in theo_ca:
    cls = "slope accent" if r["ca"] == "Trưa" else "slope"
    sl.append(f'<line x1="{xa}" y1="{yy(r["huy_truoc"]):.1f}" x2="{xb}" y2="{yy(r["huy_sau"]):.1f}" class="{cls}"/>')
    sl.append(f'<circle cx="{xa}" cy="{yy(r["huy_truoc"]):.1f}" r="4" class="{cls}"/><circle cx="{xb}" cy="{yy(r["huy_sau"]):.1f}" r="4" class="{cls}"/>')
    if r["ca"] == "Trưa":
        sl.append(f'<text x="{xb + 8}" y="{yy(r["huy_sau"]) + 4:.1f}" class="val strong">Trưa {pt(r["huy_sau"])}</text>')
        sl.append(f'<text x="{xa - 8}" y="{yy(r["huy_truoc"]) - 6:.1f}" class="val" text-anchor="end">{pt(r["huy_truoc"])}</text>')
others = [r for r in theo_ca if r["ca"] != "Trưa"]
sl.append(f'<text x="{xb + 8}" y="{yy(max(r["huy_sau"] for r in others)) + 4:.1f}" class="val">3 ca khác: 4–5%</text></svg>')
slope_svg = "".join(sl)

# 4) Cơ chế: hủy theo thời gian chờ
W3, H3 = 360, 190
c_ = [f'<svg viewBox="0 0 {W3} {H3}" role="img" aria-label="Tỷ lệ hủy theo thời gian chờ, 52 nghìn đơn ứng dụng của CH03">']
bw = (W3 - 40) / len(cho) - 10
for i, (nh, r) in enumerate(cho.iterrows()):
    x = 30 + i * (bw + 10)
    h = r.h / 70 * (H3 - 50)
    cls = "bar accent" if r.h > 15 else "bar"
    c_.append(f'<rect x="{x:.1f}" y="{H3 - 25 - h:.1f}" width="{bw:.1f}" height="{h:.1f}" class="{cls}"/>')
    c_.append(f'<text x="{x + bw / 2:.1f}" y="{H3 - 30 - h:.1f}" class="val" text-anchor="middle">{pt(r.h)}</text>')
    c_.append(f'<text x="{x + bw / 2:.1f}" y="{H3 - 8}" class="lbl" text-anchor="middle">{nh}</text>')
c_.append(f'<line x1="24" x2="{W3 - 6}" y1="{H3 - 25}" y2="{H3 - 25}" class="axis"/></svg>')
cho_svg = "".join(c_)

tr_ca = next(r for r in theo_ca if r["ca"] == "Trưa")
dl = {"ly_ud_them": ly_ud_them, "ly_quay_mat": ly_quay_mat, "gia": gia, "so_tuan": so_ngay / 7,
      "gia_von": GIA_VON_LY, "phu_thu": PHU_THU_UD, "luong_tuan": luong_tuan}

html = f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sáu Phố CH03</title>
<style>
:root{{--bg:#f7f7f5;--card:#fff;--ink:#1d1d1b;--muted:#6b6b66;--line:#dcdcd6;--cell:#f1f1ec;--bar:#b9bfc7;--accent:#d9661f;--good:#2f6db5}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#161614;--card:#1f1f1c;--ink:#ecece6;--muted:#a4a49c;--line:#3a3a35;--cell:#2a2a26;--bar:#5b616a;--accent:#f08a45;--good:#78a6e0}}}}
:root[data-theme="dark"]{{--bg:#161614;--card:#1f1f1c;--ink:#ecece6;--muted:#a4a49c;--line:#3a3a35;--cell:#2a2a26;--bar:#5b616a;--accent:#f08a45;--good:#78a6e0}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,"Segoe UI",Roboto,sans-serif}}
.wrap{{max-width:1240px;margin:0 auto;padding:16px}}
header h1{{font-size:21px;margin:0 0 4px}}header p{{margin:0;color:var(--muted);font-size:12.5px}}
.tag{{display:inline-block;border:1px solid var(--accent);color:var(--accent);border-radius:4px;padding:0 6px;font-size:11.5px;margin-right:6px}}
.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0}}
.kpi,.card{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 14px}}
.kpi .k{{font-size:12px;color:var(--muted)}}.kpi .v{{font-size:26px;font-weight:650;margin:2px 0}}.kpi .c{{font-size:12px;color:var(--muted)}}
.kpi.alert .v{{color:var(--accent)}}
.grid{{display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:10px}}
.card h2{{font-size:14px;margin:0 0 2px}}.card .sub{{font-size:12px;color:var(--muted);margin:0 0 8px}}
svg{{width:100%;height:auto}}.lbl{{font-size:11px;fill:var(--muted)}}.val{{font-size:11px;fill:var(--ink)}}.strong{{font-weight:650;fill:var(--accent)}}
.bar{{fill:var(--bar)}}.bar.accent{{fill:var(--accent)}}.axis{{stroke:var(--line)}}
.slope{{stroke:var(--bar);stroke-width:2;fill:var(--bar)}}.slope.accent{{stroke:var(--accent);fill:var(--accent);stroke-width:3}}
.hm{{border-collapse:collapse;width:100%;font-size:11px;font-variant-numeric:tabular-nums}}.hm th,.hm td{{padding:3px 2px;text-align:center}}
.hm tbody th{{text-align:left;white-space:nowrap;font-weight:600}}.hm small{{display:block;font-weight:400;color:var(--muted);font-size:10px}}
.hm td{{border:1px solid var(--card)}}.hm td.hot{{color:#fff;font-weight:600}}.hm tr.focus th{{color:var(--accent)}}
.span2{{grid-column:span 2}}
.what label{{display:block;font-size:12px;color:var(--muted);margin-top:6px}}input[type=range]{{width:100%;accent-color:var(--accent)}}
.what .out{{font-size:22px;font-weight:650;color:var(--accent)}}.what .out small{{font-size:12px;color:var(--muted);font-weight:400}}
footer{{margin-top:10px;font-size:12px;color:var(--muted);display:grid;grid-template-columns:1fr 1fr;gap:10px}}
footer ul{{margin:4px 0 0;padding-left:18px}}
@media (max-width:900px){{.kpis{{grid-template-columns:1fr 1fr}}.grid{{grid-template-columns:1fr}}.span2{{grid-column:auto}}footer{{grid-template-columns:1fr}}.hm{{font-size:10px}}}}
</style></head><body><div class="wrap">
<header>
<h1>CH03 Phú Nhuận mất ước tính {so(mat_tuan / 1e6, 2)} triệu đồng/tuần từ khi ca Trưa thiếu một người</h1>
<p><span class="tag">Dữ liệu mô phỏng</span>Chuỗi cà phê giả định Sáu Phố · năm 2025 · {so(so_dong)} ca làm việc, {so(len(don))} đơn ứng dụng CH03 · ô thiếu: {thieu} · dựng bằng <code>demo/tao-dashboard.py</code> · cấp: phân tích (giám đốc vận hành)</p>
</header>

<section class="kpis">
<div class="kpi"><div class="k">DT bình quân/ngày CH03, quý III</div><div class="v">{so(dtn.loc["CH03", "Q3"] / 1e6, 2)} tr</div><div class="c">{pt(doi_q3["CH03"])} so với nửa đầu năm · ba cửa hàng tăng, CH04 đi ngang, CH05 nghỉ hè</div></div>
<div class="kpi alert"><div class="k">Tỷ lệ hủy đơn UD, ca Trưa CH03 (T7–T9)</div><div class="v">{pt(tr_ca["huy_sau"])}</div><div class="c">trước: {pt(tr_ca["huy_truoc"])} · đối chứng CH01/02/06: {pt(huy(tr(dc, "sau")))} · riêng CH03 +{so(kep_huy, 1)} điểm %</div></div>
<div class="kpi"><div class="k">Đơn UD khách đặt/ngày, ca Trưa CH03</div><div class="v">{so(tr_ca["dat_sau"], 1)}</div><div class="c">trước: {so(tr_ca["dat_truoc"], 1)} · nhu cầu không giảm (so với đối chứng {pt(kep_dat)})</div></div>
<div class="kpi alert"><div class="k">Thiệt hại ước tính, ca Trưa CH03</div><div class="v">{so(mat_tuan / 1e6, 2)} tr/tuần</div><div class="c">lương thêm 1 người ca Trưa: {so(luong_tuan / 1e6, 2)} tr/tuần</div></div>
</section>

<section class="grid">
<div class="card span2"><h2>Tỷ lệ hủy đơn ứng dụng tăng vọt ở CH03 từ tháng 7 và ở CH04 từ tháng 10</h2>
<p class="sub">Tỷ lệ hủy đơn ứng dụng (%) theo cửa hàng × tháng. Ô đậm ≥ 10%. CH04 là một tín hiệu riêng, để mở cho bước thích ứng.</p>{heatmap}</div>
<div class="card"><h2>CH03 là cửa hàng duy nhất đi lùi không có lời giải thích mùa vụ</h2>
<p class="sub">Thay đổi DT bình quân/ngày mở cửa, quý III so với nửa đầu năm. CH05 (khu đại học) giảm vì nghỉ hè và hồi lại ở quý IV ({pt(doi_q4["CH05"])}).</p>{bar_svg}</div>
<div class="card"><h2>Chỉ ca Trưa đổi, đúng ca mất người từ 1/7</h2>
<p class="sub">Tỷ lệ hủy đơn UD của CH03 theo ca. Nhân viên ca Trưa {so(tr_ca["nv_truoc"], 1)} → {so(tr_ca["nv_sau"], 1)}; thời gian pha {so(tr_ca["tg_truoc"], 1)} → {so(tr_ca["tg_sau"], 1)} phút.</p>{slope_svg}</div>
<div class="card"><h2>Chờ trên 8 phút thì khách bắt đầu hủy nhiều</h2>
<p class="sub">Tỷ lệ hủy theo thời gian chờ (phút), {so(len(don))} đơn UD của CH03 cả năm. Đây là cơ chế, không phải phép đo tác động.</p>{cho_svg}</div>
<div class="card what"><h2>Thử giả định: kết luận có còn đứng không?</h2>
<p class="sub">Hoa hồng ứng dụng (giả định A2, chưa kiểm độ nhạy trong sổ giả định) và giá vốn mỗi ly.</p>
<label>Hoa hồng ứng dụng: <b id="hhv">25%</b></label><input id="hh" type="range" min="15" max="35" step="1" value="25">
<label>Giá vốn mỗi ly: <b id="gvv">13.500 đ</b></label><input id="gv" type="range" min="10000" max="18000" step="500" value="13500">
<label>Thiệt hại ước tính</label><div class="out" id="out"></div><div class="sub" id="cmp"></div></div>
</section>

<footer>
<div><b>Giới hạn của dashboard này</b><ul>
<li>Dữ liệu mô phỏng của doanh nghiệp giả định; dùng để minh họa phương pháp, không rút kết luận cho doanh nghiệp thật.</li>
<li>Mức kết luận: chẩn đoán có nhóm đối chứng và trình tự thời gian, chưa phải thử nghiệm ngẫu nhiên. Trước 1/7, khoảng cách từng tháng giữa CH03 và đối chứng chỉ từ {so(min(cach_truoc), 1)} đến {so(max(cach_truoc), 1)} điểm; sau đó từ {so(min(cach_sau), 1)} đến {so(max(cach_sau), 1)} điểm.</li>
<li>Khách tại quầy bỏ về không để lại dữ liệu: phần mất tại quầy ({so(ly_quay_mat)} ly) là ước lượng, nhiều khả năng còn thiếu.</li>
<li>Mưa đã được kiểm và loại: nó đổi kênh mua ở ca chiều tối của mọi cửa hàng, không giải thích riêng ca Trưa CH03.</li></ul></div>
<div><b>Định nghĩa &amp; nguồn</b><ul>
<li>Tỷ lệ hủy = đơn UD bị hủy ÷ đơn UD đã đặt (gồm cả đơn hủy). DT/ngày = doanh thu gộp ÷ số ngày mở cửa.</li>
<li>Sai biệt-trong-sai biệt (DiD) = (CH03 sau − trước) − (đối chứng sau − trước); trước 1/1–30/6, sau 1/7–30/9; đối chứng CH01, CH02, CH06.</li>
<li>Thiệt hại = ly UD hủy thêm × SDĐP ly UD + ly tại quầy mất thêm × SDĐP ly tại quầy, 1/7–31/12, chia số tuần.</li>
<li>Con số kiểm soát đã đối chiếu với học liệu: {", ".join(f"{t_} {v_}" for t_, v_, _ in kiem[1:3])}.</li></ul></div>
</footer>
</div>
<script>
const D={json.dumps(dl)};
const f=(x,l=2)=>x.toLocaleString('vi-VN',{{minimumFractionDigits:l,maximumFractionDigits:l}});
function tinh(){{const hh=+document.getElementById('hh').value/100, gv=+document.getElementById('gv').value;
document.getElementById('hhv').textContent=Math.round(hh*100)+'%';document.getElementById('gvv').textContent=gv.toLocaleString('vi-VN')+' đ';
const bpu=D.gia*D.phu_thu*(1-hh)-gv, bpq=D.gia-gv, m=(D.ly_ud_them*bpu+D.ly_quay_mat*bpq)/D.so_tuan;
document.getElementById('out').innerHTML=f(m/1e6)+' triệu đồng/tuần <small>(gấp '+f(m/D.luong_tuan,1)+' lần lương thêm 1 người)</small>';
document.getElementById('cmp').textContent=m>D.luong_tuan?'Khuyến nghị tuyển bù ca Trưa vẫn đứng vững ở giả định này.':'Ở giả định này thiệt hại thấp hơn lương thêm một người: cần xem lại khuyến nghị.';}}
['hh','gv'].forEach(i=>document.getElementById(i).addEventListener('input',tinh));tinh();
</script></body></html>"""
with open(RA, "w", encoding="utf-8") as fh:
    fh.write(html)
print(f"\nĐã ghi {RA}")
