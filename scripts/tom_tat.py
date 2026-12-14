"""In tóm tắt dashboard của bạn: chỉ số theo tầng, ngưỡng và nguồn, màu, luật, cổng.

Cách chạy:  python3 scripts/tom_tat.py        (Windows: py scripts/tom_tat.py)
            python3 scripts/tom_tat.py duong/dan/repo

Dùng khi soi lại bài với Chat Phản biện, và khi họp tuần 30 phút: chỉ số nào đổi màu, luật nào kích hoạt.
Script chỉ đọc, không sửa file.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _chung as C  # noqa: E402
from _chung import PY, bo_comment, truong  # noqa: E402


def doc(goc, khoa):
    try:
        return C.doc_text(C.duong(goc, khoa))
    except C.LoiFile as e:
        print(f"  ({e})")
        return ""


def cat(s, n):
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    goc = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else C.GOC
    print(f"Tóm tắt dashboard · {goc.name}/{C.THU_MUC}\n")

    model = bo_comment(doc(goc, "model"))
    g1 = truong(model, ["Loại", "Câu chốt"])
    print("TRẠM 1 · Mô hình")
    print(f"  Loại: {g1['Loại'] or '(chưa điền)'}")
    print(f"  Câu chốt: {cat(g1['Câu chốt'], 110) or '(chưa điền)'}")

    _cot, metrics = C.doc_csv(doc(goc, "metrics"))
    nguong = C.bang_nguong(doc(goc, "thresholds"))
    dash_text = doc(goc, "dashboard")
    mau = {d["id"].lower(): (C.mau_cua(d["mau"]) or ["—"])[0] for d in C.bang_chi_so_dashboard(dash_text)}
    hien = {d["id"].lower(): d["hien"] for d in C.bang_chi_so_dashboard(dash_text)}

    print("\nTRẠM 2–3 · Chỉ số, ngưỡng, màu")
    if not metrics:
        print("  (2-metrics.csv chưa có dòng chỉ số nào)")
    for tang, ten_tang in C.TANG.items():
        nhom = [h for h in metrics if h.get("tier", "").strip().lower() == tang]
        if not nhom:
            continue
        print(f"  {ten_tang.upper()}")
        for h in nhom:
            n = nguong.get(h["id"]) or next((v for k, v in nguong.items() if k.lower() == h["id"].lower()), None)
            nhan = "/".join(sorted(x for x in ("NGÀNH", "TỰ TÍNH", "TỰ ĐO")
                                   if n and C.khong_dau(x) in C.khong_dau(n["nguon"]))) or "—"
            print(f"    {h['id']:<5} {cat(h.get('name'), 40):<40} hiện {cat(hien.get(h['id'].lower(), '—'), 18):<18} "
                  f"{mau.get(h['id'].lower(), '—'):<5} nguồn {nhan}")
            print(f"          báo trước cho: {cat(h.get('predicts') or '—', 80)}")
    ai = [h["id"] for h in metrics if re.search(r"chi phi ai|tien ai|token|inference", C.khong_dau(
        " ".join((h.get("name", ""), h.get("definition", ""), h.get("formula", "")))))]
    print(f"  Chỉ số chi phí AI: {', '.join(ai) or '(chưa có)'}")

    print("\nTRẠM 4 · Luật")
    luat = C.cac_luat(doc(goc, "rules"))
    for r in luat:
        if not any(r[k] for k in ("neu", "thi")):
            continue
        print(f"  {'⏹' if r['ngung'] else ' '} Luật {r['so']}: NẾU {cat(r['neu'], 60)}")
        print(f"      THÌ {cat(r['thi'], 70)}")
        print(f"      KHÔNG THÌ {cat(r['khong_thi'], 64)}")
    if not any(r["neu"] for r in luat):
        print("  (chưa viết luật)")

    print("\nTRẠM 5 · Dashboard")
    g5 = truong(bo_comment(dash_text), ["ĐÈN BẬT TRƯỚC", "LUẬT CHẠY ĐẦU TIÊN", "KILL CRITERIA"])
    for k, v in g5.items():
        print(f"  {k}: {cat(v, 100) or '(chưa điền)'}")
    dem = {}
    for m in mau.values():
        dem[m] = dem.get(m, 0) + 1
    if dem:
        print("  Màu: " + " · ".join(f"{k} {v}" for k, v in dem.items()))

    print(f"\nKiểm hình thức trước khi nộp: {PY} scripts/kiem_nop_bai.py")


if __name__ == "__main__":
    main()
