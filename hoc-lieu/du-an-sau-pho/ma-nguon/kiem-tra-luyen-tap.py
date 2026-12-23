#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kiem-tra-luyen-tap.py — In các "con số đối chiếu" cho năm bộ dữ liệu luyện tập.

    python kiem-tra-luyen-tap.py

Mục "Năm bộ dữ liệu luyện tập" của tài liệu hướng dẫn chỉ giao đề bài và con số đối
chiếu, không giải sẵn. Hãy tự làm trước (bằng Excel hay Python đều được) rồi
mới chạy script này để so. Nếu con số của bạn lệch, đọc phần mã tương ứng bên
dưới để tìm chỗ khác biệt — thường là ở cách chia nhóm hoặc cách chọn mốc ngày.

Hàm tinh() trả về một từ điển để script dựng sách đọc lại; chạy trực tiếp thì
in ra màn hình.
"""
import os

import numpy as np
import pandas as pd

DL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "du-lieu", "luyen-tap")


def doc(ten, **kw):
    return pd.read_csv(os.path.join(DL, ten), **kw)


def rfm():
    """Bộ 1 — mô tả: phân khúc RFM, chia ngũ phân vị, cộng điểm 3–15."""
    gd = doc("giao-dich-ban-le.csv", parse_dates=["ngay_mua"])
    moc = gd["ngay_mua"].max() + pd.Timedelta(days=1)   # mốc cố định, không dùng "hôm nay"
    r = gd.groupby("ma_khach_hang").agg(
        R=("ngay_mua", lambda s: (moc - s.max()).days),
        F=("ma_don", "count"), M=("gia_tri_don_vnd", "sum"))
    r["R_d"] = pd.qcut(r["R"], 5, labels=[5, 4, 3, 2, 1]).astype(int)        # R nhỏ là tốt
    r["F_d"] = pd.qcut(r["F"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    r["M_d"] = pd.qcut(r["M"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
    diem = r[["R_d", "F_d", "M_d"]].sum(axis=1)
    kc = diem >= 12                                                         # "khách kim cương"
    return {"so_kh": len(r), "kc_so": int(kc.sum()),
            "kc_ty_le_kh": 100 * kc.mean(), "kc_ty_le_dt": 100 * r.loc[kc, "M"].sum() / r["M"].sum()}


def vo_no():
    """Bộ 2 — chẩn đoán: tỷ lệ vỡ nợ theo tứ phân vị gánh nặng trả nợ."""
    v = doc("ho-so-vay.csv")
    v["vo_no"] = (v["ket_qua"] == "Vỡ nợ").astype(int)
    nhom = pd.qcut(v["ty_le_tra_no_tren_thu_nhap"], 4, labels=False)
    tl = v.groupby(nhom)["vo_no"].mean() * 100
    return {"chung": 100 * v["vo_no"].mean(), "q1": tl.iloc[0], "q4": tl.iloc[3]}


def gia_thue():
    """Bộ 3 — dự đoán: hồi quy bội, tách 80/20 theo một hoán vị cố định.

    Không dùng scikit-learn để bớt một thư viện phải cài; phép tách và phép
    hồi quy dưới đây cho kết quả tương đương train_test_split + LinearRegression.
    """
    c = doc("gia-thue-can-ho.csv")
    X = pd.get_dummies(c[["quan", "dien_tich_m2", "so_phong_ngu", "tang",
                          "khoang_cach_trung_tam_km", "co_thang_may"]],
                       columns=["quan"], drop_first=True).astype(float)
    X.insert(0, "hang_so", 1.0)
    y = c["gia_thue_thang_vnd"].astype(float).values
    idx = np.random.default_rng(42).permutation(len(c))
    kd, hl = idx[:len(c) // 5], idx[len(c) // 5:]                       # 20% kiểm định
    b, *_ = np.linalg.lstsq(X.values[hl], y[hl], rcond=None)
    du = X.values[kd] @ b
    r2 = 1 - ((y[kd] - du) ** 2).sum() / ((y[kd] - y[kd].mean()) ** 2).sum()
    he = dict(zip(X.columns, b))
    return {"r2": r2, "mae": np.abs(y[kd] - du).mean(),
            "m2": he["dien_tich_m2"], "km": he["khoang_cach_trung_tam_km"]}


def tiep_thi():
    """Bộ 4 — đề xuất: phân bổ ngân sách khi doanh thu = a·căn(chi phí)."""
    d = doc("chien-dich-tiep-thi.csv")
    a = {}
    for kenh, g in d.groupby("kenh"):
        x, y = np.sqrt(g["chi_phi_vnd"].values), g["doanh_thu_vnd"].values
        a[kenh] = float(x @ y / (x @ x))
    ngan_sach = d.groupby("thang")["chi_phi_vnd"].sum().mean()
    k = sorted(a)
    w = np.array([a[i] ** 2 for i in k])
    toi_uu = w / w.sum() * ngan_sach                                    # x_k tỷ lệ với a_k bình phương
    hien_tai = d.groupby("kenh")["chi_phi_vnd"].mean()[k].values
    dt = lambda x: sum(a[i] * np.sqrt(v) for i, v in zip(k, x))
    return {"ngan_sach": ngan_sach, "dt_hien_tai": dt(hien_tai), "dt_toi_uu": dt(toi_uu)}


def danh_gia():
    """Bộ 5 — thích ứng: nhãn cảm xúc theo điểm sao, ba phàn nàn hàng đầu."""
    dg = doc("danh-gia-san-pham.csv")
    tieu_cuc = dg["diem_sao"] <= 2
    top = dg.loc[tieu_cuc, "noi_dung"].value_counts().head(3)
    return {"n": len(dg), "tich_cuc": int((dg["diem_sao"] >= 4).sum()),
            "tieu_cuc": int(tieu_cuc.sum()), "sao_tb": dg["diem_sao"].mean(),
            "phan_nan": [(t, int(n)) for t, n in top.items()]}


def tinh():
    return {"rfm": rfm(), "vo_no": vo_no(), "gia_thue": gia_thue(),
            "tiep_thi": tiep_thi(), "danh_gia": danh_gia()}


if __name__ == "__main__":
    k = tinh()
    r = k["rfm"]
    print("Bộ 1 – RFM: %d khách; khách kim cương (điểm 12–15) = %d khách = %.1f%% số khách, %.1f%% doanh thu"
          % (r["so_kh"], r["kc_so"], r["kc_ty_le_kh"], r["kc_ty_le_dt"]))
    v = k["vo_no"]
    print("Bộ 2 – Vỡ nợ: chung %.1f%%; nhóm gánh nặng thấp nhất %.1f%%, cao nhất %.1f%%" % (v["chung"], v["q1"], v["q4"]))
    g = k["gia_thue"]
    print("Bộ 3 – Giá thuê: R2 kiểm định %.3f; MAE %s đồng; hệ số m2 %s; hệ số km %s"
          % (g["r2"], f"{g['mae']:,.0f}", f"{g['m2']:,.0f}", f"{g['km']:,.0f}"))
    t = k["tiep_thi"]
    print("Bộ 4 – Tiếp thị: ngân sách %.1f triệu/tháng; doanh thu %.0f -> %.0f triệu (+%.1f%%)"
          % (t["ngan_sach"] / 1e6, t["dt_hien_tai"] / 1e6, t["dt_toi_uu"] / 1e6,
             100 * (t["dt_toi_uu"] / t["dt_hien_tai"] - 1)))
    d = k["danh_gia"]
    print("Bộ 5 – Đánh giá: %d đánh giá; %d tích cực, %d tiêu cực; %.2f sao; phàn nàn đầu: %s"
          % (d["n"], d["tich_cuc"], d["tieu_cuc"], d["sao_tb"], d["phan_nan"][0]))
