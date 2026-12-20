import os

os.environ.setdefault("DJANGO_SECRET_KEY", "tests")

from celeritychallenge.settings import *  # noqa: F403
