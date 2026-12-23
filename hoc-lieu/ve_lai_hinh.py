#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vẽ lại các hình ví dụ của sách từ tệp Du-lieu-vi-du-Chuong-N.xlsx.

Cách dùng (cần pandas, openpyxl, matplotlib):
    python ve_lai_hinh.py chuong-04/du-lieu-vi-du/Du-lieu-vi-du-Chuong-4.xlsx
Hình được lưu thành PNG cạnh tệp Excel. Hình vẽ ở đây là bản tối giản để kiểm tra
số liệu và để sửa thử; hình trong sách có thêm chú thích và màu theo bộ nhận diện.
Trang tính gồm nhiều khối số (bảng điều khiển) hoặc là bảng thì không vẽ.
"""
import os, sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def doc(f, ten):
    """Đọc trang tính: tiêu đề cột ở dòng 5, bỏ các dòng tổng kết bên dưới."""
    df = pd.read_excel(f, sheet_name=ten, header=4)
    dau = df.columns[0]
    trong = df[dau].isna()
    if trong.any():
        df = df.loc[:trong.idxmax() - 1] if trong.idxmax() > 0 else df
    return df


def duong(df, x=None, cot=None):
    x = x or df.columns[0]; cot = cot or [c for c in df.columns if c != x]
    fig, ax = plt.subplots(figsize=(8, 4))
    for c in cot: ax.plot(df[x], pd.to_numeric(df[c], errors="coerce"), marker="o", ms=3, label=c)
    ax.legend(fontsize=8); ax.set_xlabel(x); return fig


def cot(df, x=None, y=None, ngang=False):
    x = x or df.columns[0]; y = y or df.columns[1]
    fig, ax = plt.subplots(figsize=(7, 4))
    (ax.barh if ngang else ax.bar)(df[x].astype(str), df[y]); ax.set_title(y, fontsize=10); return fig


def tan_xa(df, x, y, nhom=None):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    if nhom:
        for g, d in df.groupby(nhom): ax.scatter(d[x], d[y], s=14, label=g)
        ax.legend(fontsize=8)
    else:
        ax.scatter(df[x], df[y], s=14)
    ax.set_xlabel(x); ax.set_ylabel(y); return fig


def to_chuc(df, cot_, bins=30):
    fig, ax = plt.subplots(figsize=(7, 4))
    for c in cot_: ax.hist(pd.to_numeric(df[c], errors="coerce").dropna(), bins=bins, alpha=0.6, label=c)
    ax.legend(fontsize=8); return fig


def nhiet(df):
    fig, ax = plt.subplots(figsize=(8, 6))
    m = df.set_index(df.columns[0]).apply(pd.to_numeric, errors="coerce")
    v = m.values; lo, hi = pd.DataFrame(v).min().min(), pd.DataFrame(v).max().max()
    if lo < 0:
        im = ax.imshow(v, cmap="RdBu", aspect="auto", vmin=-max(-lo, hi), vmax=max(-lo, hi))
    else:
        im = ax.imshow(v, cmap="Blues", aspect="auto", vmin=lo, vmax=hi)
    ax.set_yticks(range(len(m))); ax.set_yticklabels(m.index, fontsize=8)
    ax.set_xticks(range(m.shape[1])); ax.set_xticklabels(m.columns, fontsize=8); fig.colorbar(im); return fig


def c(i): return lambda df: df.columns[i]


VE = {
    "H4 Dong xu": lambda d: to_chuc(d, [d.columns[1], d.columns[2]], bins=25),
    "H8 Walmart": lambda d: duong(d),
    "H3 Gia nha": lambda d: cot(d, ngang=True),
    "H8 Phan phoi mau": lambda d: to_chuc(d, [d.columns[1], d.columns[2]]),
    "H11 Tuong quan": lambda d: tan_xa(d, d.columns[3], d.columns[4]),
    "H4 Dao sau BI": lambda d: cot(d, d.columns[1], d.columns[2], ngang=True),
    "H6 Khuyen mai": lambda d: duong(d, d.columns[0], [d.columns[4], d.columns[5]]),
    "H7 Hai mo hinh cau": lambda d: duong(d),
    "H5 Muc du lieu": lambda d: cot(d),
    "H8 Ban do nhiet": nhiet,
    "H4 Phan cum": lambda d: tan_xa(d, d.columns[1], d.columns[2], d.columns[3]),
    "H7 kNN": lambda d: duong(d),
    "H8 ROC Optiva": lambda d: duong(d, d.columns[1], [d.columns[2]]),
    "H9 Hieu chuan": lambda d: duong(d),
    "H13 Armand": lambda d: tan_xa(d, d.columns[1], d.columns[2]),
    "H15 Xang nhay muc": lambda d: duong(d, d.columns[0], [d.columns[1]]),
    "H16 Bien gia mua vu": lambda d: duong(d, d.columns[0], [d.columns[2]]),
    "H3 Nowlin": lambda d: duong(d),
    "H4 Sanotronics": lambda d: to_chuc(d, [d.columns[4]], bins=40),
    "H5 Walton": lambda d: duong(d, d.columns[0], [d.columns[2]]),
    "H9 PDC do nhay": lambda d: duong(d),
    "H11 PDC huu dung": lambda d: duong(d),
    "H15 PC Tech gia bong": lambda d: duong(d),
    "H3 Nam san pham": lambda d: duong(d),
    "H6 Tron va thanh": lambda d: cot(d, ngang=True),
    "H7 Amazon": lambda d: duong(d),
    "H15 Bieu do hop": lambda d: cot(d, ngang=True),
    "H16 Sparkline": lambda d: duong(d.set_index(d.columns[0]).T.reset_index()),
    "H6 Doan he": nhiet,
}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    f = sys.argv[1]; thu_muc = os.path.dirname(os.path.abspath(f))
    for ten in pd.ExcelFile(f).sheet_names:
        if ten not in VE: continue
        fig = VE[ten](doc(f, ten))
        tieu = pd.read_excel(f, sheet_name=ten, header=None, nrows=1).iloc[0, 0]
        fig.suptitle(str(tieu)[:90], fontsize=9); fig.tight_layout()
        ra = os.path.join(thu_muc, ten.replace(" ", "_") + ".png"); fig.savefig(ra, dpi=120); plt.close(fig)
        print("Đã vẽ", ra)
