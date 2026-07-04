from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "brand",
        "category",
        "price",
        "stock",
        "created_at",
    )

    search_fields = (
        "name",
        "brand",
        "category",
        "description",
    )

    list_filter = (
        "category",
        "created_at",
    )

    list_editable = (
        "price",
        "stock",
    )

    ordering = (
        "-created_at",
    )