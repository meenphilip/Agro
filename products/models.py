"""Product catalogue models for AgroMart."""

from django.db import models
from django.urls import reverse


class Category(models.Model):
    """Top-level grouping for products (e.g. Seeds, Fertilizers)."""

    name = models.CharField("category name", max_length=200, unique=True)
    slug = models.SlugField("slug", max_length=200, unique=True)

    class Meta:
        verbose_name = "category"
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse(
            "products:product_list_by_category",
            kwargs={"slug": self.slug},
        )


class Product(models.Model):
    """An individual product listed on the marketplace."""

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="category",
    )
    name = models.CharField("product name", max_length=200)
    slug = models.SlugField("slug", max_length=200)
    description = models.TextField("description", blank=True)
    price = models.DecimalField(
        "price",
        max_digits=10,
        decimal_places=2,
    )
    stock_quantity = models.PositiveIntegerField(
        "stock quantity",
        default=0,
    )
    image = models.ImageField(
        "product image",
        upload_to="products/%Y/%m/%d",
        blank=True,
    )
    created_at = models.DateTimeField("created", auto_now_add=True)
    updated_at = models.DateTimeField("updated", auto_now=True)

    class Meta:
        verbose_name = "product"
        verbose_name_plural = "products"
        ordering = ["name"]
        indexes = [
            models.Index(fields=["slug"]),
        ]

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse(
            "products:product_detail",
            kwargs={"slug": self.slug},
        )

    @property
    def is_in_stock(self) -> bool:
        """Return True if at least one unit is available."""
        return self.stock_quantity > 0
