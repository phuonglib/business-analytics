#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""02-chan-doan.py — Chặng 2: Phân tích chẩn đoán (tài liệu Dự án vận dụng Sáu Phố, mục "Chặng 2 – Chẩn đoán").

    python 02-chan-doan.py

Câu hỏi của chặng: vì sao CH03 (Phú Nhuận) đi lùi từ tháng 7/2025, trong khi
cả chuỗi đi lên? Ba giả thuyết được đặt ra TRƯỚC khi nhìn số:

  H1 – Mưa: mùa mưa bắt đầu tháng 5–6, khách ngại ra đường.
  H2 – Nhu cầu giảm: có quán mới cạnh tranh, khách bỏ sang chỗ khác.
  H3 – Năng lực phục vụ: CH03 mất một nhân viên ca Trưa từ 01/7 và không tuyển bù.

Mỗi giả thuyết dự báo một "dấu vân tay" khác nhau trên dữ liệu. Chặng này đi
tìm dấu vân tay nào khớp.

Cửa sổ so sánh: TRƯỚC = 01/01–30/6, SAU = 01/7–30/9. Dừng ở 30/9 để tránh lẫn
với cú sốc ở CH04 từ 01/10. Nhóm đối chứng gồm CH01, CH02, CH06 — bỏ CH05 vì
tháng 7–8 là kỳ nghỉ hè của sinh viên, bỏ CH04 cho thận trọng.
"""
import numpy as np
import pandas as pd

from chung import CA, NGAY_MAT_NV_CH03, bien_phi, doc_ca, doc_don_ch03, pt, so

TRUOC = ("2025-01-01", "2025-06-30")
SAU = ("2025-07-01", "2025-09-30")
DOI_CHUNG = ["CH01", "CH02", "CH06"]


def cua_so(d):
    d = d.copy()
    d["giai_doan"] = np.where(d["ngay"].between(*TRUOC), "Trước",
                              np.where(d["ngay"].between(*SAU), "Sau", None))
    return d[d["giai_doan"].notna()]


def ty_le_huy(g):
    return 100 * g["don_ud_huy"].sum() / g["don_ud_dat"].sum()


def tinh():
    d = cua_so(doc_ca())
    c3 = d[d["ma_cua_hang"] == "CH03"]
    dc = d[d["ma_cua_hang"].isin(DOI_CHUNG)]

    # ── Phép thử 1: phân rã CH03 theo ca — vấn đề nằm ở ca nào? ──────────
    # H1 (mưa) dự báo ca Chiều và Tối chịu trận, vì mưa ở TP.HCM rơi chủ yếu buổi chiều tối.
    # H3 (thiếu người ca Trưa) dự báo chỉ ca Trưa đổi.
    theo_ca = []
    for ca in CA:
        dong = {"ca": ca}
        for gd in ("Trước", "Sau"):
            g = c3[(c3["ca"] == ca) & (c3["giai_doan"] == gd)]
            n = g["ngay"].nunique()
            dong[f"huy_{gd}"] = ty_le_huy(g)
            dong[f"nv_{gd}"] = g["so_nhan_vien"].mean()
            dong[f"tg_{gd}"] = g["tg_chuan_bi_tb_phut"].mean()
            dong[f"tai_{gd}"] = g["tai_nv_gio"].mean()
            dong[f"don_dat_{gd}"] = g["don_ud_dat"].sum() / n          # đơn đặt mỗi ngày
            dong[f"ly_quay_{gd}"] = g["ly_tai_quay"].sum() / n         # ly bán tại quầy mỗi ngày
        theo_ca.append(dong)
    theo_ca = pd.DataFrame(theo_ca).set_index("ca")

    # ── Phép thử 2: so với nhóm đối chứng (sai biệt-trong-sai biệt, DiD) ──
    # Nếu tháng 7–9 có gì chung cho cả thị trường (mưa, mùa vụ, giá sữa…) thì
    # nhóm đối chứng cũng đổi. Phần CH03 đổi NHIỀU HƠN nhóm đối chứng mới là
    # phần riêng của CH03.
    def kep(cot_fn, ca="Trưa"):
        a = {gd: cot_fn(c3[(c3["ca"] == ca) & (c3["giai_doan"] == gd)]) for gd in ("Trước", "Sau")}
        b = {gd: cot_fn(dc[(dc["ca"] == ca) & (dc["giai_doan"] == gd)]) for gd in ("Trước", "Sau")}
        return {"ch03_truoc": a["Trước"], "ch03_sau": a["Sau"], "dc_truoc": b["Trước"], "dc_sau": b["Sau"],
                "kep": (a["Sau"] - a["Trước"]) - (b["Sau"] - b["Trước"])}

    kep_huy = kep(ty_le_huy)                                            # điểm phần trăm
    # Ly tại quầy mỗi ca, đổi ra % so với trước để so được cửa hàng lớn với cửa hàng nhỏ.
    ly_q = lambda g: g["ly_tai_quay"].mean()
    k_q = kep(ly_q)
    kep_quay_pct = 100 * (k_q["ch03_sau"] / k_q["ch03_truoc"] - k_q["dc_sau"] / k_q["dc_truoc"])
    don = lambda g: g["don_ud_dat"].mean()
    k_d = kep(don)
    kep_don_pct = 100 * (k_d["ch03_sau"] / k_d["ch03_truoc"] - k_d["dc_sau"] / k_d["dc_truoc"])

    # Kiểm giả định xu hướng song song: khoảng cách CH03 − đối chứng theo TỪNG THÁNG.
    ca_trua = doc_ca()
    ca_trua = ca_trua[ca_trua["ca"] == "Trưa"]
    thang = ca_trua["ngay"].dt.month
    song_song = {m: ty_le_huy(ca_trua[(thang == m) & (ca_trua["ma_cua_hang"] == "CH03")])
                    - ty_le_huy(ca_trua[(thang == m) & ca_trua["ma_cua_hang"].isin(DOI_CHUNG)])
                 for m in range(1, 10)}
    # Phép thử giả dược: coi từng cửa hàng đối chứng như thể chính nó mất người.
    def did(ma, nhom):
        g = d[d["ca"] == "Trưa"]
        x = {gd: ty_le_huy(g[(g["ma_cua_hang"] == ma) & (g["giai_doan"] == gd)]) for gd in ("Trước", "Sau")}
        y = {gd: ty_le_huy(g[g["ma_cua_hang"].isin(nhom) & (g["giai_doan"] == gd)]) for gd in ("Trước", "Sau")}
        return (x["Sau"] - x["Trước"]) - (y["Sau"] - y["Trước"])
    gia_duoc = {ma: did(ma, [k for k in DOI_CHUNG if k != ma]) for ma in DOI_CHUNG}

    # ── Phép thử 3: mưa làm gì với nhu cầu? (toàn chuỗi, ca Chiều và Tối) ─
    ct = doc_ca()
    ct = ct[ct["ca"].isin(["Chiều", "Tối"])].copy()
    ct["nhom_mua"] = pd.cut(ct["luong_mua_mm"], [-1, 0, 5, 15, 1e9],
                            labels=["Không mưa", "Dưới 5 mm", "5–15 mm", "Trên 15 mm"])
    mua = ct.groupby("nhom_mua", observed=True).agg(
        so_ca=("ngay", "size"), ly_quay=("ly_tai_quay", "mean"),
        ly_ud=("ly_ud_dat", "mean"), nhu_cau=("ly_nhu_cau", "mean"))
    mua["thay_doi_nc"] = 100 * (mua["nhu_cau"] / mua.loc["Không mưa", "nhu_cau"] - 1)

    # ── Phép thử 4: cơ chế — chờ lâu thì hủy (dữ liệu từng đơn của CH03) ──
    don_ct = doc_don_ch03()
    don_ct["nhom_cho"] = pd.cut(don_ct["tg_cho_phut"], [0, 5, 8, 11, 14, 1e9],
                                labels=["Dưới 5", "5–8", "8–11", "11–14", "Trên 14"])
    cho = don_ct.groupby("nhom_cho", observed=True).agg(
        so_don=("ma_don", "size"), huy=("trang_thai", lambda s: 100 * (s == "Hủy").mean()))

    # ── Lượng hóa thiệt hại của CH03 ca Trưa từ 01/7 đến 31/12 ──────────
    # Số dư đảm phí mất = ly ứng dụng bị hủy THÊM + ly tại quầy mất THÊM, so với
    # mức "đáng lẽ" suy từ nhóm đối chứng. Ly mất tại quầy là ước lượng: khách bỏ
    # về khi thấy hàng dài không để lại dòng nào trong dữ liệu.
    full = doc_ca()
    tr = full[(full["ma_cua_hang"] == "CH03") & (full["ca"] == "Trưa") & (full["ngay"] >= NGAY_MAT_NV_CH03)]
    so_ngay = tr["ngay"].nunique()
    gia = tr["gia_tb_tai_quay_vnd"].iloc[0]
    bp_quay, bp_ud = bien_phi(gia)
    ly_ud_huy_them = kep_huy["kep"] / 100 * tr["ly_ud_dat"].sum()
    ly_quay_mat = -kep_quay_pct / 100 * k_q["ch03_truoc"] * so_ngay
    mat_ud = ly_ud_huy_them * bp_ud
    mat_quay = ly_quay_mat * bp_quay
    so_tuan = so_ngay / 7
    mat_tuan = (mat_ud + mat_quay) / so_tuan

    return {"theo_ca": theo_ca, "kep_huy": kep_huy, "song_song": song_song, "gia_duoc": gia_duoc, "kep_quay_pct": kep_quay_pct,
            "kep_don_pct": kep_don_pct, "k_quay": k_q, "k_don": k_d, "mua": mua, "cho": cho,
            "so_don_ch03": len(don_ct), "so_ngay_sau": so_ngay, "bp_quay": bp_quay, "bp_ud": bp_ud,
            "ly_ud_huy_them": ly_ud_huy_them, "ly_quay_mat": ly_quay_mat,
            "mat_ud": mat_ud, "mat_quay": mat_quay, "mat_tuan": mat_tuan}


if __name__ == "__main__":
    k = tinh()
    t = k["theo_ca"]
    print("Phép thử 1 — CH03 theo ca, trước (T1–T6) và sau (T7–T9)")
    print(f"{'Ca':<7}{'NV':>9}{'Tải ly/NV/giờ':>16}{'TG pha (ph)':>15}{'% hủy':>16}{'Đơn đặt/ngày':>16}")
    for ca, r in t.iterrows():
        print(f"{ca:<7}{so(r.nv_Trước, 1):>4} → {so(r.nv_Sau, 1):<3}{so(r.tai_Trước, 1):>7} → {so(r.tai_Sau, 1):<5}"
              f"{so(r.tg_Trước, 1):>7} → {so(r.tg_Sau, 1):<5}{pt(r.huy_Trước):>7} → {pt(r.huy_Sau):<6}"
              f"{so(r.don_dat_Trước, 1):>7} → {so(r.don_dat_Sau, 1)}")

    h = k["kep_huy"]
    print("\nPhép thử 2 — sai biệt-trong-sai biệt, ca Trưa, CH03 so với nhóm đối chứng (CH01, CH02, CH06)")
    print(f"  Tỷ lệ hủy: CH03 {pt(h['ch03_truoc'])} → {pt(h['ch03_sau'])}; đối chứng {pt(h['dc_truoc'])} → {pt(h['dc_sau'])}")
    print(f"  => phần tăng riêng của CH03: {so(h['kep'], 1)} điểm phần trăm")
    print(f"  Đơn ứng dụng đặt mỗi ca: DiD {pt(k['kep_don_pct'])} (nhu cầu qua ứng dụng không giảm)")
    print(f"  Ly bán tại quầy mỗi ca: DiD {pt(k['kep_quay_pct'])}")

    ss = k["song_song"]
    print("  Khoảng cách CH03 − đối chứng theo tháng (điểm %): "
          + "; ".join(f"T{m} {so(v, 1)}" for m, v in ss.items()))
    print("  Giả dược (coi từng cửa hàng đối chứng như mất người): "
          + "; ".join(f"{m} {so(v, 1)}" for m, v in k["gia_duoc"].items()))

    print("\nPhép thử 3 — mưa và nhu cầu ca Chiều + Tối, toàn chuỗi (ly/ca)")
    for nhom, r in k["mua"].iterrows():
        print(f"  {nhom:<11} {so(r.so_ca):>5} ca  tại quầy {so(r.ly_quay, 1):>5}  ứng dụng {so(r.ly_ud, 1):>5}"
              f"  tổng {so(r.nhu_cau, 1):>6} ({pt(r.thay_doi_nc)})")

    print(f"\nPhép thử 4 — {so(k['so_don_ch03'])} đơn ứng dụng của CH03: tỷ lệ hủy theo thời gian chờ (phút)")
    for nhom, r in k["cho"].iterrows():
        print(f"  {nhom:<8} {so(r.so_don):>7} đơn   hủy {pt(r.huy)}")

    print("\nThiệt hại ước tính của CH03 ca Trưa, 01/7–31/12/2025")
    print(f"  Số dư đảm phí/ly: tại quầy {so(k['bp_quay'])} đ, ứng dụng {so(k['bp_ud'], 1)} đ")
    print(f"  Ly ứng dụng hủy thêm: {so(k['ly_ud_huy_them'])} ly  -> {so(k['mat_ud'] / 1e6, 1)} triệu đồng")
    print(f"  Ly tại quầy mất thêm: {so(k['ly_quay_mat'])} ly  -> {so(k['mat_quay'] / 1e6, 1)} triệu đồng")
    print(f"  Bình quân mỗi tuần: {so(k['mat_tuan'] / 1e6, 2)} triệu đồng"
          f"  (so với chi phí thêm 1 người ca Trưa cả tuần: 0,98 triệu đồng)")
