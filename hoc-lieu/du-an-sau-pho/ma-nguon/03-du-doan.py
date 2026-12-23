#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""03-du-doan.py — Chặng 3: Phân tích dự đoán (tài liệu Dự án vận dụng Sáu Phố, mục "Chặng 3 – Dự đoán").

    python 03-du-doan.py

Câu hỏi của chặng: tuần tới mỗi ca của CH03 sẽ có bao nhiêu ly nhu cầu? Con số
này là đầu vào cho bài toán xếp ca ở Chặng 4.

Cách đánh giá: DỰ BÁO CUỘN THEO TUẦN. Mỗi sáng Thứ Hai, chỉ dùng dữ liệu tới hết
Chủ nhật hôm trước để dự báo bảy ngày tới — đúng như khi dùng thật. Không bao giờ
dùng dữ liệu của tuần đang dự báo. Giai đoạn kiểm tra: 17 tuần từ 01/9 đến 28/12/2025.

Ba mô hình, từ thô đến tinh:
  A – Tuần trước:        lấy đúng số của cùng thứ, cùng ca tuần trước.
  B – TB 4 tuần cùng thứ: trung bình bốn Thứ Hai (Thứ Ba…) gần nhất, cùng ca.
  C – TB 8 tuần theo loại ngày: gộp năm ngày thường làm một nhóm, Thứ Bảy một
      nhóm, Chủ nhật một nhóm; lấy trung bình 8 tuần gần nhất của nhóm, cùng ca.
