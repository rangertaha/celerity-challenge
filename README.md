# Django Developer Coding Challenge

[![CI](https://github.com/rangertaha/celerity-challenge/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/celerity-challenge/actions/workflows/ci.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org)
[![Django 5.2+](https://img.shields.io/badge/django-5.2%2B-green.svg)](https://www.djangoproject.com)
[![License](https://img.shields.io/github/license/rangertaha/celerity-challenge)](LICENSE)

A small Django app that converts a number from 1 to 3999 to a Roman numeral. It was a coding challenge for a Django developer job.

![Django Developer Coding Challenge](project.png "Django Developer Coding Challenge")

## Requirements

* Python 3.12 or newer
* [uv](https://docs.astral.sh/uv/)

## Installation

    uv sync

## Usage

Run it locally with debug on:

    DJANGO_DEBUG=1 uv run python manage.py migrate
    DJANGO_DEBUG=1 uv run python manage.py runserver

Then open http://127.0.0.1:8000/.

Outside of local use, set `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS` (comma separated) instead of `DJANGO_DEBUG`. Behind an HTTPS proxy, also set `DJANGO_CSRF_TRUSTED_ORIGINS` (such as `https://roman.example.com`) and `DJANGO_BEHIND_HTTPS_PROXY=1`. With debug off, cookies are only sent over HTTPS. Django doesn't serve static files then, so run `manage.py collectstatic` and serve `staticfiles/` from your web server.

The converter also works on its own:

```python
from apps.demo.roman import from_roman, to_roman

to_roman(1998)          # 'MCMXCVIII'
from_roman("mcmxcviii") # 1998
from_roman("IIII")      # ValueError, not standard form
```

## Tests

    uv run pytest

## Structure

    apps/demo/
        roman.py        # to_roman, from_roman and RomanNumeral
        forms.py        # the number form
        views.py        # shows the form and the result message
        templates/demo/form.html
    celeritychallenge/
        settings.py     # reads DJANGO_SECRET_KEY, DJANGO_DEBUG, DJANGO_ALLOWED_HOSTS
        templates/base.html
        urls.py
    tests/

## License

MIT, see [LICENSE](LICENSE).
