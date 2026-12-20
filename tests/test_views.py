import pytest
from django.test import Client
from django.urls import reverse

from apps.demo.forms import RomanNumeralsForm


@pytest.mark.parametrize(
    ("value", "valid"),
    [
        ("1", True),
        ("3999", True),
        (" 12 ", True),
        ("0", False),
        ("-1", False),
        ("4000", False),
        ("abc", False),
        ("", False),
    ],
)
def test_form(value: str, valid: bool) -> None:
    assert RomanNumeralsForm(data={"number": value}).is_valid() is valid


def test_form_msg() -> None:
    form = RomanNumeralsForm(data={"number": "1998"})
    assert form.is_valid()
    assert form.msg() == "1998 is MCMXCVIII"


@pytest.mark.django_db
def test_get(client: Client) -> None:
    resp = client.get(reverse("demo:demo"))
    assert resp.status_code == 200
    assert b"Convert" in resp.content


@pytest.mark.django_db
def test_post_redirects_with_message(client: Client) -> None:
    resp = client.post(reverse("demo:demo"), {"number": "1998"}, follow=True)
    assert resp.redirect_chain == [(reverse("demo:demo"), 302)]
    assert b"1998 is MCMXCVIII" in resp.content


@pytest.mark.django_db
def test_post_invalid_shows_error(client: Client) -> None:
    resp = client.post(reverse("demo:demo"), {"number": "0"})
    assert resp.status_code == 200
    assert b"greater than or equal to 1" in resp.content


def test_settings_need_a_key(monkeypatch: pytest.MonkeyPatch) -> None:
    import importlib

    from django.core.exceptions import ImproperlyConfigured

    import celeritychallenge.settings as settings_module

    monkeypatch.delenv("DJANGO_SECRET_KEY", raising=False)
    monkeypatch.delenv("DJANGO_DEBUG", raising=False)
    with pytest.raises(ImproperlyConfigured):
        importlib.reload(settings_module)

    monkeypatch.setenv("DJANGO_DEBUG", "1")
    reloaded = importlib.reload(settings_module)
    assert reloaded.DEBUG is True
    assert reloaded.SECRET_KEY == "insecure-dev-only"

    monkeypatch.setenv("DJANGO_SECRET_KEY", "x")
    monkeypatch.setenv("DJANGO_ALLOWED_HOSTS", "a.example, b.example ,")
    monkeypatch.setenv("DJANGO_CSRF_TRUSTED_ORIGINS", "https://a.example")
    monkeypatch.setenv("DJANGO_BEHIND_HTTPS_PROXY", "1")
    monkeypatch.delenv("DJANGO_DEBUG")
    reloaded = importlib.reload(settings_module)
    assert reloaded.DEBUG is False
    assert reloaded.ALLOWED_HOSTS == ["a.example", "b.example"]
    assert reloaded.CSRF_TRUSTED_ORIGINS == ["https://a.example"]
    assert reloaded.SECURE_PROXY_SSL_HEADER == ("HTTP_X_FORWARDED_PROTO", "https")
    assert reloaded.SESSION_COOKIE_SECURE is True
