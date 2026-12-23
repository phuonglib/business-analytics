#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-thich-ung.py — Chặng 5: Phân tích thích ứng (tài liệu Dự án vận dụng Sáu Phố, mục "Chặng 5 – Thích ứng").

    python 05-thich-ung.py

Câu hỏi của chặng: khi môi trường đổi, hệ thống dự báo – xếp ca của Chặng 3 và
Chặng 4 có tự nhận ra và tự điều chỉnh được không?

Tình huống: từ 01/10/2025 một tòa văn phòng mới mở cạnh CH04 (Bình Thạnh). Dữ
liệu KHÔNG có cột nào báo điều này — hệ thống phải tự phát hiện qua sai số.

Ba chiến lược dự báo được so sánh trên 12 tuần từ 06/10 đến 28/12/2025:
  Tĩnh         – mô hình C ước lượng một lần vào 29/9 rồi dùng mãi.
  Cuộn         – mô hình C ước lượng lại mỗi Thứ Hai trên 8 tuần gần nhất.
  Cuộn + cảnh báo – như Cuộn, thêm quy tắc: nếu sai số tuần của một ca vượt
                 ±15% hai tuần liền thì coi là có điểm gãy, bỏ dữ liệu cũ của ca
                 đó và chỉ ước lượng lại từ tuần đầu tiên bị cảnh báo.
