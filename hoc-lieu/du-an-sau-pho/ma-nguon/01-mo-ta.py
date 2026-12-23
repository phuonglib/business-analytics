#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""01-mo-ta.py — Chặng 1: Phân tích mô tả (tài liệu Dự án vận dụng Sáu Phố, mục "Chặng 1 – Mô tả").

    python 01-mo-ta.py

Câu hỏi của chặng: năm 2025 sáu cửa hàng vận hành ra sao, và có cửa hàng nào
đi lệch khỏi phần còn lại của chuỗi không? Chặng này chỉ trả lời CÁI GÌ, Ở ĐÂU,
KHI NÀO — chưa trả lời VÌ SAO.

Đơn vị quan sát trong tệp là một ca của một cửa hàng trong một ngày. Các bảng
dưới đây tổng hợp lên cấp cửa hàng × kỳ và cửa hàng × tháng.
"""
import pandas as pd

from chung import doc_ca, pt, so

KY = [("Nửa đầu năm", "2025-01-01", "2025-06-30"),
      ("Quý III", "2025-07-01", "2025-09-30"),
      ("Quý IV", "2025-10-01", "2025-12-31")]


def gan_ky(d):
    d = d.copy()
    d["ky"] = None
    for ten, tu, den in KY:
        d.loc[d["ngay"].between(tu, den), "ky"] = ten
    return d


def tinh():
    d = gan_ky(doc_ca())

    # ── Bảng chỉ số cả năm theo cửa hàng ─────────────────────────────────
    nam = d.groupby("ma_cua_hang").agg(
        doanh_thu=("doanh_thu_vnd", "sum"), so_ngay=("ngay", "nunique"),
        ly_ban=("ly_ban", "sum"), ly_ud_giao=("ly_ud_giao", "sum"),
        don_dat=("don_ud_dat", "sum"), don_huy=("don_ud_huy", "sum"),
        tg=("tg_chuan_bi_tb_phut", "mean"))
    nam["ty_le_ud"] = 100 * nam["ly_ud_giao"] / nam["ly_ban"]
    nam["ty_le_huy"] = 100 * nam["don_huy"] / nam["don_dat"]

    # ── Doanh thu bình quân mỗi ngày mở cửa, theo kỳ ─────────────────────
    # Chia cho số ngày mở cửa chứ không cộng thẳng, vì các kỳ dài ngắn khác nhau
    # và nửa đầu năm có ba ngày đóng cửa dịp Tết.
    k = d.groupby(["ma_cua_hang", "ky"]).agg(dt=("doanh_thu_vnd", "sum"), n=("ngay", "nunique"),
                                             huy=("don_ud_huy", "sum"), dat=("don_ud_dat", "sum"))
    dt_ngay = (k["dt"] / k["n"]).unstack()[[t for t, *_ in KY]]
    huy_ky = (100 * k["huy"] / k["dat"]).unstack()[[t for t, *_ in KY]]
    tang_q3 = 100 * (dt_ngay["Quý III"] / dt_ngay["Nửa đầu năm"] - 1)
    tang_q4 = 100 * (dt_ngay["Quý IV"] / dt_ngay["Nửa đầu năm"] - 1)

    # ── Chuỗi tháng: doanh thu/ngày và tỷ lệ hủy đơn ứng dụng ────────────
    t = d.groupby(["ma_cua_hang", "thang"]).agg(dt=("doanh_thu_vnd", "sum"), n=("ngay", "nunique"),
                                                huy=("don_ud_huy", "sum"), dat=("don_ud_dat", "sum"))
    dt_thang = (t["dt"] / t["n"]).unstack()
    huy_thang = (100 * t["huy"] / t["dat"]).unstack()

    return {"nam": nam, "dt_ngay": dt_ngay, "huy_ky": huy_ky, "tang_q3": tang_q3,
            "tang_q4": tang_q4, "dt_thang": dt_thang, "huy_thang": huy_thang,
            "tong_dt": d["doanh_thu_vnd"].sum(), "so_dong": len(d)}


if __name__ == "__main__":
    k = tinh()
    print(f"Toàn chuỗi 2025: doanh thu {so(k['tong_dt'] / 1e9, 2)} tỷ đồng, {so(k['so_dong'])} dòng ca")
    print("\nBảng chỉ số cả năm theo cửa hàng")
    print(f"{'Cửa hàng':<9}{'DT (tỷ)':>9}{'DT/ngày (tr)':>14}{'% ly qua UD':>13}{'% đơn hủy':>11}{'TG pha (ph)':>13}")
    for ma, r in k["nam"].iterrows():
        print(f"{ma:<9}{so(r.doanh_thu / 1e9, 2):>9}{so(r.doanh_thu / r.so_ngay / 1e6, 1):>14}"
              f"{pt(r.ty_le_ud):>13}{pt(r.ty_le_huy):>11}{so(r.tg, 1):>13}")

    print("\nDoanh thu bình quân/ngày (triệu đồng) và thay đổi so với nửa đầu năm")
    for ma in k["dt_ngay"].index:
        v = k["dt_ngay"].loc[ma] / 1e6
        print(f"{ma:<6} H1 {so(v.iloc[0], 2):>6}  Q3 {so(v.iloc[1], 2):>6} ({pt(k['tang_q3'][ma]):>6})"
              f"  Q4 {so(v.iloc[2], 2):>6} ({pt(k['tang_q4'][ma]):>6})")

    print("\nTỷ lệ hủy đơn ứng dụng theo kỳ")
    print(k["huy_ky"].round(1).to_string())
    print("\nTỷ lệ hủy theo tháng — nhìn xem tháng nào, cửa hàng nào đổi nhịp")
    print(k["huy_thang"].round(1).to_string())
