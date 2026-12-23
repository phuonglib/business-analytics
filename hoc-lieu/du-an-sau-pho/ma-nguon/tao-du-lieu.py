#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tao-du-lieu.py — Sinh bộ dữ liệu cho dự án vận dụng Sáu Phố.

    python tao-du-lieu.py

Doanh nghiệp trong dự án là chuỗi cà phê "Sáu Phố" gồm sáu cửa hàng tại Thành
phố Hồ Chí Minh. Đây là một doanh nghiệp GIẢ ĐỊNH và toàn bộ số liệu là dữ liệu
MÔ PHỎNG — không gán cho doanh nghiệp có thật nào.

Dữ liệu được sinh từ một mô hình vận hành có chủ đích. Mô hình đó được ghi rõ ở
đây cho người dạy và người tò mò, nhưng người học NÊN làm dự án trước khi đọc
phần này — vì việc tự tìm ra các cơ chế dưới đây chính là nội dung của dự án:

  * Nhu cầu theo cửa hàng × ca × thứ trong tuần × tháng, có Tết và xu hướng tăng.
  * Mưa (chủ yếu buổi chiều tối, mùa mưa tháng 5–11) làm khách tại quầy giảm và
    đơn ứng dụng tăng ở ca Chiều và ca Tối.
  * Cửa hàng gần trường đại học (CH05) vắng khách trong hai tháng nghỉ hè.
  * Thời gian chuẩn bị đồ uống tăng phi tuyến theo mức tải (số ly trên mỗi nhân
    viên mỗi giờ). Đơn ứng dụng bị hủy nhiều hơn khi khách phải chờ lâu; khách
    tại quầy bỏ về khi hàng đợi dài.
  * Từ 01/7/2025, cửa hàng CH03 mất một nhân viên ca Trưa và không tuyển bù.
  * Từ 01/10/2025, một tòa văn phòng mới khai trương gần CH04, nhu cầu ca Sáng
    và ca Trưa ngày thường tăng mạnh, trong khi lịch ca của cửa hàng giữ nguyên.

