"""Hàm dùng chung cho script Lab 27: đọc các file bài làm (.md, .csv) và lịch sử git bằng thư viện chuẩn.

Script chỉ đọc, không sửa file nào của bạn.
"""
import csv
import io
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
THU_MUC = "ngay-27"
PY = "py" if os.name == "nt" else "python3"

FILE = {
    "model": "1-model.md",
    "metrics": "2-metrics.csv",
    "thresholds": "3-thresholds.md",
    "rules": "4-rules.md",
    "dashboard": "5-dashboard.md",
    "ai_log": "AI_SUPPORT_LOG.md",
}

# Cột của tab metrics, theo đúng thứ tự trong đề. Hai cột cuối điền ở Trạm 3 và Trạm 4.
COT_METRICS = ["id", "tier", "name", "definition", "not_counted", "formula", "cadence", "owner", "predicts",
               "threshold", "red_action"]
TANG = {"leading": "báo sớm", "operating": "vận hành", "lagging": "kết quả"}
TANG_DASHBOARD = {"bao som": "leading", "van hanh": "operating", "ket qua": "lagging"}
LOAI_CUA_BAI = {"A": "B2C", "B": "B2B", "C": "B2B2C"}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


class LoiFile(Exception):
    """File không đọc được."""


# ---------------------------------------------------------------- chữ
def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def khong_dau(s):
    """Chữ thường, bỏ dấu tiếng Việt, gộp khoảng trắng: dùng để so khớp lỏng."""
    s = nfc(s).replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s.lower()).strip()


def bo_comment(text):
    return re.sub(r"<!--.*?-->", "", text or "", flags=re.S).strip()


def so_chu(text):
    return len(re.findall(r"\w+", text or ""))


def co_so(text):
    return bool(re.search(r"\d", text or ""))


NGAY_THANG = r"(?<!\d)(\d{1,2}/\d{1,2}(/\d{2,4})?|\d{4}-\d{2}-\d{2})(?!\d)"


def co_ngay(text):
    """Có ngày dạng 14/12/2026, 14/12 hoặc 2026-12-14."""
    return bool(re.search(NGAY_THANG, text or ""))


# ---------------------------------------------------------------- đọc file
def doc_text(p):
    p = Path(p)
    if not p.exists():
        raise LoiFile(f"Không thấy {p.name}")
    du_lieu = p.read_bytes()
    try:
        if du_lieu[:2] in (b"\xff\xfe", b"\xfe\xff"):
            text = du_lieu.decode("utf-16")
        else:
            text = du_lieu.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise LoiFile(f"{p.name} không lưu dạng UTF-8. Excel: Save As → 'CSV UTF-8 (Comma delimited)'; "
                      "Google Sheets xuất CSV là UTF-8 sẵn.")
    return nfc(text)


def duong(goc, khoa):
    return Path(goc) / THU_MUC / FILE[khoa]


def doc_csv(text):
    """(danh sách cột đã chuẩn hoá, các dòng dạng dict). Nhận dấu phân cách , ; hoặc tab."""
    text = nfc(text).lstrip("﻿")
    dong_dau = next((d for d in text.splitlines() if d.strip()), "")
    if not dong_dau:
        return [], []
    sep = max([",", ";", "\t"], key=dong_dau.count)
    hang = [h for h in csv.reader(io.StringIO(text), delimiter=sep) if any(o.strip() for o in h)]
    if not hang:
        return [], []
    cot = [re.sub(r"[\s\-]+", "_", khong_dau(c)) for c in hang[0]]
    ket = []
    for h in hang[1:]:
        ket.append({cot[i]: nfc(h[i]).strip() if i < len(h) else "" for i in range(len(cot))})
    return cot, ket


# ---------------------------------------------------------------- markdown
def muc(text, mau):
    """Nội dung dưới tiêu đề đầu tiên khớp mẫu (regex, không phân biệt hoa thường), tới tiêu đề cùng cấp kế tiếp."""
    dong = (text or "").splitlines()
    for i, d in enumerate(dong):
        m = re.match(r"^(#{1,6})\s+(.*)$", d)
        if m and re.search(mau, m.group(2).strip(), flags=re.I):
            cap = len(m.group(1))
            ket = []
            for d2 in dong[i + 1:]:
                m2 = re.match(r"^(#{1,6})\s", d2)
                if m2 and len(m2.group(1)) <= cap:
                    break
                ket.append(d2)
            return "\n".join(ket)
    return None


