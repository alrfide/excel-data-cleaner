#!/usr/bin/env python3
"""
Excel / CSV Data Cleaner — منظّف بيانات إكسل

Cleans messy spreadsheets the way clients actually send them:
  * trims stray spaces and collapses repeated whitespace
  * removes fully-empty rows and exact duplicate rows
  * normalizes Arabic text (tatweel, Arabic-Indic digits -> Western digits)
  * normalizes Yemeni / international phone numbers to +967XXXXXXXXX form
  * unifies date formats to ISO YYYY-MM-DD
  * writes a cleaned file plus a human-readable change report

Usage:
    python3 cleaner.py input.csv -o cleaned.csv --report report.txt
    python3 cleaner.py input.xlsx -o cleaned.xlsx

Only dependency: openpyxl (needed for .xlsx; CSV works with the stdlib alone).
"""
import argparse
import csv
import json
import re
import sys
from datetime import datetime

ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
TATWEEL = "ـ"
PHONE_RE = re.compile(r"^\+?[\d\s\-()]{7,}$")
DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%Y/%m/%d", "%d.%m.%Y")


def normalize_text(value):
    """Trim, collapse whitespace, strip tatweel, convert Arabic-Indic digits."""
    if value is None:
        return ""
    text = str(value).translate(ARABIC_DIGITS).replace(TATWEEL, "")
    return re.sub(r"\s+", " ", text).strip()


def normalize_phone(value):
    """Return +967XXXXXXXXX for Yemeni numbers, +<digits> otherwise, or None."""
    text = normalize_text(value)
    if not PHONE_RE.match(text):
        return None
    digits = re.sub(r"\D", "", text)
    if digits.startswith("00967"):
        digits = digits[2:]
    if len(digits) == 9 and digits[0] in "17":          # local Yemeni mobile/landline
        digits = "967" + digits
    if len(digits) < 9:
        return None
    return "+" + digits


def normalize_date(value):
    """Return ISO date string if the value parses as a known date format."""
    text = normalize_text(value)
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def clean_cell(header, value, stats):
    text = normalize_text(value)
    if text != ("" if value is None else str(value)):
        stats["cells_trimmed"] += 1
    low = header.lower()
    if any(k in low for k in ("phone", "mobile", "tel", "هاتف", "جوال", "رقم")):
        phone = normalize_phone(text)
        if phone and phone != text:
            stats["phones_normalized"] += 1
            return phone
    if any(k in low for k in ("date", "تاريخ")):
        date = normalize_date(text)
        if date and date != text:
            stats["dates_normalized"] += 1
            return date
    return text


def clean_rows(rows):
    """rows: list of lists, first row is the header. Returns (cleaned, stats)."""
    stats = {"rows_in": 0, "rows_out": 0, "empty_removed": 0,
             "duplicates_removed": 0, "cells_trimmed": 0,
             "phones_normalized": 0, "dates_normalized": 0}
    if not rows:
        return [], stats
    header = [normalize_text(h) or f"column_{i+1}" for i, h in enumerate(rows[0])]
    width = len(header)
    seen = set()
    cleaned = [header]
    for raw in rows[1:]:
        stats["rows_in"] += 1
        cells = [clean_cell(header[i], raw[i] if i < len(raw) else "", stats)
                 for i in range(width)]
        if all(c == "" for c in cells):
            stats["empty_removed"] += 1
            continue
        key = tuple(cells)
        if key in seen:
            stats["duplicates_removed"] += 1
            continue
        seen.add(key)
        cleaned.append(cells)
    stats["rows_out"] = len(cleaned) - 1
    return cleaned, stats


def read_input(path):
    if path.lower().endswith((".xlsx", ".xlsm")):
        from openpyxl import load_workbook
        ws = load_workbook(path, data_only=True).active
        return [[("" if c is None else c) for c in row]
                for row in ws.iter_rows(values_only=True)]
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.reader(fh))


def write_output(path, rows):
    if path.lower().endswith((".xlsx", ".xlsm")):
        from openpyxl import Workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Cleaned"
        for row in rows:
            ws.append(row)
        for col in ws.columns:  # readable column widths
            width = min(40, max(12, max(len(str(c.value or "")) for c in col) + 2))
            ws.column_dimensions[col[0].column_letter].width = width
        ws.freeze_panes = "A2"
        wb.save(path)
    else:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            csv.writer(fh).writerows(rows)


def render_report(stats, source, target):
    lines = [
        "Data Cleaning Report — تقرير تنظيف البيانات",
        "=" * 46,
        f"Input / المدخل : {source}",
        f"Output / المخرج: {target}",
        f"Rows in        : {stats['rows_in']}",
        f"Rows out       : {stats['rows_out']}",
        f"Empty removed  : {stats['empty_removed']}",
        f"Duplicates cut : {stats['duplicates_removed']}",
        f"Cells trimmed  : {stats['cells_trimmed']}",
        f"Phones fixed   : {stats['phones_normalized']}",
        f"Dates unified  : {stats['dates_normalized']}",
    ]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Clean a messy Excel/CSV file.")
    ap.add_argument("input", help="input .csv or .xlsx")
    ap.add_argument("-o", "--output", help="output file (default: cleaned_<input>)")
    ap.add_argument("--report", help="write a text report to this path")
    ap.add_argument("--json", action="store_true", help="print stats as JSON")
    args = ap.parse_args(argv)

    output = args.output or ("cleaned_" + args.input.rsplit("/", 1)[-1])
    rows = read_input(args.input)
    cleaned, stats = clean_rows(rows)
    write_output(output, cleaned)
    report = render_report(stats, args.input, output)
    if args.report:
        with open(args.report, "w", encoding="utf-8") as fh:
            fh.write(report)
    print(json.dumps(stats, ensure_ascii=False) if args.json else report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