SEED cố định: chạy lại bao nhiêu lần cũng ra đúng bộ số liệu in trong tài liệu hướng dẫn.
"""
import os

import numpy as np
import pandas as pd

GOC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(GOC, "..", "du-lieu")
SEED = 2025

CA = ["Sáng", "Trưa", "Chiều", "Tối"]       # 6–10h, 10–14h, 14–18h, 18–22h
GIO_CA = 4                                   # mọi ca dài 4 giờ
CONG_SUAT = 20                               # ly/người/giờ ở mức tải tối đa
THU = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]

# ── Cửa hàng ─────────────────────────────────────────────────────────────
#  mã, tên, quận, loại khu vực, số chỗ ngồi, ngày khai trương, giá TB/ly tại quầy, hệ số quy mô
CUA_HANG = [
    ("CH01", "Sáu Phố – Quận 1", "Quận 1", "Văn phòng", 60, "2019-03-15", 50_000, 1.10),
    ("CH02", "Sáu Phố – Quận 3", "Quận 3", "Văn phòng", 55, "2020-06-01", 48_000, 1.00),
    ("CH03", "Sáu Phố – Phú Nhuận", "Phú Nhuận", "Hỗn hợp", 70, "2020-11-20", 45_000, 1.00),
    ("CH04", "Sáu Phố – Bình Thạnh", "Bình Thạnh", "Dân cư", 80, "2021-09-10", 42_000, 1.00),
    ("CH05", "Sáu Phố – Thủ Đức", "Thủ Đức", "Đại học", 90, "2022-08-15", 38_000, 1.00),
    ("CH06", "Sáu Phố – Gò Vấp", "Gò Vấp", "Dân cư", 75, "2023-04-01", 40_000, 0.90),
]
PHU_THU_UD = 1.15        # giá trên ứng dụng cao hơn giá tại quầy 15%

# Nhu cầu nền một ngày thường (ly mỗi ca) và hệ số Thứ Bảy, Chủ nhật theo loại khu vực.
NEN = {
    "Văn phòng": ([210, 190, 120, 50], (0.55, 0.45)),
    "Hỗn hợp": ([160, 200, 120, 90], (0.90, 0.85)),
    "Dân cư": ([120, 90, 110, 140], (1.25, 1.30)),
    "Đại học": ([140, 150, 170, 110], (0.70, 0.60)),
}
TY_LE_UD = {"Văn phòng": 0.30, "Hỗn hợp": 0.40, "Dân cư": 0.35, "Đại học": 0.25}

# Lịch ca hiện hành: số nhân viên mỗi ca (ngày thường, cuối tuần).
LICH = {
    "CH01": ([5, 4, 3, 2], [3, 3, 2, 2]),
    "CH02": ([5, 4, 3, 2], [3, 3, 2, 2]),
    "CH03": ([4, 4, 3, 2], [4, 4, 3, 2]),
    "CH04": ([3, 2, 3, 3], [3, 3, 4, 4]),
    "CH05": ([3, 3, 4, 3], [2, 2, 3, 2]),
    "CH06": ([3, 2, 3, 3], [3, 3, 4, 4]),
}
NGAY_MAT_NV_CH03 = pd.Timestamp("2025-07-01")      # CH03 mất 1 nhân viên ca Trưa
NGAY_VP_MOI_CH04 = pd.Timestamp("2025-10-01")      # tòa văn phòng mới gần CH04

MUA_VU = {1: 0.97, 2: 0.95, 3: 1.00, 4: 1.05, 5: 1.05, 6: 1.00,
          7: 0.98, 8: 0.98, 9: 1.00, 10: 1.00, 11: 1.02, 12: 1.04}
XAC_SUAT_MUA = {1: .05, 2: .03, 3: .05, 4: .15, 5: .45, 6: .60,
                7: .62, 8: .65, 9: .70, 10: .65, 11: .45, 12: .15}
NHIET_DO = {1: 26.5, 2: 27.2, 3: 28.4, 4: 29.6, 5: 29.3, 6: 28.4,
            7: 28.0, 8: 27.9, 9: 27.6, 10: 27.5, 11: 27.2, 12: 26.6}


def he_so_tet(ngay):
    """Tết Ất Tỵ: Mùng 1 là 29/01/2025. Đóng cửa Mùng 1–3, vắng khách quanh Tết."""
    if pd.Timestamp("2025-01-29") <= ngay <= pd.Timestamp("2025-01-31"):
        return 0.0
    if pd.Timestamp("2025-01-25") <= ngay <= pd.Timestamp("2025-01-28"):
        return 0.65
    if pd.Timestamp("2025-02-01") <= ngay <= pd.Timestamp("2025-02-02"):
        return 0.60
    if pd.Timestamp("2025-02-03") <= ngay <= pd.Timestamp("2025-02-09"):
        return 0.85
    return 1.0


def he_so_mua(mm):
    """(hệ số khách tại quầy, hệ số đơn ứng dụng) theo lượng mưa trong ngày."""
    if mm > 15:
        return 0.70, 1.30
    if mm >= 5:
        return 0.88, 1.12
    if mm > 0:
        return 0.97, 1.03
    return 1.0, 1.0


def thoi_gian_chuan_bi(rho, rng):
    """Phút chuẩn bị trung bình của ca theo mức tải rho (tỷ số tải/công suất)."""
    rho = min(rho, 0.90)
    return max(3.0, 3.5 + 1.2 * rho / (1 - rho) + rng.normal(0, 0.35))


def xac_suat_huy(phut_cho):
    """Khách hủy đơn ứng dụng khi phải chờ lâu — đường cong logistic."""
    return 1 / (1 + np.exp(-(-4.8 + 0.34 * phut_cho)))


def ty_le_bo_ve(phut):
    """Tỷ lệ khách tại quầy bỏ về khi hàng đợi dài."""
    return float(np.clip((phut - 7) * 0.03, 0, 0.30))


def main():
    rng = np.random.default_rng(SEED)
    os.makedirs(OUT, exist_ok=True)
    ngay_all = pd.date_range("2025-01-01", "2025-12-31", freq="D")

    # ── Thời tiết (biến ngoại sinh) ──────────────────────────────────────
    co_mua = np.array([rng.uniform() < XAC_SUAT_MUA[d.month] for d in ngay_all])
    luong = np.where(co_mua, np.round(rng.gamma(1.2, 14.0, size=len(ngay_all)), 1), 0.0)
    nhiet = np.round([NHIET_DO[d.month] + rng.normal(0, 0.9) for d in ngay_all], 1)
    thoi_tiet = pd.DataFrame({"ngay": ngay_all.strftime("%Y-%m-%d"),
                              "luong_mua_mm": luong, "nhiet_do_tb_c": nhiet})
    mua_theo_ngay = dict(zip(ngay_all, luong))

    dong_ca, dong_don = [], []
    for (ma, ten, quan, loai, cho, kt, gia, quy_mo) in CUA_HANG:
        nen, (he_t7, he_cn) = NEN[loai]
        ud = TY_LE_UD[loai]
        stt_don = 0
        for ngay in ngay_all:
            tet = he_so_tet(ngay)
            if tet == 0:
                continue                               # đóng cửa ngày Tết
            dow = ngay.dayofweek
            cuoi_tuan = dow >= 5
            he_thu = he_t7 if dow == 5 else (he_cn if dow == 6 else 1.0)
            xu_huong = 1 + 0.06 * (ngay.dayofyear / 365)
            nhieu_ngay = rng.lognormal(0, 0.06)
            he_he = 0.75 if (ma == "CH05" and ngay.month in (7, 8)) else 1.0
            lich = LICH[ma][1 if cuoi_tuan else 0]
            hs_mua_q, hs_mua_u = he_so_mua(mua_theo_ngay[ngay])
            for k, ca in enumerate(CA):
                lam = (nen[k] * quy_mo * he_thu * MUA_VU[ngay.month] * xu_huong
                       * tet * he_he * nhieu_ngay)
                if ma == "CH04" and ngay >= NGAY_VP_MOI_CH04 and not cuoi_tuan and ca in ("Sáng", "Trưa"):
                    lam *= 1.45 if ca == "Sáng" else 1.40
                # Mưa chủ yếu rơi vào buổi chiều tối ở TP.HCM.
                mq, mu = (hs_mua_q, hs_mua_u) if ca in ("Chiều", "Tối") else (1.0, 1.0)
                khach_q = rng.poisson(lam * (1 - ud) * mq)
                so_don = rng.poisson(lam * ud * mu / 1.6)
                ly_don = 1 + rng.poisson(0.6, size=so_don)

                nv = lich[k]
                if ma == "CH03" and ca == "Trưa" and ngay >= NGAY_MAT_NV_CH03:
                    nv -= 1

                tai = khach_q + ly_don.sum()
                rho = tai / (nv * GIO_CA * CONG_SUAT)
                tg = thoi_gian_chuan_bi(rho, rng)

                cho_don = tg * rng.lognormal(0, 0.22, size=so_don)
                huy = rng.uniform(size=so_don) < xac_suat_huy(cho_don)
                ly_q_ban = rng.binomial(khach_q, 1 - ty_le_bo_ve(tg))

                gia_q = gia * rng.normal(1, 0.02)
                gia_u = gia * PHU_THU_UD
                ly_giao = int(ly_don[~huy].sum())
                doanh_thu = ly_q_ban * gia_q + ly_giao * gia_u

                dong_ca.append({
                    "ngay": ngay.strftime("%Y-%m-%d"), "thu": THU[dow],
                    "ma_cua_hang": ma, "ca": ca, "so_nhan_vien": nv,
                    "ly_tai_quay": int(ly_q_ban),
                    "don_ud_dat": int(so_don), "don_ud_huy": int(huy.sum()),
                    "ly_ud_dat": int(ly_don.sum()), "ly_ud_giao": ly_giao,
                    "doanh_thu_vnd": int(round(doanh_thu / 1000) * 1000),
                    "tg_chuan_bi_tb_phut": round(tg, 1),
                })
                if ma == "CH03":
                    gio_bd = 6 + 4 * k
                    phut = np.sort(rng.integers(0, 240, size=so_don))
                    for i in range(so_don):
                        stt_don += 1
                        dong_don.append({
                            "ma_don": f"UD03-{stt_don:06d}",
                            "ngay": ngay.strftime("%Y-%m-%d"), "ca": ca,
                            "gio_dat": f"{gio_bd + phut[i] // 60:02d}:{phut[i] % 60:02d}",
                            "so_ly": int(ly_don[i]),
                            "gia_tri_vnd": int(round(ly_don[i] * gia_u / 1000) * 1000),
                            "tg_cho_phut": round(float(cho_don[i]), 1),
                            "trang_thai": "Hủy" if huy[i] else "Hoàn tất",
                        })

    cua_hang = pd.DataFrame([{
        "ma_cua_hang": r[0], "ten_cua_hang": r[1], "quan": r[2], "loai_khu_vuc": r[3],
        "so_cho_ngoi": r[4], "ngay_khai_truong": r[5], "gia_tb_tai_quay_vnd": r[6],
    } for r in CUA_HANG])

    ca = pd.DataFrame(dong_ca)
    don = pd.DataFrame(dong_don)

    def luu(df, ten):
        df.to_csv(os.path.join(OUT, ten), index=False, encoding="utf-8-sig")
        print(f"  {ten:<26} {len(df):>7,} dòng  {len(df.columns):>2} cột")

    print("Sinh dữ liệu dự án Sáu Phố (seed = %d):" % SEED)
    luu(cua_hang, "cua-hang.csv")
    luu(ca, "ca-lam-viec.csv")
    luu(thoi_tiet, "thoi-tiet.csv")
    luu(don, "don-ung-dung-ch03.csv")


if __name__ == "__main__":
    main()
