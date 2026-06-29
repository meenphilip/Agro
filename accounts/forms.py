"""Forms for the custom User model."""

from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from .models import User


class CustomUserCreationForm(UserCreationForm):
    """Form for creating new users (used in admin and registration)."""

    class Meta:
        model = User
        fields = ("email", "first_name", "last_name", "phone_number")


class CustomUserChangeForm(UserChangeForm):
    """Form for updating existing users."""

    class Meta:
        model = User
        fields = (
            "email",
            "first_name",
            "last_name",
            "phone_number",
            "is_customer",
        )
