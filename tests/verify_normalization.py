import sys
sys.path.insert(0, 'D:/2-Project/identifikasi-jenis-kecerdasan')
from engine.knowledge_base import RULES, INTELLIGENCE_TYPES
from engine.cf_engine import run_inference

# Semua Likert=5 → harus 100% semua
answers_max = {r["id"]: 5 for rules in RULES.values() for r in rules}
scores_max = run_inference(answers_max)
print("Semua Likert=5 (harus semua 1.0):")
assert all(s == 1.0 for s in scores_max.values()), "FAIL"
print("  OK — semua 1.0")

# Semua Likert=1 → harus 0% semua
answers_min = {r["id"]: 1 for rules in RULES.values() for r in rules}
scores_min = run_inference(answers_min)
print("Semua Likert=1 (harus semua 0.0):")
assert all(s == 0.0 for s in scores_min.values()), "FAIL"
print("  OK — semua 0.0")

# Semua Likert=3 → harus di tengah, bukan mendekati 1.0
answers_mid = {r["id"]: 3 for rules in RULES.values() for r in rules}
scores_mid = run_inference(answers_mid)
print("Semua Likert=3 (harus ~0.5, bukan mendekati 1.0):")
for tk, s in scores_mid.items():
    status = "OK" if 0.3 < s < 0.7 else f"MASIH TINGGI ({s:.4f})"
    print(f"  {tk} ({INTELLIGENCE_TYPES[tk]}): {s:.4f} — {status}")

# Simulasi jawaban realistis: campuran tinggi di TK01, rendah di lainnya
answers_realistic = {r["id"]: 1 for rules in RULES.values() for r in rules}
for r in RULES["TK01"]:
    answers_realistic[r["id"]] = 5  # TK01 semua tinggi
for r in RULES["TK02"]:
    answers_realistic[r["id"]] = 2  # TK02 rendah

scores_real = run_inference(answers_realistic)
print("\nSimulasi realistis (TK01=5, TK02=2, lainnya=1):")
for tk, s in scores_real.items():
    print(f"  {tk} ({INTELLIGENCE_TYPES[tk]}): {s*100:.1f}%")
print(f"\n  TK01 harus tertinggi: {'YES' if list(scores_real.keys())[0] == 'TK01' else 'NO'}")
