"""Tự kiểm HÌNH THỨC bài Lab 27 trước khi nộp.

Cách chạy:  python3 scripts/kiem_nop_bai.py        (Windows: py scripts/kiem_nop_bai.py)
TA kiểm repo của học viên bằng bản script của repo đề:
            python3 scripts/kiem_nop_bai.py duong/dan/repo-hoc-vien

✗ = lỗi phải sửa · ! = dấu hiệu dễ mất điểm, đọc lại rồi tự quyết · ✓ = phần đó đã điền đủ.
✓ không có nghĩa là đúng hay đạt điểm: script không biết lập luận của bạn có đứng được không.
Bài chấm LÝ DO. Phần đó bạn tự soi theo RUBRIC.md và coach chấm.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _chung as C  # noqa: E402
from _chung import (PY, THU_MUC, bo_comment, co_ngay, co_so, khong_dau, mau_cua, nfc, so_chu,  # noqa: E402
                    truong)

GOC = C.GOC
loi, canh_bao = [], []


def X(msg):
    loi.append(msg)
    print(f"  ✗ {msg}")


def W(msg):
    canh_bao.append(msg)
    print(f"  ! {msg}")


def OK(msg):
    print(f"  ✓ {msg}")


def doc(khoa):
    """Nội dung file bài làm, hoặc None (đã báo lỗi)."""
    try:
        return C.doc_text(C.duong(GOC, khoa))
    except C.LoiFile as e:
        X(f"{e} ({THU_MUC}/{C.FILE[khoa]}). Lấy lại khung từ repo lớp.")
        return None


def liet_ke(xs, toi_da=6):
    xs = list(xs)
    return ", ".join(xs[:toi_da]) + (" …" if len(xs) > toi_da else "")


# ---------------------------------------------------------------- README
def kiem_readme():
    print("README · thông tin người nộp, 3 dòng trả lời sếp")
    try:
        text = C.doc_text(GOC / "README.md")
    except C.LoiFile as e:
        X(str(e))
        return {}
    m1 = C.muc(text, r"^1\.\s*Thông tin người nộp")
    if m1 is None:
        X("README không còn mục '## 1. Thông tin người nộp'. Lấy lại từ repo lớp.")
        return {}
    g = truong(m1, ["Họ và tên", "Mã học viên", "Lớp", "Bài đã chọn"])
    thieu = [k for k, v in g.items() if not v]
    bai = None
    if g["Bài đã chọn"]:
        m = re.match(r"(bai\s*)?([abcd])(?![a-z0-9])", khong_dau(g["Bài đã chọn"]))
        if m:
            bai = m.group(2).upper()
        else:
            X("README: 'Bài đã chọn' phải mở đầu bằng A, B, C hoặc D (ví dụ 'A · Keeply')")
    if thieu:
        X("README mục 1 còn trống: " + ", ".join(thieu))
    elif bai:
        OK(f"README mục 1 đủ 4 dòng · bài {bai}")
    m2 = C.muc(text, r"^2\.\s*Trả lời sếp")
    sep = truong(m2 or "", ["Đèn bật trước", "Luật chạy đầu tiên", "Tôi sẽ KHÔNG"])
    if m2 is None:
        X("README không còn mục '## 2. Trả lời sếp'. Lấy lại từ repo lớp.")
    else:
        ngan = [k for k, v in sep.items() if so_chu(v) < 4]
        if ngan:
            X("README mục 2 (3 dòng trả lời sếp) còn trống hoặc quá ngắn: " + ", ".join(ngan))
        else:
            OK("README mục 2 có đủ 3 dòng trả lời sếp")
            if not mau_cua(sep["Đèn bật trước"]):
                W("README: dòng 'Đèn bật trước' chưa nói đèn đang màu gì (XANH / VÀNG / ĐỎ / XÁM)")
            if not re.search(r"luật\s*\d", nfc(sep["Luật chạy đầu tiên"]).lower()):
                W("README: dòng 'Luật chạy đầu tiên' chưa ghi số luật (ví dụ 'Luật 2')")
    return {"bai": bai, "sep": sep}


# ---------------------------------------------------------------- Trạm 1
TRANG_THAI = {"do duoc hom nay": "đo được", "chua do duoc": "chưa đo được", "chua biet cach do": "chưa biết"}


def kiem_tram1(bai):
    print(f"\nTrạm 1 · {THU_MUC}/1-model.md")
    text = doc("model")
    if text is None:
        return None
    t = bo_comment(text)
    g = truong(t, ["Ai trả tiền", "Ai dùng", "Chạm người dùng cuối", "Loại", "Câu chốt"])
    ba_cau = [k for k in ("Ai trả tiền", "Ai dùng", "Chạm người dùng cuối") if so_chu(g[k]) < 2]
    if ba_cau:
        X("Ba câu hỏi còn trống: " + ", ".join(ba_cau))
    loai = sorted(set(re.findall(r"(?<![\w])(B2B2C|B2B|B2C)(?![\w])", g["Loại"].upper())))
    if not loai:
        X("'Loại' phải là một trong B2C, B2B, B2B2C")
        loai = None
    elif len(loai) > 1:
        X(f"'Loại' chỉ chọn một, đang ghi: {', '.join(loai)}")
        loai = None
    else:
        loai = loai[0]
    cau = g["Câu chốt"]
    if so_chu(cau) < 12 or not re.search(r"(?<!\w)vì(?!\w)", nfc(cau).lower()):
        X("Câu chốt loại cần một câu đủ ý có 'vì': tiền đến từ đâu, ai dùng, chạm người dùng cuối qua đâu")
    elif not ba_cau and loai:
        OK(f"Câu chốt loại: {loai}")
    if loai and bai in C.LOAI_CUA_BAI and C.LOAI_CUA_BAI[bai] != loai:
        W(f"Bài {bai} mà chốt {loai}. Được, nếu câu chốt trả lời đủ: ai trả tiền, ai dùng, "
          "có chạm người dùng cuối không. Đọc lại phần 'Tránh' ở docs/03.")
    phan = C.muc(text, r"^Bộ chỉ số")
    vt, hang = C.bang_co_cot(phan or "", "chi so", "trang thai")
    hang = [h for h in hang if h[vt["chi so"]]] if vt else []
    if not hang:
        X("Bảng 'Bộ chỉ số' chưa có dòng nào. Chép mọi chỉ số trong slide bộ chỉ số của deck Day 27 cho đúng loại.")
        return loai
    sai, thieu_cot3, dem = [], [], {}
    for h in hang:
        tt = khong_dau(h[vt["trang thai"]])
        nhan = next((v for k, v in TRANG_THAI.items() if tt.startswith(k)), None)
        if not nhan:
            sai.append(h[vt["chi so"]][:30])
        else:
            dem[nhan] = dem.get(nhan, 0) + 1
        if len(h) < 3 or not h[2]:
            thieu_cot3.append(h[vt["chi so"]][:30])
    if sai:
        X("Trạng thái phải là 'Đo được hôm nay' / 'Chưa đo được, làm được trong 2 tuần' / 'Chưa biết cách đo': "
          + liet_ke(sai))
    if thieu_cot3:
        X("Cột 'Số nằm ở đâu / cần gì' còn trống: " + liet_ke(thieu_cot3))
    if len(hang) < 5:
        W(f"Bảng bộ chỉ số mới có {len(hang)} dòng. Đã chép đủ mọi chỉ số trong slide của deck chưa?")
    if dem and set(dem) == {"đo được"}:
        W("Mọi chỉ số đều 'đo được hôm nay'? Ô chưa đo được phải ghi thật, không giấu.")
    if not (sai or thieu_cot3):
        OK(f"Bảng bộ chỉ số: {len(hang)} chỉ số · " + " · ".join(f"{k} {v}" for k, v in dem.items()))
    return loai


# ---------------------------------------------------------------- Trạm 2
CHI_PHI_AI = r"chi phi (ai|suy luan|mo hinh|token|goi ai|goi mo hinh)|tien (ai|token)|ai cost|inference|token"


def kiem_tram2():
    print(f"\nTrạm 2 · {THU_MUC}/2-metrics.csv")
    try:
        text = C.doc_text(C.duong(GOC, "metrics"))
    except C.LoiFile as e:
        X(str(e))
        return []
    cot, hang = C.doc_csv(text)
    thieu_cot = [c for c in C.COT_METRICS if c not in cot]
    if thieu_cot:
        X(f"Thiếu cột: {', '.join(thieu_cot)}. Dòng đầu file phải đúng: {','.join(C.COT_METRICS)}")
        if any(c in thieu_cot for c in ("id", "tier", "name")):
            return []
    if not hang:
        X("Chưa có dòng chỉ số nào. Điền tab 'metrics' rồi xuất CSV (docs/04).")
        return []
    n = len(hang)
    if not 6 <= n <= 8:
        X(f"Cần 6–8 chỉ số, đang có {n}")
    ids = [h.get("id", "") for h in hang]
    if any(not i for i in ids) or len(set(i.lower() for i in ids)) != len(ids):
        X("Cột id phải có giá trị và không trùng nhau")
    tier_sai = [f"{h.get('id')}='{h.get('tier')}'" for h in hang
                if h.get("tier", "").strip().lower() not in C.TANG]
    if tier_sai:
        X("Cột tier chỉ nhận leading / operating / lagging: " + liet_ke(tier_sai))
    dem = {t: sum(1 for h in hang if h.get("tier", "").strip().lower() == t) for t in C.TANG}
    if dem["leading"] < 2:
        X(f"Cần ít nhất 2 chỉ số báo sớm (leading), đang có {dem['leading']}")
    elif dem["leading"] > 3:
        W(f"{dem['leading']} chỉ số báo sớm: bảng lái được thường có 2–3")
    if dem["lagging"] > 3:
        X(f"Tối đa 3 chỉ số kết quả (lagging), đang có {dem['lagging']}")
    if dem["lagging"] * 2 > n:
        X("Quá nửa là chỉ số kết quả: bạn đang lái bằng gương chiếu hậu")
    if not 3 <= dem["operating"] <= 4:
        W(f"{dem['operating']} chỉ số vận hành: bảng lái được thường có 3–4")
    bat_buoc = ["id", "tier", "name", "definition", "not_counted", "formula", "cadence", "owner"]
    trong = []
    for h in hang:
        for c in bat_buoc:
            if c in cot and not h.get(c):
                trong.append(f"{h.get('id') or '?'}.{c}")
        if h.get("tier", "").lower() != "lagging" and "predicts" in cot and not h.get("predicts"):
            trong.append(f"{h.get('id') or '?'}.predicts")
    if trong:
        X("Thẻ đèn còn ô trống: " + liet_ke(trong, 10) + ". Chỉ số báo sớm, vận hành không viết được predicts "
          "thì bỏ ra hoặc chuyển xuống tầng kết quả.")
    sau = [f"{h.get('id')}.{c}" for h in hang for c in ("threshold", "red_action") if c in cot and not h.get(c)]
    if sau:
        X("Chưa điền 2 cột cuối của thẻ đèn (threshold ở Trạm 3, red_action ở Trạm 4): " + liet_ke(sau, 8))
    for h in hang:
        if h.get("tier", "").lower() != "leading" or not h.get("predicts"):
            continue
        p = h["predicts"]
        if not re.search(r"\d+\s*(-|–)?\s*\d*\s*(ngay|tuan|thang|day|week|month)", khong_dau(p)):
            W(f"{h['id']}: predicts chưa nói trễ bao lâu (ví dụ 'G1 · trễ 4–8 tuần')")
        if not [i for i in C.ids_trong(p, ids) if i.lower() != h["id"].lower()]:
            W(f"{h['id']}: predicts chưa ghi id chỉ số ở tầng dưới mà nó báo trước")
    ai = [h["id"] for h in hang if re.search(CHI_PHI_AI, khong_dau(" ".join(
        (h.get("name", ""), h.get("definition", ""), h.get("formula", "")))))]
    if not ai:
        X("Chưa thấy chỉ số chi phí AI (tên, định nghĩa hoặc công thức có 'chi phí AI'). "
          "Cần 1 chỉ số bắt chi phí AI trước khi nó hiện ra ở lãi gộp.")
    long = [h["id"] for h in hang if khong_dau(h.get("not_counted", "")) in {"khong", "khong co", "-", "—", "n/a"}]
    if long:
        W("Cột not_counted ghi 'không' / '-': định nghĩa nào cũng có thứ không đếm (" + liet_ke(long) + ")")
    if not (thieu_cot or trong or sau or tier_sai or ai == [] or not 6 <= n <= 8 or dem["leading"] < 2
            or dem["lagging"] > 3):
        OK(f"{n} chỉ số · báo sớm {dem['leading']} · vận hành {dem['operating']} · kết quả {dem['lagging']} · "
           f"chi phí AI: {', '.join(ai)}")
    return hang


# ---------------------------------------------------------------- Trạm 3
def nhan_nguon(nguon):
    k = khong_dau(nguon)
    return {n for n, m in (("NGÀNH", r"(?<!\w)nganh(?!\w)"), ("TỰ TÍNH", r"tu tinh"), ("TỰ ĐO", r"tu do"))
            if re.search(m, k)}


def la_phep_tinh(text):
    t = nfc(text or "")
    return bool(re.search(r"\d\s*[×x*÷/+−\-]\s*[\d(]", t) and re.search(r"[=≈]", t))


def kiem_tram3(metrics):
    print(f"\nTrạm 3 · {THU_MUC}/3-thresholds.md")
    text = doc("thresholds")
    if text is None:
        return {}
    bang = C.bang_nguong(text)
    if not bang:
        X("Bảng ngưỡng chưa có dòng nào (cột: id | Chỉ số | Xanh | Vàng | Đỏ | Nguồn | Lý do)")
        return {}
    ids = [h["id"] for h in metrics]
    thieu = [i for i in ids if i.lower() not in {k.lower() for k in bang}]
    if thieu:
        X("Chỉ số chưa có ngưỡng: " + liet_ke(thieu))
    la = [k for k in bang if ids and k.lower() not in {i.lower() for i in ids}]
    if la:
        W("id trong bảng ngưỡng không có ở 2-metrics.csv: " + liet_ke(la))
    o_trong, khong_nhan, nganh_ko_ngay, tudo_ko_ngay, ly_do_ngan, tron = [], [], [], [], [], []
    tu_tinh = []
    for i, v in bang.items():
        nhan = nhan_nguon(v["nguon"])
        chua_moc = "chua co moc" in khong_dau(" ".join((v["xanh"], v["vang"], v["do"])))
        if not (v["xanh"] and v["vang"] and v["do"]) and not ("TỰ ĐO" in nhan and chua_moc):
            o_trong.append(i)
        if not nhan:
            khong_nhan.append(i)
        if "NGÀNH" in nhan and not co_ngay(v["nguon"]):
            nganh_ko_ngay.append(i)
        if "TỰ ĐO" in nhan and not co_ngay(v["nguon"] + " " + v["ly_do"]):
            tudo_ko_ngay.append(i)
        if "TỰ TÍNH" in nhan:
            tu_tinh.append(i)
        if so_chu(v["ly_do"]) < 5:
            ly_do_ngan.append(i)
        if not nhan & {"TỰ TÍNH", "NGÀNH"} and re.search(r"(?<![\d,.])(10|20|50)\s*%",
                                                           " ".join((v["xanh"], v["vang"], v["do"]))):
            tron.append(i)
    if o_trong:
        X("Thiếu mức xanh / vàng / đỏ: " + liet_ke(o_trong) + " (TỰ ĐO chưa có mốc thì ghi 'chưa có mốc')")
    if khong_nhan:
        X("Nguồn phải có nhãn NGÀNH / TỰ TÍNH / TỰ ĐO: " + liet_ke(khong_nhan))
    if nganh_ko_ngay:
        X("Ngưỡng NGÀNH chưa có ngày kiểm tra (dd/mm/yyyy): " + liet_ke(nganh_ko_ngay))
    if tudo_ko_ngay:
        X("Ngưỡng TỰ ĐO chưa ghi đo từ ngày nào, dự kiến có mốc ngày nào: " + liet_ke(tudo_ko_ngay))
    if ly_do_ngan:
        X("Thiếu lý do một câu (≥ 5 chữ): " + liet_ke(ly_do_ngan) + ". Ngưỡng không có lý do là một điều ước.")
    if tron:
        W("Ngưỡng tròn 10% / 20% / 50% mà không phải TỰ TÍNH hay NGÀNH: " + liet_ke(tron) + ". Tính ra hay đoán?")
    if len(tu_tinh) < 2:
        X(f"Cần ít nhất 2 ngưỡng TỰ TÍNH, đang có {len(tu_tinh)}")
    phep = C.muc(bo_comment(text), r"^Phép tính")
    thieu_phep = []
    for i in tu_tinh:
        sec = C.muc(phep or "", rf"^{re.escape(i)}(?![\w])")
        if not la_phep_tinh(sec):
            thieu_phep.append(i)
    if thieu_phep:
        X("Ngưỡng TỰ TÍNH chưa có phép tính (mục '### <id>' dưới '## Phép tính TỰ TÍNH', có số, phép toán và "
          "dấu = hoặc ≈): " + liet_ke(thieu_phep))
    if not (thieu or o_trong or khong_nhan or nganh_ko_ngay or tudo_ko_ngay or ly_do_ngan or len(tu_tinh) < 2
            or thieu_phep):
        dem = {n: sum(1 for v in bang.values() if n in nhan_nguon(v["nguon"])) for n in ("NGÀNH", "TỰ TÍNH", "TỰ ĐO")}
        OK(f"{len(bang)} ngưỡng đủ ba mức, nguồn, lý do · " + " · ".join(f"{k} {v}" for k, v in dem.items()))
    return bang


# ---------------------------------------------------------------- Trạm 4
CAM_THI = ["xem xet", "can nhac", "danh gia lai", "theo doi them", "tiep tuc theo doi"]
DONG_TU_NGUNG = r"(?<!\w)(dừng|ngừng|tạm dừng|đóng băng|cắt|tắt|huỷ|hủy|thôi|rút|ngắt)(?!\w)"


def kiem_luat_mot_dong(so, d):
    """Kiểm một luật viết trên một dòng: NẾU – TRONG/TRÊN – THÌ – KHÔNG THÌ theo thứ tự."""
    t = nfc(d).lower()
    m_kt = re.search(r"không\s+thì", t)
    t_bo = re.sub(r"không\s+thì", lambda m: " " * len(m.group(0)), t)
    m_neu = re.search(r"(?<!\w)nếu(?!\w)", t)
    bd = m_neu.end() if m_neu else 0
    m_trong = re.compile(r"(?<!\w)(trong|trên)(?!\w)").search(t, bd)
    m_thi = re.compile(r"(?<!\w)thì(?!\w)").search(t_bo, m_trong.end() if m_trong else bd)
    thieu = [k for k, m in (("NẾU", m_neu), ("TRONG", m_trong), ("THÌ", m_thi), ("KHÔNG THÌ", m_kt)) if not m]
    if thieu:
        return f"luật {so} thiếu {', '.join(thieu)}"
    if m_kt.start() < m_thi.start():
        return f"luật {so}: KHÔNG THÌ đứng trước THÌ"
    return None


def kiem_tram4(metrics):
    print(f"\nTrạm 4 · {THU_MUC}/4-rules.md")
    text = doc("rules")
    if text is None:
        return []
    luat = [r for r in C.cac_luat(text) if any(r[k] for k in ("neu", "trong", "thi", "khong_thi"))]
    ids = [h["id"] for h in metrics]
    n = len(luat)
    if n < 4:
        X(f"Cần 5 luật (bản 90 phút: 4), đang có {n} luật đã viết")
    elif n == 4:
        W("Có 4 luật: chỉ đủ khi lớp chạy bản 90 phút. Bản 120 phút cần 5.")
    elif n > 5:
        W(f"{n} luật: đề yêu cầu 5 luật cho 5 chỉ số quan trọng nhất")
    thieu, cam, khong_so, khong_cam, ngung_yeu, khong_id, dt_yeu = [], [], [], [], [], [], []
    dung_id = {}
    for r in luat:
        so = r["so"]
        vang = [nhan for k, nhan in (("neu", "NẾU"), ("trong", "TRONG"), ("thi", "THÌ"), ("khong_thi", "KHÔNG THÌ"))
                if not r[k]]
        if vang:
            thieu.append(f"luật {so}: {', '.join(vang)}")
        kt = khong_dau(r["thi"])
        if any(c in kt for c in CAM_THI):
            cam.append(f"luật {so}")
        if re.match(r"(se|nen|can|co the)\s", kt):
            dt_yeu.append(f"luật {so}")
        if r["neu"] and not co_so(r["neu"]):
            khong_so.append(f"luật {so} (NẾU)")
        if r["trong"] and not co_so(r["trong"]):
            khong_so.append(f"luật {so} (TRONG)")
        if r["khong_thi"] and not re.search(r"(?<!\w)(không|cấm|đừng|chưa|tuyệt đối)(?!\w)",
                                            nfc(r["khong_thi"]).lower()):
            khong_cam.append(f"luật {so}")
        if r["ngung"] and not re.search(DONG_TU_NGUNG, nfc(r["thi"]).lower()):
            ngung_yeu.append(f"luật {so}")
        tim = C.ids_trong(r["tieu_de"] + " " + r["neu"], ids)
        if not tim:
            khong_id.append(f"luật {so}")
        for i in tim[:1]:
            dung_id.setdefault(i, []).append(so)
    if thieu:
        X("Luật thiếu vế: " + "; ".join(thieu))
    if cam:
        X("Vế THÌ dùng 'xem xét / cân nhắc / đánh giá lại / theo dõi thêm' (luật đó 0 điểm): " + liet_ke(cam)
          + ". Viết việc làm được sáng thứ Hai: đóng băng, cắt, dừng, giới hạn, tách gói, gọi cho khách …")
    if khong_so:
        X("Ngưỡng hoặc khung thời gian chưa có số: " + liet_ke(khong_so))
    if dt_yeu:
        W("Vế THÌ nên bắt đầu bằng động từ, không bằng 'sẽ / nên / cần': " + liet_ke(dt_yeu))
    if khong_cam:
        W("Vế KHÔNG THÌ là điều bị CẤM, không phải nhánh 'ngược lại'. Chưa thấy 'không / cấm / đừng' ở: "
          + liet_ke(khong_cam))
    so_ngung = sum(1 for r in luat if r["ngung"])
    if so_ngung < 2:
        X(f"Cần ít nhất 2 luật ngừng (đánh dấu ⏹ ở tiêu đề luật), đang có {so_ngung}")
    if ngung_yeu:
        W("Luật ⏹ mà vế THÌ chưa bảo dừng việc gì (dừng, ngừng, cắt, đóng băng …): " + liet_ke(ngung_yeu))
    if khong_id:
        W("Chưa thấy id chỉ số (từ 2-metrics.csv) ở tiêu đề hoặc vế NẾU: " + liet_ke(khong_id))
    trung = [f"{i} (luật {', '.join(map(str, v))})" for i, v in dung_id.items() if len(v) > 1]
    if trung:
        W("Mỗi chỉ số một luật; đang trùng: " + liet_ke(trung))
    if ids and not any(h.get("tier", "").lower() == "leading" and h["id"] in dung_id for h in metrics):
        W("Chưa có luật nào cho chỉ số báo sớm: đề bảo ưu tiên chỉ số báo sớm")
    gr = C.muc(bo_comment(text), r"^Guardrail")
    if so_chu(gr or "") < 8:
        X("Mục '## Guardrail' còn trống: chỉ số nào không được xấu đi khi bạn đẩy chỉ số nào, mức nào")
    if not (n < 4 or thieu or cam or khong_so or so_ngung < 2 or so_chu(gr or "") < 8):
        OK(f"{n} luật đủ vế · {so_ngung} luật ⏹ · có guardrail")
    return luat


# ---------------------------------------------------------------- Trạm 5
def kiem_tram5(metrics, loai_t1, so_luat):
    print(f"\nTrạm 5 · {THU_MUC}/5-dashboard.md")
    text = doc("dashboard")
    if text is None:
        return {}
    t = bo_comment(text)
    g = truong(t, ["Sản phẩm", "Loại", "Cập nhật", "ĐÈN BẬT TRƯỚC", "GUARDRAIL", "LUẬT CHẠY ĐẦU TIÊN",
                   "KILL CRITERIA"])
    ids = [h["id"] for h in metrics]
    tier = {h["id"].lower(): h.get("tier", "").lower() for h in metrics}
    dau = [k for k in ("Sản phẩm", "Loại", "Cập nhật") if not g[k]]
    if dau:
        X("Dòng đầu dashboard còn trống: " + ", ".join(dau))
    elif not co_ngay(g["Cập nhật"]):
        W("'Cập nhật' nên là ngày dd/mm/yyyy")
    if loai_t1 and g["Loại"] and loai_t1 not in g["Loại"].upper():
        W(f"Dashboard ghi Loại '{g['Loại']}' nhưng 1-model.md chốt {loai_t1}")

    # Bảng chỉ số
    dong = C.bang_chi_so_dashboard(text)
    mau = {}
    if not dong:
        X("Bảng '## Chỉ số' chưa có dòng nào")
    else:
        co = {d["id"].lower() for d in dong}
        thieu = [i for i in ids if i.lower() not in co]
        if thieu:
            X("Chỉ số chưa lên dashboard: " + liet_ke(thieu))
        sai_mau, khong_hien, sai_tang = [], [], []
        for d in dong:
            m = mau_cua(d["mau"])
            if len(m) != 1:
                sai_mau.append(d["id"])
                continue
            mau[d["id"].lower()] = m[0]
            if m[0] != "XÁM" and not co_so(d["hien"]):
                khong_hien.append(d["id"])
            tg = C.TANG_DASHBOARD.get(khong_dau(d["tang"]))
            if tg and tier.get(d["id"].lower()) and tg != tier[d["id"].lower()]:
                sai_tang.append(f"{d['id']} ({d['tang']} ≠ {tier[d['id'].lower()]})")
        if sai_mau:
            X("Cột Màu phải có đúng một màu viết HOA (XANH / VÀNG / ĐỎ / XÁM): " + liet_ke(sai_mau))
        if khong_hien:
            X("Chỉ số có màu mà cột 'Hiện' chưa có số từ Khối 2: " + liet_ke(khong_hien)
              + " (chưa tính được thì tô XÁM)")
        if sai_tang:
            W("Tầng trên dashboard khác cột tier ở 2-metrics.csv: " + liet_ke(sai_tang))
        if mau and set(mau.values()) == {"XANH"}:
            W("Dashboard toàn XANH: thường là dấu hiệu ngưỡng quá lỏng")
        if not (thieu or sai_mau or khong_hien):
            dem = {k: list(mau.values()).count(k) for k in ("XANH", "VÀNG", "ĐỎ", "XÁM")}
            OK("Đã tô màu: " + " · ".join(f"{k} {v}" for k, v in dem.items() if v))

    # Đèn bật trước
    den = g["ĐÈN BẬT TRƯỚC"]
    den_id = (C.ids_trong(den, ids) or [None])[0]
    den_mau = mau_cua(den)
    if not den:
        X("Dòng 'ĐÈN BẬT TRƯỚC' còn trống")
    else:
        if not den_id:
            X("Dòng 'ĐÈN BẬT TRƯỚC' chưa ghi id chỉ số (từ 2-metrics.csv)")
        if len(den_mau) != 1:
            X("Dòng 'ĐÈN BẬT TRƯỚC' cần đúng một màu viết HOA")
        elif den_mau[0] != "XÁM" and not re.search(r"hiện\s*:?\s*[^·|]*\d", nfc(den).lower()):
            X("Dòng 'ĐÈN BẬT TRƯỚC' cần 'hiện <số>'")
        if den_id and tier.get(den_id.lower()) not in (None, "leading"):
            W(f"Đèn bật trước {den_id} đang ở tầng {tier[den_id.lower()]}: đèn bật trước thường là chỉ số báo sớm")
        if den_id and den_mau and mau.get(den_id.lower()) and mau[den_id.lower()] != den_mau[0]:
            W(f"Đèn bật trước {den_id} ghi {den_mau[0]} nhưng bảng chỉ số tô {mau[den_id.lower()]}")
        if den_id and len(den_mau) == 1:
            OK(f"Đèn bật trước: {den_id} · {den_mau[0]}")

    # 5 luật chép gọn
    phan_luat = C.muc(t, r"^\d*\s*luật")
    dong_luat = re.findall(r"^[ \t]*(\d+)[.)][ \t]+(\S.*)$", phan_luat or "", flags=re.M)
    if len(dong_luat) < 4:
        X(f"Mục '## 5 luật' cần chép gọn 5 luật thành dòng đánh số, đang có {len(dong_luat)}")
    else:
        sai = [e for e in (kiem_luat_mot_dong(s, d) for s, d in dong_luat) if e]
        if sai:
            X("Dòng luật trên dashboard thiếu vế: " + "; ".join(sai))
        ngung = sum(1 for _s, d in dong_luat if "⏹" in d)
        if ngung < 2:
            X(f"Dashboard cần đánh dấu ít nhất 2 luật ⏹, đang có {ngung}")
        if so_luat and len(dong_luat) != so_luat:
            W(f"Dashboard có {len(dong_luat)} luật, 4-rules.md có {so_luat}")
        if not sai and ngung >= 2:
            OK(f"{len(dong_luat)} luật chép gọn, {ngung} luật ⏹")
    if so_chu(g["GUARDRAIL"]) < 6:
        X("Dòng 'GUARDRAIL' còn trống")
    luat_dau = re.search(r"luật\s*(\d+)", nfc(g["LUẬT CHẠY ĐẦU TIÊN"]).lower())
    if not luat_dau or so_chu(g["LUẬT CHẠY ĐẦU TIÊN"]) < 5:
        X("Dòng 'LUẬT CHẠY ĐẦU TIÊN' cần số luật và vì sao (số nào trong Khối 2)")

    # Cổng
    vt, hang = C.bang_co_cot(C.muc(C.bo_comment_giu_bang(text), r"^Cổng") or "", "cong", "chi so", "nguong",
                             "bang chung", "neu truot")
    cong = {}
    for h in hang if vt else []:
        m = re.search(r"(30|60|90)", h[vt["cong"]])
        if m:
            cong[m.group(1)] = {k: h[vt[k2]] for k, k2 in (("chi_so", "chi so"), ("nguong", "nguong"),
                                                           ("bang_chung", "bang chung"), ("neu_truot", "neu truot"))}
    thieu_cong = [f"Ngày {n}" for n in ("30", "60", "90") if n not in cong]
    if thieu_cong:
        X("Thiếu cổng: " + ", ".join(thieu_cong))
    loi_cong, nhieu_chi_so, fix = [], [], {}
    for n, c in cong.items():
        if not any(c.values()):
            loi_cong.append(f"Ngày {n}: còn trống")
            continue
        if not c["chi_so"]:
            loi_cong.append(f"Ngày {n}: chỉ số")
        if not co_so(c["nguong"]):
            loi_cong.append(f"Ngày {n}: ngưỡng bằng số")
        if so_chu(c["bang_chung"]) < 2:
            loi_cong.append(f"Ngày {n}: bằng chứng")
        qd = re.match(r"\s*(fix|pivot|kill)", khong_dau(c["neu_truot"]))
        if not qd:
            loi_cong.append(f"Ngày {n}: nếu trượt phải là FIX / PIVOT / KILL")
        cs = C.ids_trong(c["chi_so"], ids)
        if len(cs) > 1:
            nhieu_chi_so.append(f"Ngày {n} ({', '.join(cs)})")
        if qd and qd.group(1) == "fix":
            for i in cs[:1]:
                fix.setdefault(i, []).append(n)
    if loi_cong:
        X("Cổng chưa đủ: " + "; ".join(loi_cong))
    if nhieu_chi_so:
        X("Mỗi cổng đúng MỘT chỉ số gác cổng: " + "; ".join(nhieu_chi_so))
    c30 = cong.get("30")
    if c30 and re.search(r"doanh thu|mrr|arr|revenue|(?<!\w)(dong|d|trieu|ty)(?!\w)",
                         khong_dau(c30["chi_so"] + " " + c30["nguong"])):
        W("Cổng ngày 30 có vẻ là mục tiêu doanh thu (trừ 5 điểm). Ngày 30 là cổng HỌC: bạn muốn biết điều gì?")
    fix2 = [f"{i} (ngày {', '.join(v)})" for i, v in fix.items() if len(v) > 1]
    if fix2:
        W("FIX chỉ dùng một lần cho cùng một vấn đề: " + liet_ke(fix2))
    if not (thieu_cong or loi_cong or nhieu_chi_so):
        OK("3 cổng 30/60/90 đủ chỉ số, ngưỡng, bằng chứng, quyết định nếu trượt")
    kc = g["KILL CRITERIA"]
    if not kc or len(re.findall(r"\d+", kc)) < 2 or not (co_ngay(kc) or re.search(r"ngày\s*\d+", nfc(kc).lower())):
        X("'KILL CRITERIA' cần một câu có số và có ngày")

    # Chưa đo được
    vt2, hang2 = C.bang_co_cot(C.muc(C.bo_comment_giu_bang(text), r"^Chưa đo được") or "", "chi so", "can gi",
                               "khi nao")
    du = [h for h in hang2 if vt2 and all(h[vt2[k]] for k in ("chi so", "can gi", "khi nao"))] if vt2 else []
    if not du:
        X("Mục 'Chưa đo được' trống: ghi chỉ số · cần gì để đo · khi nào có số")
    else:
        goc_id = {d["id"].lower(): d["id"] for d in dong}
        xam = [goc_id.get(i, i) for i, m in mau.items() if m == "XÁM"]
        chu = khong_dau(" ".join(h[vt2["chi so"]] for h in du))
        ten = {h["id"].lower(): khong_dau(h.get("name", "")) for h in metrics}
        sot = [i for i in xam if not C.ids_trong(chu, [i]) and (not ten.get(i.lower()) or ten[i.lower()] not in chu)]
        if sot:
            X("Chỉ số tô XÁM phải có trong mục 'Chưa đo được': " + liet_ke(sot))
        else:
            OK(f"Mục 'Chưa đo được' có {len(du)} dòng")
    return {"den_id": den_id, "den_mau": den_mau[0] if len(den_mau) == 1 else None,
            "luat_dau": luat_dau.group(1) if luat_dau else None}


def kiem_khop_readme(rd, d5):
    sep = rd.get("sep") or {}
    if not sep or not d5:
        return
    if d5.get("den_id") and sep.get("Đèn bật trước") and not C.ids_trong(sep["Đèn bật trước"], [d5["den_id"]]):
        W(f"README: dòng 'Đèn bật trước' chưa nhắc {d5['den_id']} như dashboard")
    if d5.get("den_mau") and mau_cua(sep.get("Đèn bật trước", "")) and d5["den_mau"] not in mau_cua(
            sep["Đèn bật trước"]):
        W(f"README: màu đèn bật trước khác dashboard ({d5['den_mau']})")
    m = re.search(r"luật\s*(\d+)", nfc(sep.get("Luật chạy đầu tiên", "")).lower())
    if d5.get("luat_dau") and m and m.group(1) != d5["luat_dau"]:
        W(f"README nói luật {m.group(1)} chạy đầu tiên, dashboard nói luật {d5['luat_dau']}")


# ---------------------------------------------------------------- thứ tự commit
def bang_so(text):
    return {k.lower(): (v["xanh"], v["vang"], v["do"]) for k, v in C.bang_nguong(text).items()}


def kiem_thu_tu_commit():
    print("\nThứ tự commit · ngưỡng commit TRƯỚC, dashboard tô màu SAU")
    p_nguong = f"{THU_MUC}/{C.FILE['thresholds']}"
    p_dash = f"{THU_MUC}/{C.FILE['dashboard']}"
    try:
        dash_nay = C.doc_text(GOC / p_dash)
        nguong_nay = C.doc_text(GOC / p_nguong)
    except C.LoiFile:
        return
    if not C.la_repo_git(GOC):
        W("Không đọc được lịch sử git (chưa cài Git, hoặc thư mục không phải repo). Coach sẽ xem thứ tự commit "
          "trên GitHub: 3-thresholds.md phải được commit trước khi 5-dashboard.md có màu.")
        return
    hs_n = C.lich_su(GOC, p_nguong)
    h_nguong = next((h for h in hs_n if C.nguong_da_dien(C.noi_dung_tai(GOC, h, p_nguong) or "")), None)
    hs_d = C.lich_su(GOC, p_dash)
    h_mau = next((h for h in hs_d if C.da_to_mau(C.noi_dung_tai(GOC, h, p_dash) or "")), None)
    if h_mau is None and not C.da_to_mau(dash_nay):
        if h_nguong:
            OK(f"Ngưỡng đã commit ({h_nguong[:7]}); dashboard chưa tô màu")
        else:
            print("  · Chưa có commit ngưỡng nào, dashboard chưa tô màu. Commit 3-thresholds.md trước khi mở Khối 2.")
        return
    if h_nguong is None:
        X("Dashboard đã có màu nhưng 3-thresholds.md chưa có commit nào chứa ngưỡng (≥ 6 chỉ số đủ xanh / vàng / "
          "đỏ). Ngưỡng phải commit TRƯỚC khi mở Khối 2 và tô màu.")
        return
    if h_mau is not None and (h_mau == h_nguong or not C.la_to_tien(GOC, h_nguong, h_mau)):
        X(f"Dashboard có màu từ commit {h_mau[:7]}, cùng lúc hoặc trước commit ngưỡng {h_nguong[:7]}. "
          "Ngưỡng phải commit TRƯỚC khi tô màu (coach mở lịch sử commit để kiểm).")
        return
    if h_mau is None:
        goc_so = hs_n[-1]
        OK(f"Ngưỡng đã commit ({h_nguong[:7]}) trước khi tô màu; nhớ commit dashboard")
    else:
        truoc = [h for h in hs_n if h != h_mau and C.la_to_tien(GOC, h, h_mau)]
        goc_so = truoc[-1] if truoc else h_nguong
        OK(f"Ngưỡng commit {h_nguong[:7]}, dashboard tô màu ở commit sau ({h_mau[:7]})")
    if bang_so(C.noi_dung_tai(GOC, goc_so, p_nguong) or "") != bang_so(nguong_nay):
        W(f"Ngưỡng hiện tại khác bản đã commit trước khi tô màu ({goc_so[:7]}). Coach chấm màu theo bản đó; "
          "đổi ngưỡng sau khi thấy số là đặt lại đích sau khi bắn. Có lý do thật thì ghi vào AI log.")


# ---------------------------------------------------------------- AI log
def kiem_ai_log():
    print(f"\nAI log · {THU_MUC}/AI_SUPPORT_LOG.md")
    text = doc("ai_log")
    if text is None:
        return
    t = bo_comment(text)
    if re.search(r"^\s*Không dùng AI trong bài này\.?\s*$", t, flags=re.M):
        OK("Khai không dùng AI")
        return
    hang = []
    for b in C.cac_bang(t):
        hang += [h for h in b[1:] if sum(1 for o in h if o) >= 3]
    if len(hang) < 2:
        X(f"AI log mới có {len(hang)} dòng đủ 3 cột (Việc · AI hay bạn? · Kiểm lại thế nào). AI log một dòng "
          "không có điểm; không dùng AI thì ghi 'Không dùng AI trong bài này.'")
        return
    OK(f"AI log có {len(hang)} dòng đủ 3 cột")
    if not re.search(r"tu choi|khong nhan|bo qua|giu nguyen|khong theo|loai", khong_dau(t)):
        W("AI log chưa ghi gợi ý nào của AI bị bạn từ chối và vì sao (Trạm 2 yêu cầu)")


def main():
    global GOC
    if len(sys.argv) > 1:
        GOC = Path(sys.argv[1]).resolve()
        if not (GOC / "README.md").exists():
            print(f"  ✗ {GOC} không phải thư mục repo bài làm (không có README.md).")
            sys.exit(1)
        print(f"Kiểm bài Lab 27 · {GOC.name} · chỉ kiểm hình thức\n")
    else:
        print("Kiểm bài Lab 27 · chỉ kiểm hình thức\n")
    rd = kiem_readme()
    loai = kiem_tram1(rd.get("bai"))
    metrics = kiem_tram2()
    kiem_tram3(metrics)
    luat = kiem_tram4(metrics)
    d5 = kiem_tram5(metrics, loai, len(luat))
    kiem_khop_readme(rd, d5)
    kiem_thu_tu_commit()
    kiem_ai_log()
    print()
    if loi:
        print(f"Chưa sẵn sàng nộp: {len(loi)} lỗi ✗, {len(canh_bao)} cảnh báo !")
        print(f"Sửa xong rồi chạy lại: {PY} scripts/kiem_nop_bai.py")
        sys.exit(1)
    print(f"Sẵn sàng nộp ({len(canh_bao)} cảnh báo ! cần đọc lại). Commit, push, rồi nộp link repo trên LMS.")


if __name__ == "__main__":
    main()