"""
import numpy as np
import pandas as pd

from chung import CA, doc_ca, pt, so

MO_HINH = {"A": "Tuần trước", "B": "TB 4 tuần cùng thứ", "C": "TB 8 tuần theo loại ngày"}
KIEM_TU, KIEM_DEN = pd.Timestamp("2025-09-01"), pd.Timestamp("2025-12-28")


def du_bao_tuan(lich_su, goc, mo_hinh, cot="ly_nhu_cau", tu_ngay=None):
    """Dự báo 7 ngày × 4 ca bắt đầu từ ngày gốc (Thứ Hai), chỉ dùng dữ liệu trước ngày gốc.

    lich_su: bảng ca của MỘT cửa hàng. tu_ngay: bỏ dữ liệu trước mốc này (Chặng 5 dùng).
    """
    h = lich_su[lich_su["ngay"] < goc]
    if tu_ngay is not None:
        h = h[h["ngay"] >= tu_ngay]
    bang = h.pivot_table(index="ngay", columns="ca", values=cot, observed=False)
    ra = []
    for i in range(7):
        ngay = goc + pd.Timedelta(days=i)
        dow = ngay.dayofweek
        loai = "Thứ Bảy" if dow == 5 else ("Chủ nhật" if dow == 6 else "Ngày thường")
        for ca in CA:
            if mo_hinh == "A":
                v = bang[ca].get(ngay - pd.Timedelta(days=7), np.nan)
            elif mo_hinh == "B":
                v = bang[ca].reindex([ngay - pd.Timedelta(days=7 * k) for k in range(1, 5)]).mean()
            else:
                cs = h[(h["ngay"] >= goc - pd.Timedelta(days=56)) & (h["ca"] == ca) & (h["loai_ngay"] == loai)]
                v = cs[cot].mean()
            ra.append({"ngay": ngay, "ca": ca, "loai_ngay": loai, "du_bao": v})
    return pd.DataFrame(ra)


def danh_gia(d, ma, mo_hinh, cot="ly_nhu_cau"):
    """Chạy dự báo cuộn trên giai đoạn kiểm tra, ghép với thực tế."""
    ls = d[d["ma_cua_hang"] == ma]
    goc_list = pd.date_range(KIEM_TU, KIEM_DEN, freq="W-MON")
    fc = pd.concat([du_bao_tuan(ls, g, mo_hinh, cot) for g in goc_list])
    fc["ca"] = fc["ca"].astype(str)
    tt = ls[["ngay", "ca", cot]].assign(ca=lambda x: x["ca"].astype(str))
    return fc.merge(tt, on=["ngay", "ca"]).rename(columns={cot: "thuc_te"})


def mape(df):
    return 100 * (np.abs(df["thuc_te"] - df["du_bao"]) / df["thuc_te"]).mean()


def tinh():
    d = doc_ca()
    kq = {m: danh_gia(d, "CH03", m) for m in MO_HINH}
    bang = pd.DataFrame({m: {**{ca: mape(kq[m][kq[m]["ca"] == ca]) for ca in CA}, "Cả bốn ca": mape(kq[m])}
                         for m in MO_HINH})

    # Khoảng dự báo 80% của mô hình C: phân vị 10 và 90 của tỷ số thực tế/dự báo.
    c = kq["C"]
    ty_so = c["thuc_te"] / c["du_bao"]
    p10, p90 = np.percentile(ty_so, [10, 90])
    # Năm kịch bản nhu cầu cho Chặng 4: phân vị 10, 30, 50, 70, 90 của cùng tỷ số,
    # mỗi kịch bản đại diện cho 1/5 số tuần — đủ để mô hình quyết định "thấy" được
    # những ngày đông hơn dự báo thay vì chỉ thấy con số trung bình.
    kich_ban = np.percentile(ty_so, [10, 30, 50, 70, 90])

    # Cạm bẫy nhu cầu bị kiểm duyệt: cùng mô hình C, đổi biến mục tiêu từ
    # "ly nhu cầu" (kể cả đơn bị hủy) sang "ly bán được".
    ban = danh_gia(d, "CH03", "C", cot="ly_ban")
    lech = {}
    for ca in CA:
        a = c[c["ca"] == ca]["du_bao"].mean()
        b = ban[ban["ca"] == ca]["du_bao"].mean()
        lech[ca] = 100 * (b / a - 1)

    # Năm ngày thường có thật sự giống nhau không? (cơ sở để mô hình C gộp chúng)
    c3 = d[(d["ma_cua_hang"] == "CH03") & (d["loai_ngay"] == "Ngày thường") & (d["ngay"] < "2025-07-01")]
    theo_thu = c3.groupby(c3["ngay"].dt.dayofweek)["ly_nhu_cau"].mean()
    chenh_thu = 100 * (theo_thu.max() / theo_thu.min() - 1)

    # Dự báo cho tuần cần xếp ca: 05/01–11/01/2026, gốc là Thứ Hai 05/01.
    goc = pd.Timestamp("2026-01-05")
    ls = d[d["ma_cua_hang"] == "CH03"]
    tuan = du_bao_tuan(ls, goc, "C")
    tuan_ud = du_bao_tuan(ls, goc, "C", cot="ly_ud_dat")
    tuan["ly_ud"] = tuan_ud["du_bao"].values
    return {"kq": kq, "bang": bang, "p10": p10, "p90": p90, "kich_ban": kich_ban, "lech_ban": lech,
            "chenh_thu": chenh_thu, "tuan": tuan, "so_tuan": len(pd.date_range(KIEM_TU, KIEM_DEN, freq="W-MON"))}


if __name__ == "__main__":
    k = tinh()
    print(f"MAPE (%) của dự báo cuộn theo tuần, CH03, {k['so_tuan']} tuần từ 01/9 đến 28/12/2025")
    print(f"{'':<11}" + "".join(f"{MO_HINH[m]:>26}" for m in MO_HINH))
    for dong, r in k["bang"].iterrows():
        print(f"{dong:<11}" + "".join(f"{pt(r[m]):>26}" for m in MO_HINH))
    print(f"\nKhoảng dự báo 80% của mô hình C: thực tế nằm trong [{so(k['p10'], 2)} ; {so(k['p90'], 2)}] × dự báo")
    print("Năm kịch bản (phân vị 10/30/50/70/90): " + " ; ".join(so(x, 3) for x in k["kich_ban"]))
    print(f"Chênh lệch giữa các ngày thường (nửa đầu năm): ngày cao nhất hơn ngày thấp nhất {pt(k['chenh_thu'])}")
    print("\nNếu dự báo 'ly bán được' thay vì 'ly nhu cầu' (mô hình C), dự báo thấp hơn:")
    for ca, v in k["lech_ban"].items():
        print(f"  {ca:<6} {pt(v)}")
    print("\nDự báo nhu cầu tuần 05/01–11/01/2026, CH03 (ly mỗi ca, mô hình C)")
    t = k["tuan"].pivot_table(index="ngay", columns="ca", values="du_bao", sort=False)[CA]
    print(t.round(0).to_string())
