"""Verifikasi engine baru MYCIN sudah berjalan dengan benar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.cf_engine import likert_to_cf_user, combine_cf, run_inference, get_dominant_intelligences
from engine.knowledge_base import RULES, INTELLIGENCE_TYPES

print("=== VERIFIKASI ENGINE BARU (MYCIN) ===\n")

# 1. Cek pemetaan Likert
print("1. Pemetaan Likert baru:")
expected = {1: -1.0, 2: -0.5, 3: 0.0, 4: 0.5, 5: 1.0}
all_ok = True
for l, exp in expected.items():
    got = likert_to_cf_user(l)
    status = "✓" if got == exp else "✗"
    if got != exp:
        all_ok = False
    print(f"   Likert {l} -> {got:+.1f}  (expected {exp:+.1f}) {status}")
print(f"   {'PASS' if all_ok else 'FAIL'}\n")

# 2. Cek semua netral = 0.0
print("2. Semua Likert=3 (netral) harus menghasilkan CF=0.0:")
neutral = {r["id"]: 3 for rules in RULES.values() for r in rules}
ns = run_inference(neutral)
netral_ok = all(v == 0.0 for v in ns.values())
print(f"   Hasil: {list(ns.values())[:3]}... {'✓ PASS' if netral_ok else '✗ FAIL'}\n")

# 3. Cek semua Likert=1 = -1.0
print("3. Semua Likert=1 harus menghasilkan CF=-1.0 (atau mendekati):")
min_ans = {r["id"]: 1 for rules in RULES.values() for r in rules}
ms = run_inference(min_ans)
min_ok = all(v <= -0.99 for v in ms.values())
sample = list(ms.items())[:3]
for tk, v in sample:
    print(f"   {tk}: {v:+.4f}")
print(f"   {'✓ PASS' if min_ok else '✗ FAIL'}\n")

# 4. Skenario realistis
print("4. Skenario realistis (TK01=5, TK03/TK05=1, lain=3):")
answers = {}
for tk, rules in RULES.items():
    for rule in rules:
        if tk == "TK01":
            answers[rule["id"]] = 5
        elif tk in ("TK03", "TK05"):
            answers[rule["id"]] = 1
        else:
            answers[rule["id"]] = 3

scores = run_inference(answers)
for tk, score in scores.items():
    pct = round((score + 1) / 2 * 100, 1)
    bar = "#" * int(pct / 5)
    print(f"   {tk} {INTELLIGENCE_TYPES[tk]:<20} CF={score:+.4f}  ({pct:5.1f}%) {bar}")

dominant = get_dominant_intelligences(scores, 3)
print("\n   Top-3 Dominan:")
for i, d in enumerate(dominant, 1):
    print(f"   {i}. {d['nama']} — CF={d['cf_score']:+.4f} ({d['persentase']}%)")

tk01_rank = list(scores.keys()).index("TK01") + 1
tk03_score = scores.get("TK03", 0)
tk05_score = scores.get("TK05", 0)
print(f"\n   TK01 rank: {tk01_rank} (harus 1) {'✓' if tk01_rank == 1 else '✗'}")
print(f"   TK03 score: {tk03_score:+.4f} (harus negatif) {'✓' if tk03_score < 0 else '✗'}")
print(f"   TK05 score: {tk05_score:+.4f} (harus negatif) {'✓' if tk05_score < 0 else '✗'}")

print("\n=== SELESAI ===")
