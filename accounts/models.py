"""Custom User and CustomerProfile models for AgroMart."""

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils import timezone

from .managers import CustomUserManager


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom user model that uses email as the primary identifier.

    Extends AbstractBaseUser + PermissionsMixin for full control over
    fields while retaining Django's permission framework.
    """

    email = models.EmailField("email address", unique=True)
    first_name = models.CharField("first name", max_length=150, blank=True)
    last_name = models.CharField("last name", max_length=150, blank=True)
    phone_number = models.CharField(
        "phone number",
        max_length=20,
        blank=True,
        help_text="Mobile number for SMS notifications and M-Pesa.",
    )
    is_customer = models.BooleanField(
        "customer status",
        default=True,
        help_text="Designates whether this user is a customer.",
    )
    is_staff = models.BooleanField(
        "staff status",
        default=False,
        help_text="Designates whether the user can log into the admin site.",
    )
    is_active = models.BooleanField(
        "active",
        default=True,
        help_text=(
            "Designates whether this user should be treated as active. "
            "Unselect this instead of deleting accounts."
        ),
    )
    date_joined = models.DateTimeField("date joined", default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS: list[str] = []  # email & password handled implicitly

    class Meta:
        verbose_name = "user"
        verbose_name_plural = "users"
        ordering = ["-date_joined"]

    def __str__(self) -> str:
        return self.email

    def get_full_name(self) -> str:
        """Return first_name plus last_name, with a space in between."""
        return f"{self.first_name} {self.last_name}".strip()

    def get_short_name(self) -> str:
        """Return the first name."""
        return self.first_name


class CustomerProfile(models.Model):
    """
    Extended profile for customers.

    Holds delivery-related information that only applies to users
    flagged as customers (``User.is_customer == True``).
    """

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    delivery_address = models.TextField(
        "delivery address",
        blank=True,
        help_text="Default delivery address for orders.",
    )
    city = models.CharField(
        "city",
        max_length=100,
        blank=True,
        help_text="City for delivery logistics.",
    )

    class Meta:
        verbose_name = "customer profile"
        verbose_name_plural = "customer profiles"

    def __str__(self) -> str:
        return f"Profile — {self.user.email}"
