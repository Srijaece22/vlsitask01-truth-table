# Task 01 - Specify Logic (VLSI Design Internship)

**Note: all data here is synthetic (a fictional practice case). No real or personal data is used.**

## Goal
Write the truth table and the clock/reset assumptions for a simple digital controller.

## Files
| File | Purpose |
|---|---|
| `original_practice-data.csv` | Original supplied input (unchanged) |
| `verify_logic.py` | Python script that checks the logic (working step) |
| `truth_table.csv` | **Main deliverable: truth table** (16 rows, with computed output and PASS/FAIL) |
| `validation-template_filled.csv` | 3 validation cases: expected, observed, evidence |
| `test_log.txt` | Evidence: printed output of the script |

## Tools
Python 3 (standard library only). Any text editor or Excel can open the CSV files.

## Steps (original -> output workflow)
1. Read `original_practice-data.csv` (16 records, 6 fields: case_id, reset, enable, input_a, input_b, expected_output).
2. Derived the rule from the data (see below).
3. Ran `python verify_logic.py`. It recomputes every row, compares with `expected_output`, and writes `truth_table.csv`, `validation-template_filled.csv` and the log.

## Truth table rule
`output = (NOT reset) AND enable AND input_a AND input_b`

The output is 1 only for reset=0, enable=1, input_a=1, input_b=1 (case T08). All other 15 combinations give 0. Result: 16 of 16 rows match the expected output.

## Clock/reset assumptions
- The data has **no clock column**, so this is treated as **combinational logic**: output depends only on the current inputs.
- **Reset is active-high** (reset=1 forces output to 0) and **overrides** enable, input_a and input_b (see T09-T16).
- If this were made sequential later, I assume a **synchronous** reset (checked on the clock edge). This is my assumption, not given in the data.
- All inputs must be exactly 0 or 1.

## Validation (3 cases)
| ID | Case | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal input (row T08: 0,1,1,1) | 1 | 1 | PASS |
| T02 | Missing input (input_b blank, synthetic) | INVALID (missing input) | INVALID (missing input) | PASS |
| T03 | Constraint violation (input_a = 2, synthetic) | INVALID (value not 0/1) | INVALID (value not 0/1) | PASS |

Evidence: `test_log.txt`. Missing values are not silently replaced; they are rejected as INVALID.

## Limitations
- Only 0/1 values and one output are covered. Timing, clock frequency and X/Z (unknown) values are not modelled.
- T02 and T03 use synthetic rows I created; they are not in the original file.
- The "INVALID" behaviour is my design choice, documented here.
