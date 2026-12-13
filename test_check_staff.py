"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд

from check_staff import (
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


def test_u2_conflicting_staff_id():
    data = rows_of(row(), row(firstname="Сүх"))
    assert any(n == 3 and why.startswith("U2")
               for n, why in check_uniqueness(data))


def test_completeness_empty_required():
    assert check_completeness(rows_of(row(email="")))


def test_completeness_placeholder():
    assert check_completeness(rows_of(row(ext_phone="0")))


def test_completeness_clean():
    assert check_completeness(rows_of(row())) == []


def test_completeness_optional_empty():
    assert len(check_completeness(
        rows_of(row(room="", ext_phone=""))
    )) == 2


def test_validity_invalid_email():
    assert check_validity(rows_of(row(email="invalid")))


def test_validity_multiple_emails():
    assert check_validity(
        rows_of(row(email="a@b.com,c@d.com"))
    )


def test_validity_invalid_phone():
    assert check_validity(rows_of(row(ext_phone="123")))


def test_validity_invalid_room():
    assert check_validity(rows_of(row(room="ABC")))


def test_validity_invalid_date():
    assert check_validity(
        rows_of(row(hire_date="2025-02-30"))
    )


def test_validity_future_hire_date():
    assert check_validity(
        rows_of(row(hire_date="2026-09-02"))
    )


def test_validity_invalid_staff_id():
    assert check_validity(rows_of(row(staff_id="123")))


def test_validity_invalid_updated_at():
    assert check_validity(
        rows_of(row(updated_at="2026-13-01"))
    )


def test_validity_clean():
    assert check_validity(rows_of(row())) == []


def test_validity_missing_not_double_counted():
    assert check_validity(
        rows_of(row(email="", ext_phone="0"))
    ) == []


def test_consistency_latin_letter():
    assert check_consistency(
        rows_of(row(firstname="Бoлд"))
    )


def test_consistency_extra_space():
    assert check_consistency(
        rows_of(row(lastname=" Бат "))
    )


def test_consistency_invalid_education():
    assert check_consistency(
        rows_of(row(education="Master"))
    )


def test_consistency_invalid_job_title():
    assert check_consistency(
        rows_of(row(job_title="Unknown"))
    )


def test_consistency_clean():
    assert check_consistency(rows_of(row())) == []


UNITS = {"U01": "Компьютерийн ухааны тэнхим"}


def test_accuracy_unknown_unit():
    assert check_accuracy(
        rows_of(row(unit_id="U99")), UNITS
    )


def test_accuracy_wrong_unit_name():
    assert check_accuracy(
        rows_of(row(unit_name="Номын сан")), UNITS
    )


def test_accuracy_clean():
    assert check_accuracy(rows_of(row()), UNITS) == []


def test_timeliness_stale():
    assert check_timeliness(
        rows_of(row(updated_at="2024-08-31"))
    )


def test_timeliness_boundary():
    assert check_timeliness(
        rows_of(row(updated_at="2024-09-01"))
    ) == []


def test_timeliness_clean():
    assert check_timeliness(rows_of(row())) == []


def test_k_anonymity_unique():
    assert k_anonymity(rows_of(row())) == [2]


def test_k_anonymity_shared():
    assert k_anonymity(
        rows_of(row(), row(staff_id="S10002"))
    ) == []


def test_k_anonymity_mixed():
    data = rows_of(
        row(),
        row(staff_id="S10002"),
        row(staff_id="S10003", education="Доктор"),
    )
    assert k_anonymity(data) == [4]


def test_completeness_latin_v_placeholder():
    data = rows_of(row(room="мэдээлэл байхгvй"))
    found = check_completeness(data)

    assert any(
        n == 2 and why.startswith("C2")
        for n, why in found
    )


def test_validity_placeholder_not_double_counted():
    data = rows_of(row(room="мэдээлэл байхгvй"))
    assert check_validity(data) == []


def test_completeness_optional_whitespace():
    data = rows_of(row(room=" "))
    assert check_completeness(data) == [(2, "C1 room хоосон")]


def test_completeness_required_whitespace():
    data = rows_of(row(email=" "))
    assert check_completeness(data)