def cac_muc(text, mau):
    """[(tiêu đề, nội dung)] cho mọi tiêu đề khớp mẫu."""
    dong = (text or "").splitlines()
    ket = []
    for i, d in enumerate(dong):
        m = re.match(r"^(#{1,6})\s+(.*)$", d)
        if m and re.search(mau, m.group(2).strip(), flags=re.I):
            cap = len(m.group(1))
            than = []
            for d2 in dong[i + 1:]:
                m2 = re.match(r"^(#{1,6})\s", d2)
                if m2 and len(m2.group(1)) <= cap:
                    break
                than.append(d2)
            ket.append((m.group(2).strip(), "\n".join(than)))
    return ket


def cac_bang(text):
    """Các bảng markdown; mỗi bảng là danh sách dòng (danh sách ô đã bỏ comment). Dòng đầu là tiêu đề."""
    bangs, cur = [], []
    for d in (text or "").splitlines():
        s = d.strip()
        if s.startswith("|"):
            if set(s) <= set("|-: "):
                continue
            cur.append([bo_comment(o).strip() for o in s.strip().strip("|").split("|")])
        elif cur:
            bangs.append(cur)
            cur = []
    if cur:
        bangs.append(cur)
    return bangs


def bang_co_cot(text, *ten_cot):
    """Bảng đầu tiên có đủ các cột (so khớp không dấu, theo đầu chữ): (chỉ số cột, các dòng dữ liệu)."""
    for b in cac_bang(text):
        tieu_de = [khong_dau(o) for o in b[0]]
        vi_tri = {}
        for ten in ten_cot:
            k = khong_dau(ten)
            vi_tri[ten] = next((i for i, o in enumerate(tieu_de) if o.startswith(k)), None)
        if all(v is not None for v in vi_tri.values()):
            hang = [h + [""] * (len(b[0]) - len(h)) for h in b[1:]]
            return vi_tri, hang
    return None, []


def truong(text, nhan):
    """{nhãn: giá trị} cho các dòng '- Nhãn: giá trị' (bỏ comment). Thiếu dòng thì giá trị là ''."""
    ket = {}
    for n in nhan:
        m = re.search(rf"^\s*[-*]\s*\**{re.escape(n)}\**\s*:\**(.*)$", text or "", flags=re.M | re.I)
        ket[n] = bo_comment(m.group(1)).strip().strip("*").strip() if m else ""
    return ket


def ids_trong(text, ids):
    """Các id chỉ số xuất hiện như một từ riêng trong text (không phân biệt hoa thường)."""
    ket = []
    for i in ids:
        if i and re.search(rf"(?<![\w]){re.escape(i)}(?![\w])", text or "", flags=re.I):
            ket.append(i)
    return ket


MAU = {"XANH": "XANH", "VÀNG": "VÀNG", "ĐỎ": "ĐỎ", "XÁM": "XÁM", "🟢": "XANH", "🟡": "VÀNG", "🔴": "ĐỎ", "⚪": "XÁM"}


def mau_cua(text):
    """Các màu ghi trong ô: chữ HOA XANH / VÀNG / ĐỎ / XÁM, hoặc 🟢 🟡 🔴 ⚪."""
    t = nfc(text or "")
    ket = []
    for k, v in MAU.items():
        if (k in t if not k.isalpha() else re.search(rf"(?<!\w){k}(?!\w)", t)) and v not in ket:
            ket.append(v)
    return ket


# ---------------------------------------------------------------- đọc từng file bài làm
def bang_nguong(text):
    """{id: {xanh, vang, do, nguon, ly_do, ten}} từ 3-thresholds.md."""
    cot = (("id", "id"), ("ten", "chi so"), ("xanh", "xanh"), ("vang", "vang"), ("do", "do"), ("nguon", "nguon"),
           ("ly_do", "ly do"))
    vt, hang = bang_co_cot(bo_comment_giu_bang(text), *(c for _k, c in cot))
    if vt is None:
        return {}
    ket = {}
    for h in hang:
        i = h[vt["id"]].strip()
        if i:
            ket[i] = {k: h[vt[c]].strip() for k, c in cot}
    return ket


