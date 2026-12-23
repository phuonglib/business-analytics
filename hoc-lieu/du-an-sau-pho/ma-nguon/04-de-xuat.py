#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""04-de-xuat.py — Chặng 4: Phân tích đề xuất (tài liệu Dự án vận dụng Sáu Phố, mục "Chặng 4 – Đề xuất").

    python 04-de-xuat.py

Câu hỏi của chặng: tuần 05/01–11/01/2026, CH03 nên bố trí mỗi ca bao nhiêu nhân
viên để số dư đảm phí trừ tiền lương là lớn nhất?

Mô hình quyết định nối ba mắt xích:

  nhu cầu D (dự báo ở Chặng 3)
    -> mức sử dụng u = D / (số nhân viên × 4 giờ × 20 ly/giờ)
    -> tỷ lệ hủy h = 1 / (1 + e^-(α + β·u/(1 − u)))      [α, β ước lượng từ dữ liệu]
    -> số dư đảm phí − lương = ly tại quầy × 31.500 + ly ứng dụng × (1 − h) × 25.312,5
                               − số nhân viên × 140.000

Nhu cầu không được đưa vào như MỘT con số dự báo mà như NĂM KỊCH BẢN (dự báo
nhân với phân vị 10, 30, 50, 70, 90 của tỷ số thực tế/dự báo ở Chặng 3). Lý do:
đường cong hủy cong lên rất gắt, nên một ngày đông hơn dự báo 15% gây thiệt hại
lớn hơn nhiều so với cái lợi của một ngày vắng hơn 15%. Tối ưu trên con số trung
bình sẽ bỏ qua sự bất đối xứng đó và xếp thiếu người (xem Chặng 5).

Dạng u/(1 − u) lấy từ lý thuyết hàng đợi: thời gian chờ tăng chậm khi quầy còn
rảnh rồi tăng vọt khi u tiến tới 1. Chặng 2 đã thấy tỷ lệ hủy đi theo thời gian
chờ; ở đây ta nối thẳng tỷ lệ hủy với mức sử dụng để mô hình chỉ còn hai tham số.

