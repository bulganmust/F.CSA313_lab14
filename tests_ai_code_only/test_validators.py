import pytest


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"


# --- Tests for is_valid_email ---


@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "first.last+tag@sub.domain.org",
        "@",
        "user@test.com.org",
        "user@test.com ",
        "a@b",
    ],
)
def test_is_valid_email_positive(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "",
        "plainaddress",
        "user.example.com",
        "user@test.com",
        "@test.com",
        "a@test.com",
    ],
)
def test_is_valid_email_negative(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("@", True),
        ("x@test.com", False),
        ("x@test.comx", True),
        ("x@test.com\n", True),
        ("@@test.com", False),
    ],
)
def test_is_valid_email_boundary(email, expected):
    assert is_valid_email(email) is expected


def test_is_valid_email_non_string_raises():
    with pytest.raises(TypeError):
        is_valid_email(None)  # type: ignore[arg-type]


# --- Tests for password_strength ---


@pytest.mark.parametrize(
    ("pw", "expected"),
    [
        ("abc12345", "strong"),
        ("Password123!", "strong"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!@#$%^&*()", "medium"),
        ("abc123", "weak"),
        ("", "weak"),
    ],
)
def test_password_strength_positive_and_negative(pw, expected):
    assert password_strength(pw) == expected


@pytest.mark.parametrize(
    ("pw", "expected"),
    [
        ("1234567", "weak"),
        ("abcdefg", "weak"),
        ("abc1234", "weak"),
        ("1234567a", "strong"),
        ("a1234567", "strong"),
        ("aaaaaaaa", "medium"),
        ("11111111", "medium"),
        ("1234567!", "medium"),
        ("abcdefg!", "medium"),
        ("       1", "strong"),
        ("       a", "strong"),
        ("        ", "medium"),
    ],
)
def test_password_strength_boundary(pw, expected):
    assert password_strength(pw) == expected


def test_password_strength_non_iterable_raises():
    with pytest.raises(TypeError):
        password_strength(12345678)  # type: ignore[arg-type]