"""
import importlib.util
import os

import numpy as np
import pandas as pd

from chung import CA, LUONG_CA, NV_MAX, NV_MIN, bien_phi, doc_ca, pt, so

NGUONG = 0.15           # sai số tuần vượt ±15% ...
SO_TUAN_LIEN = 2        # ... hai tuần liền thì báo động
GOC_TINH = pd.Timestamp("2025-09-29")
TU, DEN = pd.Timestamp("2025-10-06"), pd.Timestamp("2025-12-22")   # gốc dự báo đầu và cuối


def nap(ten):
    duong = os.path.join(os.path.dirname(os.path.abspath(__file__)), ten)
    spec = importlib.util.spec_from_file_location(ten.replace("-", "_")[:-3], duong)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


DD = nap("03-du-doan.py")
DX = nap("04-de-xuat.py")


def chay(ls, chien_luoc):
    """Dự báo cuộn tuần cho một cửa hàng theo một chiến lược; trả về bảng dự báo + nhật ký cảnh báo."""
    goc_list = pd.date_range(GOC_TINH, DEN, freq="W-MON")
    tinh = DD.du_bao_tuan(ls, GOC_TINH, "C")
    tt = ls[["ngay", "ca", "ly_nhu_cau"]].assign(ca=lambda x: x["ca"].astype(str))
    moc_cat = {ca: None for ca in CA}           # ngày bắt đầu cửa sổ của từng ca sau khi cắt
    dem = {ca: 0 for ca in CA}                  # số tuần liền vượt ngưỡng
    tuan_dau = {ca: None for ca in CA}
    ra, nhat_ky = [], []
    for g in goc_list:
        if chien_luoc == "Tĩnh":
            f = tinh.copy()
            f["ngay"] = f["ngay"] + (g - GOC_TINH)
        else:
            phan = []
            for ca in CA:
                f_ca = DD.du_bao_tuan(ls, g, "C", tu_ngay=moc_cat[ca])
                phan.append(f_ca[f_ca["ca"] == ca])
            f = pd.concat(phan)
        f["ca"] = f["ca"].astype(str)
        f["goc"] = g
        f = f.merge(tt, on=["ngay", "ca"])
        ra.append(f)
        if chien_luoc == "Cuộn + cảnh báo":
            # Tuần vừa dự báo xong đã có số thật -> chấm sai số cho tuần sau dùng.
            for ca in CA:
                x = f[f["ca"] == ca]
                lech = x["ly_nhu_cau"].sum() / x["du_bao"].sum() - 1
                if abs(lech) > NGUONG:
                    dem[ca] += 1
                    tuan_dau[ca] = tuan_dau[ca] or g
                else:
                    dem[ca], tuan_dau[ca] = 0, None
                if dem[ca] == SO_TUAN_LIEN:
                    moc_cat[ca] = tuan_dau[ca]
                    nhat_ky.append({"phat_hien": g + pd.Timedelta(days=7), "ca": ca,
                                    "lech": lech, "cat_tu": tuan_dau[ca]})
                    dem[ca] = 0
    return pd.concat(ra), nhat_ky


def mape(df):
    return 100 * (np.abs(df["ly_nhu_cau"] - df["du_bao"]) / df["ly_nhu_cau"]).mean()


def tinh():
    d = doc_ca()
    ls = d[d["ma_cua_hang"] == "CH04"]
    kq, nhat_ky = {}, []
    for cl in ("Tĩnh", "Cuộn", "Cuộn + cảnh báo"):
        f, nk = chay(ls, cl)
        kq[cl] = f
        if nk:
            nhat_ky = nk
    # Chấm trên 12 tuần 06/10–28/12, riêng phần bị cú sốc (Sáng, Trưa ngày thường) và toàn bộ.
    bang = {}
    for cl, f in kq.items():
        f = f[f["goc"] >= TU]
        soc = f[(f["loai_ngay"] == "Ngày thường") & f["ca"].isin(["Sáng", "Trưa"])]
        bang[cl] = {"Sáng + Trưa ngày thường": mape(soc), "Toàn bộ các ca": mape(f)}
    bang = pd.DataFrame(bang)
    # Sai số theo tuần cho hình (ca Sáng + Trưa ngày thường).
    tuan = {}
    for cl, f in kq.items():
        soc = f[(f["loai_ngay"] == "Ngày thường") & f["ca"].isin(["Sáng", "Trưa"])]
        tuan[cl] = soc.groupby("goc").apply(lambda x: 100 * (x["ly_nhu_cau"].sum() / x["du_bao"].sum() - 1),
                                           include_groups=False)
    tuan = pd.DataFrame(tuan)

    # ── Điều chỉnh lịch ca theo dự báo mới (mô hình quyết định của Chặng 4) ──
    ts = DX.uoc_luong_duong_cong(d)
    bp_q, bp_u = bien_phi(ls["gia_tb_tai_quay_vnd"].iloc[0])
    lich_cu = {"Ngày thường": [3, 2, 3, 3], "Cuối tuần": [3, 3, 4, 4]}

    def s_cu(loai, ca):
        return lich_cu["Ngày thường" if loai == "Ngày thường" else "Cuối tuần"][CA.index(ca)]

    kb = DD.tinh()["kich_ban"]

    def s_tot(D, Du, kich_ban):
        v = [DX.ky_vong(D, Du, s, ts, bp_q, bp_u, kich_ban)["rong"] for s in range(NV_MIN, NV_MAX + 1)]
        return NV_MIN + int(np.argmax(v))

    # (a) Kiểm chứng ngược 11 tuần sau khi phát hiện: mỗi Thứ Hai đặt lại lịch theo
    #     dự báo "Cuộn + cảnh báo", rồi chấm lịch đó trên NHU CẦU THỰC TẾ của tuần.
    #     Số ly hủy và số dư đảm phí là ƯỚC TÍNH DỰA TRÊN MÔ HÌNH: không ai quan sát
    #     được tuần đó nếu đã xếp lịch khác.
    phat_hien = min(x["phat_hien"] for x in nhat_ky)
    f = kq["Cuộn + cảnh báo"]
    f = f[f["goc"] >= phat_hien].merge(
        ls[["ngay", "ca", "ly_ud_dat"]].assign(ca=lambda x: x["ca"].astype(str)), on=["ngay", "ca"])
    f_ud = pd.concat([DD.du_bao_tuan(ls, g, "C", cot="ly_ud_dat") for g in f["goc"].unique()])
    f_ud["ca"] = f_ud["ca"].astype(str)
    f = f.merge(f_ud.rename(columns={"du_bao": "du_bao_ud"})[["ngay", "ca", "du_bao_ud"]], on=["ngay", "ca"])
    gom = {ten: [0.0, 0.0, 0] for ten in ("Lịch cũ", "Tối ưu trên dự báo điểm", "Tối ưu trên năm kịch bản")}
    for _, r in f.iterrows():
        lua_chon = {"Lịch cũ": s_cu(r["loai_ngay"], r["ca"]),
                    "Tối ưu trên dự báo điểm": s_tot(r["du_bao"], r["du_bao_ud"], [1.0]),
                    "Tối ưu trên năm kịch bản": s_tot(r["du_bao"], r["du_bao_ud"], kb)}
        for ten, s in lua_chon.items():
            o = DX.mo_hinh_o(r["ly_nhu_cau"], r["ly_ud_dat"], s, ts, bp_q, bp_u)
            gom[ten][0] += o["ly_huy"]
            gom[ten][1] += o["rong"]
            gom[ten][2] += s
    so_tuan_pst = f["goc"].nunique()

    # (b) Lịch đề xuất cho tuần 05/01–11/01/2026.
    t = DX.nhu_cau_tuan("CH04")
    t["s_cu"] = [s_cu(l, c) for l, c in zip(t["loai_ngay"], t["ca"])]
    t["s_moi"] = [s_tot(D, Du, kb) for D, Du in zip(t["D"], t["ly_ud"])]
    o = list(zip(t["D"], t["ly_ud"]))
    lich_kq = {ten: DX.danh_gia_lich(o, list(t[c]), ts, bp_q, bp_u, kb) for ten, c in
               (("Lịch cũ", "s_cu"), ("Lịch đề xuất", "s_moi"))}

    return {"bang": bang, "tuan": tuan, "nhat_ky": nhat_ky, "pst": gom, "so_tuan_pst": so_tuan_pst,
            "phat_hien": phat_hien, "lich_2026": t, "lich_kq": lich_kq}


if __name__ == "__main__":
    k = tinh()
    print("MAPE của ba chiến lược dự báo, CH04, 12 tuần 06/10–28/12/2025")
    print(k["bang"].map(lambda v: pt(v)).to_string())
    print("\nNhật ký cảnh báo (chiến lược Cuộn + cảnh báo)")
    for x in k["nhat_ky"]:
        print(f"  {x['phat_hien']:%d/%m}: ca {x['ca']} lệch {pt(100 * x['lech'])} tuần thứ hai liên tiếp"
              f" -> chỉ dùng dữ liệu từ {x['cat_tu']:%d/%m}")
    print("\nSai số tuần (thực tế/dự báo − 1), Sáng + Trưa ngày thường")
    print(k["tuan"].round(1).to_string())
    print(f"\nKiểm chứng ngược trên nhu cầu thực tế, {k['so_tuan_pst']} tuần kể từ {k['phat_hien']:%d/%m} (ước tính theo mô hình):")
    goc = k["pst"]["Lịch cũ"]
    for ten, (huy, rong, ca_nv) in k["pst"].items():
        print(f"  {ten:<26} {so(ca_nv):>4} ca-người  {so(huy):>6} ly hủy  SDĐP − lương {so(rong / 1e6, 1):>8} triệu"
              f"  ({'+' if rong >= goc[1] else ''}{so((rong - goc[1]) / 1e6, 1)})")
    t = k["lich_2026"]
    print("\nLịch CH04 tuần 05/01–11/01/2026: cũ -> đề xuất")
    print(t.pivot_table(index="ngay", columns="ca", values=["s_cu", "s_moi"], sort=False).to_string())
    for ten, r in k["lich_kq"].items():
        print(f"  {ten:<14} {r['ca_nv']} ca-người, {so(r['ly_huy'])} ly hủy, SDĐP − lương {so(r['rong'] / 1e6, 2)} triệu")
