#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
REQUIRED = (
    "staff_id", "lastname", "firstname",
    "unit_id", "unit_name", "job_title",
    "education", "email", "hire_date", "updated_at",
)

EDUCATION = {"Бакалавр", "Магистр", "Доктор"}

JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш",
    "Багш", "Туслах багш", "Мэргэжилтэн",
    "Ахлах мэргэжилтэн", "Нягтлан бодогч",
    "Номын санч", "Инженер", "Менежер",
}

PLACEHOLDERS = {"-", "0", "мэдээлэл байхгүй"}

LOOKALIKES = str.maketrans(
    "aeyopcxkv",
    "аеуорхскү"
)


def normalized(value):
    return value.strip().lower().translate(LOOKALIKES)


def missing(value):
    return not value.strip() or normalized(value) in PLACEHOLDERS


def parse_date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def check_uniqueness(rows):
    found = []
    seen = set()
    identities = {}

    for n, r in rows:
        key = tuple(r.values())

        if key in seen:
            found.append((n, "U1 яг ижил мөр"))

        seen.add(key)

        staff_id = r["staff_id"]
        identity = (r["lastname"], r["firstname"])

        if not missing(staff_id):
            previous = identities.setdefault(staff_id, identity)

            if previous != identity:
                found.append((n, "U2 staff_id зөрчил"))

    return found


def check_completeness(rows):
    found = []

    for n, r in rows:
        for field, value in r.items():
            if not value.strip():
                found.append((n, f"C1 {field} хоосон"))

            elif normalized(value) in PLACEHOLDERS:
                found.append((n, f"C2 {field} орлуулагч утга"))

    return found


def check_validity(rows):
    found = []

    patterns = {
        "staff_id": ("V1", r"S[0-9]{5}"),
        "email": ("V2", r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+"),
        "ext_phone": ("V3", r"[0-9]{4}"),
        "room": ("V4", r"[0-9]{3}[а-яёөү]?"),
    }

    for n, r in rows:
        for field, (rule, pattern) in patterns.items():
            value = r[field]

            if not missing(value) and not re.fullmatch(pattern, value):
                found.append((n, f"{rule} {field} формат"))

        if not missing(r["hire_date"]):
            hired = parse_date(r["hire_date"])

            if hired is None or hired > AS_OF:
                found.append((n, "V5 hire_date буруу"))

        if not missing(r["updated_at"]):
            if parse_date(r["updated_at"]) is None:
                found.append((n, "V6 updated_at формат"))

    return found


def check_consistency(rows):
    found = []

    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]

            if not missing(value):
                if not re.fullmatch(r"[А-Яа-яЁёӨөҮү]+(?:-[А-Яа-яЁёӨөҮү]+)*", value):
                    found.append((n, f"S1 {field} бичиглэл"))

        if not missing(r["job_title"]):
            if r["job_title"] not in JOB_TITLES:
                found.append((n, "S2 job_title ангилал"))

        if not missing(r["education"]):
            if r["education"] not in EDUCATION:
                found.append((n, "S3 education ангилал"))

    return found


def check_accuracy(rows, units):
    found = []

    for n, r in rows:
        unit_id = r["unit_id"]
        unit_name = r["unit_name"]

        if missing(unit_id):
            continue

        if unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))

        elif not missing(unit_name):
            if unit_name != units[unit_id]:
                found.append((n, "A2 unit_name лавлахтай зөрсөн"))

    return found


def check_timeliness(rows):
    found = []
    cutoff = date(2024, 9, 1)

    for n, r in rows:
        updated = parse_date(r["updated_at"])

        if updated is not None and updated < cutoff:
            found.append((n, "T1 шинэчлэлт хуучирсан"))

    return found


def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    keys = [
        (n, tuple(r[field] for field in qi))
        for n, r in rows
    ]

    counts = Counter(key for _, key in keys)

    return [n for n, key in keys if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
