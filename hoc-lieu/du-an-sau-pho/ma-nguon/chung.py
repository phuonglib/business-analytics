# -*- coding: utf-8 -*-
"""chung.py — Hằng số và hàm đọc dữ liệu dùng chung cho năm chặng của dự án Sáu Phố.

Không chạy trực tiếp tệp này; các script 01-…05- nạp nó.

Các hằng số kinh tế dưới đây là GIẢ ĐỊNH của dự án (tài liệu Dự án vận dụng Sáu Phố, mục "Dự án xuyên
suốt"), không phải số liệu của doanh nghiệp có thật. Đổi một con số ở đây thì
mọi chặng sau tự tính lại theo.
"""
import os

import numpy as np
import pandas as pd

GOC = os.path.dirname(os.path.abspath(__file__))
DL = os.path.join(GOC, "..", "du-lieu")

CA = ["Sáng", "Trưa", "Chiều", "Tối"]
GIO_CA = 4                         # mỗi ca 4 giờ
GIA_VON_LY = 13_500                # nguyên liệu + ly + ống hút, đồng/ly
HOA_HONG_UD = 0.25                 # ứng dụng giao hàng thu 25% giá trị đơn
PHU_THU_UD = 1.15                  # giá trên ứng dụng cao hơn tại quầy 15%
LUONG_CA = 140_000                 # chi phí một nhân viên cho một ca 4 giờ, đồng
NV_MIN, NV_MAX = 2, 7              # tối thiểu để mở ca an toàn; tối đa quầy chứa được

NGAY_MAT_NV_CH03 = "2025-07-01"
NGAY_VP_MOI_CH04 = "2025-10-01"


def doc_ca():
    """Bảng ca làm việc, kèm vài cột suy ra dùng ở mọi chặng."""
    d = pd.read_csv(os.path.join(DL, "ca-lam-viec.csv"), parse_dates=["ngay"])
    ch = pd.read_csv(os.path.join(DL, "cua-hang.csv"))
    d = d.merge(ch[["ma_cua_hang", "loai_khu_vuc", "gia_tb_tai_quay_vnd"]], on="ma_cua_hang")
    tt = pd.read_csv(os.path.join(DL, "thoi-tiet.csv"), parse_dates=["ngay"])
    d = d.merge(tt, on="ngay", how="left")
    d["thang"] = d["ngay"].dt.month
    d["loai_ngay"] = np.select([d["ngay"].dt.dayofweek == 5, d["ngay"].dt.dayofweek == 6],
                               ["Thứ Bảy", "Chủ nhật"], "Ngày thường")
    # NHU CẦU = mọi ly khách muốn mua, kể cả đơn đã bị hủy.
    # LY BÁN  = chỉ những ly thực sự giao được. Chặng 3 giải thích vì sao phải phân biệt.
    d["ly_nhu_cau"] = d["ly_tai_quay"] + d["ly_ud_dat"]
    d["ly_ban"] = d["ly_tai_quay"] + d["ly_ud_giao"]
    # Mức tải: số ly mỗi nhân viên phải pha trong một giờ.
    d["tai_nv_gio"] = d["ly_nhu_cau"] / (d["so_nhan_vien"] * GIO_CA)
    d["ca"] = pd.Categorical(d["ca"], CA, ordered=True)
    return d


def doc_don_ch03():
    return pd.read_csv(os.path.join(DL, "don-ung-dung-ch03.csv"), parse_dates=["ngay"])


def bien_phi(gia_tai_quay):
    """Số dư đảm phí một ly (đồng): (tại quầy, qua ứng dụng)."""
    return gia_tai_quay - GIA_VON_LY, gia_tai_quay * PHU_THU_UD * (1 - HOA_HONG_UD) - GIA_VON_LY


def pt(x, so=1):
    """In phần trăm theo quy ước của sách: 12,3%."""
    return f"{x:.{so}f}".replace(".", ",") + "%"


def so(x, so_le=0):
    """In số theo quy ước của sách: 1.234.567 hoặc 12,3."""
    s = f"{x:,.{so_le}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")
