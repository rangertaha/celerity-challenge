from typing import Any

from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic.edit import FormView

from .forms import RomanNumeralsForm


class RomanNumeralsView(FormView):  # type: ignore[type-arg]
    template_name = "demo/form.html"
    form_class = RomanNumeralsForm
    success_url = reverse_lazy("demo:demo")

    def form_valid(self, form: RomanNumeralsForm) -> Any:
        messages.success(self.request, form.msg())
        return super().form_valid(form)
