"""Views for the products app."""

from django.views.generic import ListView

from .models import Category, Product


class HomePageView(ListView):
    """
    Homepage: show all categories and the latest products.

    Renders a hero section, category grid, and featured product cards.
    """

    model = Product
    template_name = "products/home.html"
    context_object_name = "products"

    def get_queryset(self):
        """Return the 8 most-recently added products with stock."""
        return (
            Product.objects.select_related("category")
            .filter(stock_quantity__gt=0)
            .order_by("-created_at")[:8]
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.all()
        return context


class ProductListByCategoryView(ListView):
    """List products filtered by category."""

    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"
    paginate_by = 12

    def get_queryset(self):
        self.category = Category.objects.get(slug=self.kwargs["slug"])
        return Product.objects.select_related("category").filter(category=self.category)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["category"] = self.category
        context["categories"] = Category.objects.all()
        return context
