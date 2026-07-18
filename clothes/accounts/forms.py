from django import forms
from .models import User


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "phone",
            "address",
        ]

    def clean_username(self):
        username = self.cleaned_data["username"]

        if len(username) < 4:
            raise forms.ValidationError(
                "Username must contain at least 4 characters."
            )

        return username

    def clean_phone(self):
        phone = self.cleaned_data["phone"]

        if not phone.startswith("+998"):
            raise forms.ValidationError(
                "Phone number must start with +998."
            )

        return phone



