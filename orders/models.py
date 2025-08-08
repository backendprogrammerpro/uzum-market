from django.db import models
from django.conf import settings
from tovarlar.models import products

class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_item = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Buyurtma #{self.id} - {self.user.username if self.user else 'Nomaʼlum'}"

    def update_totals(self):
        self.total_price = sum(item.get_total_price() for item in self.items.all())
        self.total_item = sum(item.quantity for item in self.items.all())
        super().save(update_fields=['total_price', 'total_item'])

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} dona"

    def get_total_price(self):
        return self.product.price * self.quantity

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.order.update_totals()

    def delete(self, *args, **kwargs):
        super().delete(*args, **kwargs)
        self.order.update_totals()
