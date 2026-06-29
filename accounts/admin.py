"""Admin configuration for the custom User and CustomerProfile models."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import CustomerProfile, User


class CustomerProfileInline(admin.StackedInline):
    """Inline admin for CustomerProfile shown on the User page."""

    model = CustomerProfile
    can_delete = False
    verbose_name_plural = "Customer Profile"


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Admin view for the custom email-based User model."""

    model = User
    inlines = (CustomerProfileInline,)
    list_display = (
        "email",
        "first_name",
        "last_name",
        "is_customer",
        "is_staff",
        "is_active",
    )
    list_filter = ("is_customer", "is_staff", "is_active")
    search_fields = ("email", "first_name", "last_name", "phone_number")
    ordering = ("-date_joined",)

    # Fields shown when *editing* an existing user
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "phone_number")}),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "is_customer",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    # Fields shown when *creating* a new user via admin
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "password1",
                    "password2",
                    "first_name",
                    "last_name",
                    "phone_number",
                    "is_customer",
                    "is_staff",
                    "is_active",
                ),
            },
        ),
    )


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    """Standalone admin for CustomerProfile."""

    list_display = ("user", "city")
    search_fields = ("user__email", "city")
