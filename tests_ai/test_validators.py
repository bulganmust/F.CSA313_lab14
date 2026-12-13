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
