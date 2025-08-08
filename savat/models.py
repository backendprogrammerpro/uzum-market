from django.db import models
from django.conf import settings
from tovarlar.models import products
# Create your models here.

class BasketItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    product = models.ForeignKey(products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} dona"

    def get_total_price(self):
        return self.product.price * self.quantity
