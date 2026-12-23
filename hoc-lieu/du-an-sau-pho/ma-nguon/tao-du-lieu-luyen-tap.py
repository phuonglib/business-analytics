#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tao-du-lieu-luyen-tap.py — Sinh năm bộ dữ liệu luyện tập của dự án vận dụng Sáu Phố.

    python tao-du-lieu-luyen-tap.py

Sinh ra thư mục ../du-lieu/luyen-tap/ với năm tệp CSV, mỗi tệp ứng với một loại hình phân
tích. Dữ liệu là dữ liệu giả định đặt trong bối cảnh Việt Nam, đơn vị tiền là
đồng — sách không gán số liệu tự đặt cho doanh nghiệp có thật.

SEED cố định nên mọi lần chạy đều cho đúng bộ số liệu in trong tài liệu hướng dẫn. Người học
chạy lại script này sẽ ra kết quả trùng khít với các con số ở phần hướng dẫn,
nhờ đó tự kiểm được mình làm đúng hay sai.
"""
import os
import numpy as np
import pandas as pd

SEED = 2024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "du-lieu", "luyen-tap")
rng = np.random.default_rng(SEED)
os.makedirs(OUT, exist_ok=True)


def luu(df, ten, mo_ta):
    duong_dan = os.path.join(OUT, ten)
    df.to_csv(duong_dan, index=False, encoding="utf-8-sig")
    print(f"  {ten:<28} {len(df):>6} dòng  {len(df.columns)} cột — {mo_ta}")


# ══════════════ 1. Giao dịch bán lẻ (phân tích mô tả — RFM) ══════════════
n_kh, n_gd = 800, 6000
ma_kh = [f"KH{i:04d}" for i in range(1, n_kh + 1)]
# Tần suất mua khác nhau giữa các khách: dùng phân phối lệch để có nhóm
# khách trung thành thật sự, nếu rải đều thì RFM sẽ không tách được nhóm nào.
trong_so = rng.gamma(shape=1.6, scale=1.0, size=n_kh)
trong_so /= trong_so.sum()

kh_gd = rng.choice(ma_kh, size=n_gd, p=trong_so)
ngay = pd.to_datetime("2024-01-01") + pd.to_timedelta(
    rng.integers(0, 365, size=n_gd), unit="D")
gia_tri = np.round(rng.lognormal(mean=13.0, sigma=0.75, size=n_gd) / 1000) * 1000

giao_dich = pd.DataFrame({
    "ma_don": [f"DH{i:06d}" for i in range(1, n_gd + 1)],
    "ma_khach_hang": kh_gd,
    "ngay_mua": ngay.strftime("%Y-%m-%d"),
    "gia_tri_don_vnd": gia_tri.astype("int64"),
    "kenh": rng.choice(["Cửa hàng", "Website", "Ứng dụng"], size=n_gd,
                       p=[0.45, 0.30, 0.25]),
}).sort_values("ngay_mua").reset_index(drop=True)
luu(giao_dich, "giao-dich-ban-le.csv", "phân khúc khách hàng bằng RFM")

# ══════════════ 2. Hồ sơ vay (phân tích chẩn đoán) ══════════════
n = 1500
thu_nhap = np.round(rng.lognormal(mean=16.9, sigma=0.45, size=n) / 100000) * 100000
so_tien_vay = np.round(thu_nhap * rng.uniform(3, 18, size=n) / 1000000) * 1000000
ky_han = rng.choice([12, 24, 36, 48, 60], size=n, p=[.15, .25, .30, .18, .12])
tuoi = rng.integers(22, 60, size=n)
so_lan_tre = rng.poisson(0.45, size=n)
ty_le_no_thu_nhap = np.round(so_tien_vay / ky_han / thu_nhap, 3)

# Xác suất vỡ nợ tăng theo gánh nặng trả nợ và lịch sử trễ hạn — quan hệ có
# thật trong dữ liệu để phần chẩn đoán ở chương tìm ra được điều gì đó.
diem = (-2.2 + 3.4 * ty_le_no_thu_nhap + 0.55 * so_lan_tre
        - 0.02 * (tuoi - 22) + rng.normal(0, 0.6, size=n))
vo_no = (1 / (1 + np.exp(-diem)) > rng.uniform(size=n)).astype(int)

ho_so_vay = pd.DataFrame({
    "ma_ho_so": [f"HS{i:05d}" for i in range(1, n + 1)],
    "tuoi": tuoi,
    "thu_nhap_thang_vnd": thu_nhap.astype("int64"),
    "so_tien_vay_vnd": so_tien_vay.astype("int64"),
    "ky_han_thang": ky_han,
    "muc_dich": rng.choice(["Tiêu dùng", "Mua nhà", "Kinh doanh", "Mua xe"],
                           size=n, p=[.40, .22, .25, .13]),
    "ty_le_tra_no_tren_thu_nhap": ty_le_no_thu_nhap,
    "so_lan_tre_han_truoc": so_lan_tre,
    "ket_qua": np.where(vo_no == 1, "Vỡ nợ", "Hoàn trả"),
})
luu(ho_so_vay, "ho-so-vay.csv", "yếu tố liên quan đến hoàn trả khoản vay")

# ══════════════ 3. Giá thuê căn hộ (phân tích dự đoán) ══════════════
n = 1200
quan = rng.choice(["Quận 1", "Quận 3", "Bình Thạnh", "Phú Nhuận",
                   "Gò Vấp", "Thủ Đức"], size=n,
                  p=[.12, .13, .22, .15, .20, .18])
phu_gia_quan = {"Quận 1": 6.5, "Quận 3": 5.0, "Phú Nhuận": 3.2,
                "Bình Thạnh": 2.4, "Gò Vấp": 0.8, "Thủ Đức": 0.0}
dien_tich = np.round(rng.normal(62, 18, size=n)).clip(28, 130)
so_pn = np.clip((dien_tich // 32).astype(int), 1, 4)
tang = rng.integers(1, 25, size=n)
kc_trung_tam = np.round(np.array([12 - phu_gia_quan[q] for q in quan])
                        + rng.normal(0, 1.2, size=n), 1).clip(0.5, 20)
thang_may = rng.choice([1, 0], size=n, p=[.72, .28])

gia = (2_600_000
       + dien_tich * 118_000
       + np.array([phu_gia_quan[q] for q in quan]) * 950_000
       + so_pn * 900_000
       + thang_may * 1_400_000
       - kc_trung_tam * 260_000
       + rng.normal(0, 1_700_000, size=n))
gia = (np.round(gia / 100000) * 100000).clip(3_500_000, None)

can_ho = pd.DataFrame({
    "ma_tin": [f"BDS{i:05d}" for i in range(1, n + 1)],
    "quan": quan,
    "dien_tich_m2": dien_tich.astype(int),
    "so_phong_ngu": so_pn,
    "tang": tang,
    "khoang_cach_trung_tam_km": kc_trung_tam,
    "co_thang_may": thang_may,
    "gia_thue_thang_vnd": gia.astype("int64"),
})
luu(can_ho, "gia-thue-can-ho.csv", "dự đoán giá thuê căn hộ")

# ══════════════ 4. Chiến dịch tiếp thị (phân tích đề xuất) ══════════════
kenh_ts = {
    # kênh: (hệ số hiệu quả, mức bão hòa — chi càng nhiều thì hiệu suất biên càng giảm)
    "Tìm kiếm trả phí": (1.00, 260_000_000),
    "Mạng xã hội": (0.86, 200_000_000),
    "Hiển thị": (0.55, 150_000_000),
    "Người ảnh hưởng": (0.93, 120_000_000),
    "Thư điện tử": (1.35, 45_000_000),
}
dong = []
for thang in range(1, 13):
    for kenh, (hs, bao_hoa) in kenh_ts.items():
        chi = float(np.round(rng.uniform(0.25, 1.0) * bao_hoa / 1_000_000)) * 1_000_000
        # Đường cong bão hòa: doanh thu tăng theo căn bậc hai của chi phí.
        dt = hs * 3.1 * np.sqrt(chi * bao_hoa) * rng.normal(1.0, 0.09)
        khach = max(1, int(dt / rng.normal(2_400_000, 260_000)))
        dong.append({
            "thang": f"2024-{thang:02d}",
            "kenh": kenh,
            "chi_phi_vnd": int(chi),
            "so_khach_moi": khach,
            "doanh_thu_vnd": int(np.round(dt / 100000) * 100000),
        })
luu(pd.DataFrame(dong), "chien-dich-tiep-thi.csv", "phân bổ ngân sách tiếp thị")

# ══════════════ 5. Đánh giá sản phẩm (phân tích thích ứng/tự chủ) ══════════
mau_tot = ["Giao hàng nhanh, đóng gói cẩn thận.",
           "Dùng rất ổn, đáng tiền.",
           "Chất lượng tốt hơn mong đợi.",
           "Shop tư vấn nhiệt tình, sẽ mua lại.",
           "Hàng đúng mô tả, pin trâu."]
mau_xau = ["Hàng lỗi, phải đổi trả mất công.",
           "Giao chậm gần hai tuần.",
           "Không giống hình, thất vọng.",
           "Dùng được ba hôm là hỏng.",
           "Giá cao so với chất lượng."]
mau_trung = ["Tạm ổn, chưa có gì đặc biệt.",
             "Bình thường, đúng tầm giá.",
             "Ổn nhưng đóng gói hơi sơ sài."]
n = 900
sao = rng.choice([1, 2, 3, 4, 5], size=n, p=[.08, .09, .18, .30, .35])
noi_dung = [
    rng.choice(mau_tot) if s >= 4 else (rng.choice(mau_xau) if s <= 2
                                        else rng.choice(mau_trung))
    for s in sao
]
danh_gia = pd.DataFrame({
    "ma_danh_gia": [f"DG{i:05d}" for i in range(1, n + 1)],
    "ma_san_pham": rng.choice([f"SP{i:03d}" for i in range(1, 41)], size=n),
    "ma_khach_hang": rng.choice(ma_kh, size=n),
    "diem_sao": sao,
    "noi_dung": noi_dung,
    "ngay_danh_gia": (pd.to_datetime("2024-01-01") + pd.to_timedelta(
        rng.integers(0, 365, size=n), unit="D")).strftime("%Y-%m-%d"),
})
luu(danh_gia, "danh-gia-san-pham.csv", "gợi ý sản phẩm và phân tích cảm xúc")

print(f"\nXong. Năm tệp trong du-lieu/luyen-tap/ (seed={SEED}, chạy lại cho kết quả trùng khít).")