def bo_comment_giu_bang(text):
    """Bỏ comment nhiều dòng, giữ nguyên các dòng bảng."""
    return re.sub(r"<!--.*?-->", "", text or "", flags=re.S)


def nguong_da_dien(text, toi_thieu=6):
    """3-thresholds.md đã có ngưỡng cho ít nhất `toi_thieu` chỉ số (đủ ô xanh, vàng, đỏ)."""
    b = bang_nguong(text)
    return sum(1 for v in b.values() if v["xanh"] and v["vang"] and v["do"]) >= toi_thieu


def bang_chi_so_dashboard(text):
    """Các dòng bảng chỉ số của 5-dashboard.md: [{tang, id, ten, hien, nguong, nguon, bao_truoc, mau}]."""
    phan = muc(bo_comment_giu_bang(text), r"^chỉ số\s*$")
    if phan is None:
        return []
    vt, hang = bang_co_cot(phan, "tang", "id", "chi so", "hien", "xanh", "nguon", "bao truoc", "mau")
    if vt is None:
        return []
    ket = []
    for h in hang:
        if not h[vt["id"]].strip():
            continue
        ket.append({"tang": h[vt["tang"]], "id": h[vt["id"]].strip(), "ten": h[vt["chi so"]],
                    "hien": h[vt["hien"]], "nguong": h[vt["xanh"]], "nguon": h[vt["nguon"]],
                    "bao_truoc": h[vt["bao truoc"]], "mau": h[vt["mau"]]})
    return ket


def da_to_mau(text):
    """5-dashboard.md đã có màu ở bảng chỉ số hoặc dòng đèn bật trước."""
    if any(mau_cua(d["mau"]) for d in bang_chi_so_dashboard(text)):
        return True
    den = truong(bo_comment(text), ["ĐÈN BẬT TRƯỚC"])["ĐÈN BẬT TRƯỚC"]
    return bool(mau_cua(den))


def cac_luat(text):
    """[{so, tieu_de, ngung, neu, trong, va, thi, khong_thi}] từ 4-rules.md."""
    ket = []
    for tieu_de, than in cac_muc(bo_comment_giu_bang(text), r"^luật\s*\d+"):
        so = int(re.search(r"\d+", tieu_de).group(0))
        tieu_de = bo_comment(tieu_de)
        r = {"so": so, "tieu_de": tieu_de, "ngung": "⏹" in tieu_de, "neu": "", "trong": "", "va": "", "thi": "",
             "khong_thi": ""}
        for d in than.splitlines():
            m = re.match(r"^\s*[-*]\s*\**(KHÔNG THÌ|NẾU|TRONG|TRÊN|VÀ|THÌ)\**\s*:(.*)$", nfc(d), flags=re.I)
            if m:
                khoa = {"không thì": "khong_thi", "nếu": "neu", "trong": "trong", "trên": "trong", "và": "va",
                        "thì": "thi"}[m.group(1).lower()]
                r[khoa] = bo_comment(m.group(2)).strip()
        ket.append(r)
    return ket


# ---------------------------------------------------------------- git
def git(goc, *args):
    """stdout của lệnh git, hoặc None nếu không chạy được."""
    try:
        r = subprocess.run(["git", "-C", str(goc), *args], capture_output=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0:
        return None
    return r.stdout.decode("utf-8", errors="replace")


def la_repo_git(goc):
    return git(goc, "rev-parse", "--is-inside-work-tree") is not None


def lich_su(goc, duong_tuong_doi):
    """Các commit có sửa file, cũ nhất trước."""
    out = git(goc, "log", "--format=%H", "--reverse", "--", duong_tuong_doi)
    return out.split() if out else []


def noi_dung_tai(goc, h, duong_tuong_doi):
    out = git(goc, "show", f"{h}:{duong_tuong_doi}")
    return nfc(out) if out is not None else None


def la_to_tien(goc, a, b):
    """a là a == b hoặc commit tổ tiên của b."""
    try:
        r = subprocess.run(["git", "-C", str(goc), "merge-base", "--is-ancestor", a, b], capture_output=True,
                           timeout=20)
    except (OSError, subprocess.SubprocessError):
        return False
    return r.returncode == 0
