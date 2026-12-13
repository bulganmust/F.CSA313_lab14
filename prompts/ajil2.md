# Ажил 2 — Specification-based unit tests
AI: ChatGPT
Model: GPT-6.2
Date: 2026-12-14

## Prompt
Generate comprehensive pytest tests for validators.py.

Treat the module docstring as the business specification.
If implementation contradicts the specification,
write tests according to the specification.

Include positive, negative and boundary test cases
for both functions.

Separate ambiguous requirements from confirmed rules.
Do not modify validators.py.
Do not use xfail or skip.
Return a complete runnable pytest test file.

## Original source and specification
```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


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
```

## AI generated tests
```python
import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize("email", [
    "a@b.co",
    "user@example.com",
    "first.last@example.org",
    "user@mail.example.com",
    "a+b@example.net",
])
def test_valid_email(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize("email", [
    "",
    "example.com",
    "user.example.com",
])
def test_missing_at(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "a@@b.com",
    "a@b@c.com",
    "a@b.com@c.org",
])
def test_multiple_at(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "user@localhost",
    "user@example",
    "user@",
    "first.last@example",
])
def test_missing_domain_dot(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "@example.com",
    "@b.co",
])
def test_empty_local_part(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "user@test.com",
    "admin@test.com",
])
def test_blocked_domain(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("password", [
    "",
    "a",
    "1234567",
    "abc1234",
    "abcdefg",
])
def test_weak_password(password):
    assert password_strength(password) == "weak"


@pytest.mark.parametrize("password", [
    "abcdefgh",
    "12345678",
    "!!!!!!!!",
    "abcdefghijk",
    "1234567890",
    "abcd!!!!",
    "1234!!!!",
])
def test_medium_password(password):
    assert password_strength(password) == "medium"


@pytest.mark.parametrize("password", [
    "abcdefg1",
    "a1234567",
    "abc12345",
    "Password123",
    "a1!!!!!!",
])
def test_strong_password(password):
    assert password_strength(password) == "strong"


def test_password_length_boundary():
    assert password_strength("abc1234") == "weak"
    assert password_strength("abc12345") == "strong"


def test_password_digit_boundary():
    assert password_strength("abcdefgh") == "medium"
    assert password_strength("abcdefg1") == "strong"


def test_password_letter_boundary():
    assert password_strength("12345678") == "medium"
    assert password_strength("1234567a") == "strong"
```

## Ambiguous requirements
- Whether a@.com is acceptable.
- Whether test.com is case insensitive.
- Whether whitespace is allowed.
- Behaviour for non-string input.

These cases require clarification.
No additional requirements were assumed.

## Code-only experiment
AI: Google Gemini
Date: 2026-12-14

### Prompt
Generate pytest unit tests for the following Python code.
Infer expected behaviour from the implementation.
Include positive, negative and boundary cases.
Do not modify the source code.
Return only runnable Python test code.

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

### AI response
```python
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
        password_strength(12345678)  # type: ignore[arg-type]```
