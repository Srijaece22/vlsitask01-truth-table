"""Task 01 - Specify logic. Verifies the truth table against practice-data.csv.
All data is synthetic (fictional practice case). Run: python verify_logic.py"""
import csv

def controller(reset, enable, a, b):
    """output = (NOT reset) AND enable AND input_a AND input_b
    Returns 'INVALID' if any input is missing/empty or not 0/1 (not silently fixed)."""
    vals = [reset, enable, a, b]
    for v in vals:
        if v is None or str(v).strip() == "":
            return "INVALID (missing input)"
        if str(v).strip() not in ("0", "1"):
            return "INVALID (value not 0/1)"
    r, e, x, y = (int(str(v).strip()) for v in vals)
    return str((1 - r) & e & x & y)

# 1) Check all 16 rows of the supplied data
rows = list(csv.DictReader(open("original_practice-data.csv")))
out = []
mismatch = 0
for row in rows:
    obs = controller(row["reset"], row["enable"], row["input_a"], row["input_b"])
    ok = obs == row["expected_output"]
    mismatch += (not ok)
    out.append({**row, "computed_output": obs, "match": "PASS" if ok else "FAIL"})
    print(f'{row["case_id"]}: reset={row["reset"]} enable={row["enable"]} a={row["input_a"]} b={row["input_b"]} expected={row["expected_output"]} observed={obs} -> {"PASS" if ok else "FAIL"}')
with open("truth_table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader(); w.writerows(out)
print(f"\n16-row check: {16-mismatch} pass, {mismatch} fail\n")

# 2) Three validation cases
tests = [
    ("T01", "Normal input: reset=0 enable=1 input_a=1 input_b=1 (row T08)", "1", controller("0","1","1","1")),
    ("T02", "Missing input: synthetic row, reset=0 enable=1 input_a=1 input_b=<blank>", "INVALID (missing input)", controller("0","1","1","")),
    ("T03", "Constraint violation: synthetic row, input_a=2 (only 0/1 allowed)", "INVALID (value not 0/1)", controller("0","1","2","1")),
]
with open("validation-template_filled.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
    for tid, case, exp, obs in tests:
        pf = "PASS" if exp == obs else "FAIL"
        w.writerow([tid, case, exp, obs, pf, "test_log.txt (output of verify_logic.py)"])
        print(f"{tid}: {case}\n   expected={exp} observed={obs} -> {pf}")
