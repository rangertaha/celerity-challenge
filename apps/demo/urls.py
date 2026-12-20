from django.urls import path

from .views import RomanNumeralsView

app_name = "demo"

urlpatterns = [
    path("", RomanNumeralsView.as_view(), name="demo"),
]
