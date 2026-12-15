import os

ENTRY = """FORMULA (paste in C2; Google Sheets / Excel 365):
=FILTER(A2:A100,(A2:A100<>"")*ISNA(MATCH(A2:A100,B2:B100,0)))

EXAMPLE - A = invoices sent, B = invoices paid:
A2:A9   | B2:B6
INV-101 | INV-102
INV-102 | INV-104
INV-103 | INV-105
INV-104 | INV-107
INV-105 | INV-108
INV-106 |
INV-107 |
INV-108 |
Result in C2:C4: INV-101, INV-103, INV-106  (sent but never paid)

USE WHEN: reconciling two lists - sent vs paid, stock vs counted, invited vs arrived. It returns every A item missing from B; no eyeballing row by row.

ERROR CHECKLIST:
- Result empty but some are surely missing: trailing spaces, or text "102" vs number 102. Fix: TRIM both lists, or convert IDs to one type.
- #SPILL! or "Array result was not expanded": clear the cells under C2; FILTER needs empty room to spill.
- #NAME? in old Excel: FILTER needs Excel 365/2021+ (Google Sheets is fine).
- Duplicates in A repeat in the result: wrap it as =UNIQUE(FILTER(...)) to list each missing item once.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
