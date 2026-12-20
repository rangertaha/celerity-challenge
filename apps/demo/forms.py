from django import forms

from .roman import MAX_VALUE, MIN_VALUE, to_roman


class RomanNumeralsForm(forms.Form):
    number = forms.IntegerField(
        label="Number",
        min_value=MIN_VALUE,
        max_value=MAX_VALUE,
        help_text=f"Enter a number from {MIN_VALUE} to {MAX_VALUE}",
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )

    def msg(self) -> str:
        number = self.cleaned_data["number"]
        return f"{number} is {to_roman(number)}"
