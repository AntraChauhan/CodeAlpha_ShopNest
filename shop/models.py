from django.db import models
from django.urls import reverse


class Product(models.Model):
    """Stores product information in the database."""

    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100, default="ShopNest")
    category = models.CharField(max_length=100, default="Electronics")

    description = models.TextField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    stock = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Product"
        verbose_name_plural = "Products"

    def __str__(self):
        return f"{self.brand} - {self.name}"

    def get_absolute_url(self):
        return reverse(
            "shop:product_detail",
            kwargs={"pk": self.pk}
        )

    @property
    def in_stock(self):
        return self.stock > 0