Hằng số 20 ly/người/giờ là định mức thao tác (đo bằng bấm giờ tại quầy), được
cho sẵn như một thông số vận hành. Mô hình BỎ QUA khách tại quầy bỏ về khi chờ
lâu — vì dữ liệu không ghi lại họ — nên lợi ích của việc thêm người bị tính
THẤP hơn thực tế. Sai lệch này đi về phía thận trọng.
"""
import importlib.util
import os

import numpy as np
import pandas as pd
from scipy.optimize import Bounds, LinearConstraint, milp, minimize

from chung import CA, GIO_CA, LUONG_CA, NV_MAX, NV_MIN, bien_phi, doc_ca, pt, so

CONG_SUAT = 20          # ly/người/giờ — định mức thao tác
U_TRAN = 0.90           # chặn mức sử dụng để công thức không tiến ra vô cùng


def nap(ten):
    """Nạp script chặng trước (tên tệp có dấu gạch nối nên không import thẳng được)."""
    duong = os.path.join(os.path.dirname(os.path.abspath(__file__)), ten)
    spec = importlib.util.spec_from_file_location(ten.replace("-", "_")[:-3], duong)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def bien_doi(L):
    """Mức tải L (ly/người/giờ) -> u/(1 − u), có chặn u ở 0,9."""
    u = np.minimum(np.asarray(L, dtype=float) / CONG_SUAT, U_TRAN)
    return u / (1 - u)


# ── Đường cong hủy – tải: ước lượng từ dữ liệu cả chuỗi năm 2025 ─────────
def uoc_luong_duong_cong(d):
    """Hồi quy logistic theo nhóm: mỗi dòng ca có n đơn đặt, k đơn hủy, mức tải L.

    Cực đại hóa hàm hợp lý nhị thức bằng scipy — tương đương lệnh glm(family =
    binomial) của R hay statsmodels.GLM của Python.
    """
    x = bien_doi(d["tai_nv_gio"])
    n, k = d["don_ud_dat"].values, d["don_ud_huy"].values
    def am_log_lh(th):
        z = th[0] + th[1] * x
        return -(k * z - n * np.logaddexp(0, z)).sum()
    alpha, beta = minimize(am_log_lh, [-3.0, 0.3], method="BFGS").x
    # Đối chiếu đường cong với tỷ lệ hủy quan sát theo từng khoảng tải.
    p = 1 / (1 + np.exp(-(alpha + beta * x)))
    nhom = pd.cut(d["tai_nv_gio"], [0, 8, 10, 12, 13, 14, 15, 16, 17, 40])
    doi_chieu = pd.DataFrame({"n": d["don_ud_dat"], "k": d["don_ud_huy"], "p": p * d["don_ud_dat"],
                              "nhom": nhom}).groupby("nhom", observed=True).agg(
        so_ca=("n", "size"), dat=("n", "sum"), huy=("k", "sum"), du=("p", "sum"))
    doi_chieu["quan_sat"] = 100 * doi_chieu["huy"] / doi_chieu["dat"]
    doi_chieu["mo_hinh"] = 100 * doi_chieu["du"] / doi_chieu["dat"]
    return {"alpha": alpha, "beta": beta, "doi_chieu": doi_chieu}


def mo_hinh_o(D, D_ud, s, ts, bp_q, bp_u):
    """Kết quả kỳ vọng của MỘT ô (một ca, một ngày) khi bố trí s nhân viên."""
    L = D / (s * GIO_CA)
    u = min(L / CONG_SUAT, U_TRAN)
    h = 1 / (1 + np.exp(-(ts["alpha"] + ts["beta"] * u / (1 - u))))
    sddp = (D - D_ud) * bp_q + D_ud * (1 - h) * bp_u
    return {"L": L, "u": u, "h": h, "sddp": sddp, "rong": sddp - s * LUONG_CA, "ly_huy": D_ud * h}


def ky_vong(D, D_ud, s, ts, bp_q, bp_u, kb):
    """Trung bình kết quả của một ô trên các kịch bản nhu cầu kb (mỗi kịch bản đồng trọng số)."""
    r = [mo_hinh_o(D * q, D_ud * q, s, ts, bp_q, bp_u) for q in kb]
    return {x: float(np.mean([y[x] for y in r])) for x in ("h", "sddp", "rong", "ly_huy")}


def danh_gia_lich(o, lich, ts, bp_q, bp_u, kb):
    r = [ky_vong(D, Du, s, ts, bp_q, bp_u, kb) for (D, Du), s in zip(o, lich)]
    return {"rong": sum(x["rong"] for x in r), "ly_huy": sum(x["ly_huy"] for x in r),
            "ca_nv": int(sum(lich))}


def toi_uu(o, ts, bp_q, bp_u, kb, ngan_sach=None):
    """Chọn số nhân viên cho từng ô. Biến nhị phân x[ô, s] = 1 nếu ô dùng s người.

    Không có ngân sách: mỗi ô tự chọn s tốt nhất. Có ngân sách: tổng số ca-người
    không vượt ngan_sach — bài toán quy hoạch nguyên, giải bằng scipy.optimize.milp.
    """
    muc = list(range(NV_MIN, NV_MAX + 1))
    V = np.array([[ky_vong(D, Du, s, ts, bp_q, bp_u, kb)["rong"] for s in muc] for D, Du in o])
    n, m = V.shape
    rang_buoc = [LinearConstraint(np.kron(np.eye(n), np.ones(m)), 1, 1)]   # mỗi ô đúng một mức
    if ngan_sach is not None:
        rang_buoc.append(LinearConstraint(np.tile(muc, n), 0, ngan_sach))
    kq = milp(-V.ravel(), constraints=rang_buoc, integrality=np.ones(n * m), bounds=Bounds(0, 1))
    x = kq.x.reshape(n, m).round().astype(int)
    return [muc[j] for j in x.argmax(axis=1)]


def nhu_cau_tuan(ma, hieu_chinh_trua=1.0):
    """Dự báo tuần 05/01–11/01/2026 của một cửa hàng (mô hình C, Chặng 3)."""
    DD = nap("03-du-doan.py")
    d = doc_ca()
    ls = d[d["ma_cua_hang"] == ma]
    goc = pd.Timestamp("2026-01-05")
    t = DD.du_bao_tuan(ls, goc, "C")
    t["ly_ud"] = DD.du_bao_tuan(ls, goc, "C", cot="ly_ud_dat")["du_bao"].values
    t["tai_quay"] = t["du_bao"] - t["ly_ud"]
    t.loc[t["ca"] == "Trưa", "tai_quay"] *= hieu_chinh_trua
    t["D"] = t["tai_quay"] + t["ly_ud"]
    return t


def tinh():
    d = doc_ca()
    ts = uoc_luong_duong_cong(d)
    gia = d.loc[d["ma_cua_hang"] == "CH03", "gia_tb_tai_quay_vnd"].iloc[0]
    bp_q, bp_u = bien_phi(gia)
    k3 = nap("03-du-doan.py").tinh()
    kb = k3["kich_ban"]

    # Nhu cầu tuần cần xếp ca. Ca Trưa được HIỆU CHỈNH: phần khách tại quầy bị đếm
    # thiếu (ước lượng DiD ở Chặng 2) được cộng trả lại, vì khi đủ
    # người thì những khách đó quay về.
    cd2 = nap("02-chan-doan.py").tinh()
    hc = 1 / (1 + cd2["kep_quay_pct"] / 100)
    tuan = nhu_cau_tuan("CH03", hc)
    o = list(zip(tuan["D"], tuan["ly_ud"]))

    # Lịch hiện hành sau khi mất người: 4/3/3/2 mọi ngày.
    hien = [{"Sáng": 4, "Trưa": 3, "Chiều": 3, "Tối": 2}[ca] for ca in tuan["ca"]]
    bu = [4 if ca == "Trưa" else s for ca, s in zip(tuan["ca"], hien)]   # tuyển bù 1 người ca Trưa
    diem = toi_uu(o, ts, bp_q, bp_u, [1.0])                              # tối ưu trên dự báo điểm
    kbo = toi_uu(o, ts, bp_q, bp_u, kb)                                   # tối ưu trên năm kịch bản
    l78 = toi_uu(o, ts, bp_q, bp_u, kb, 78)                               # một người nghỉ phép
    pa = {"Hiện hành": hien, "Tuyển bù ca Trưa": bu, "Tối ưu trên dự báo điểm": diem,
          "Tối ưu trên năm kịch bản": kbo, "Năm kịch bản, chỉ 78 ca": l78}
    # Mọi phương án đều được CHẤM trên năm kịch bản — tức là trên nhu cầu có dao động.
    kq = {ten: danh_gia_lich(o, l, ts, bp_q, bp_u, kb) for ten, l in pa.items()}

    # Bảng giá trị biên cho Thứ Hai 05/01: mỗi người thêm vào một ca đem lại bao
    # nhiêu số dư đảm phí? Đáng thêm khi giá trị biên vượt tiền lương 140.000 đồng.
    bien = []
    for (D, Du), ca in zip(o[:4], tuan["ca"][:4]):
        truoc = None
        for s in range(NV_MIN, NV_MAX):
            r = ky_vong(D, Du, s, ts, bp_q, bp_u, kb)
            bien.append({"ca": ca, "D": D, "s": s, "L": D / (s * GIO_CA), "h": r["h"], "sddp": r["sddp"],
                         "bien": None if truoc is None else r["sddp"] - truoc})
            truoc = r["sddp"]
    bien = pd.DataFrame(bien)

    tuan["hien"], tuan["diem"], tuan["kb"], tuan["ns78"] = hien, diem, kbo, l78
    return {"ts": ts, "bp_q": bp_q, "bp_u": bp_u, "hc": hc, "kb": kb, "tuan": tuan, "pa": pa,
            "kq": kq, "bien": bien}


if __name__ == "__main__":
    k = tinh()
    ts = k["ts"]
    print("Đường cong hủy – tải, ước lượng từ 8.688 ca của cả chuỗi năm 2025:")
    print(f"  h = 1/(1 + e^-({so(ts['alpha'], 3)} + {so(ts['beta'], 3)} × u/(1 − u)))")
    print("  Đối chiếu theo khoảng tải (ly/người/giờ):")
    for nhom, r in ts["doi_chieu"].iterrows():
        print(f"    {str(nhom):<10} {so(r.so_ca):>5} ca  quan sát {pt(r.quan_sat):>6}  mô hình {pt(r.mo_hinh):>6}")
    print(f"  Hệ số hiệu chỉnh khách tại quầy ca Trưa: × {so(k['hc'], 3)}")
    print("  Năm kịch bản nhu cầu (× dự báo): " + " ; ".join(so(x, 3) for x in k["kb"]))

    print("\nSo sánh phương án cho tuần 05/01–11/01/2026, CH03 (kỳ vọng trên năm kịch bản)")
    goc = k["kq"]["Hiện hành"]["rong"]
    for ten, r in k["kq"].items():
        print(f"  {ten:<26} {r['ca_nv']:>3} ca-người  SDĐP − lương {so(r['rong'] / 1e6, 2):>7} triệu"
              f"  ({'+' if r['rong'] >= goc else ''}{so((r['rong'] - goc) / 1e6, 2)})  ly hủy {so(r['ly_huy']):>4}")

    t = k["tuan"]
    for cot, nhan in (("diem", "trên dự báo điểm"), ("kb", "trên năm kịch bản"), ("ns78", "năm kịch bản, chỉ 78 ca")):
        print(f"\nLịch tối ưu {nhan} — số nhân viên mỗi ca")
        print(t.pivot_table(index="ngay", columns="ca", values=cot, sort=False)[CA].to_string())

    print("\nGiá trị biên của từng người thêm vào — Thứ Hai 05/01/2026 (đồng, kỳ vọng trên năm kịch bản)")
    for _, r in k["bien"].iterrows():
        bien = "" if pd.isna(r.bien) else f"  biên {so(r.bien):>9}  {'ĐÁNG' if r.bien > LUONG_CA else 'không đáng'}"
        print(f"  {r.ca:<6} D={so(r.D):>4}  {r.s} người  tải {so(r.L, 1):>5}  hủy {pt(100 * r.h):>6}"
              f"  SDĐP {so(r.sddp):>10}{bien}")
