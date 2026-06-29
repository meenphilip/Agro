"""Admin configuration for the products catalogue."""

from django.contrib import admin

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin view for product categories."""

    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin view for products."""

    list_display = (
        "name",
        "category",
        "price",
        "stock_quantity",
        "is_in_stock",
        "created_at",
    )
    list_filter = ("category", "created_at")
    list_editable = ("price", "stock_quantity")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "description")
    raw_id_fields = ("category",)

    @admin.display(boolean=True, description="In stock?")
    def is_in_stock(self, obj: Product) -> bool:  # noqa: D401
        """Column showing stock availability."""
        return obj.is_in_stock
