from django.shortcuts import render, get_object_or_404
from .models import Product


def product_list(request):
    """Display all available products on the homepage."""

    products = Product.objects.filter(stock__gt=0).order_by("name")

    context = {
        "products": products,
        "page_title": "ShopNest",
    }

    return render(request, "shop/product_list.html", context)


def product_detail(request, pk):
    """Display complete information for a selected product."""

    product = get_object_or_404(Product, pk=pk)

    context = {
        "product": product,
    }

    return render(request, "shop/product_detail.html", context)