from django.db import models
from kategoriya.models import category
from shop.models import Shop
# Create  models here.

class products(models.Model):
    name = models.CharField(max_length=100, default='unknown')
    description = models.TextField(default='unknown')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE)
    category = models.ForeignKey(category, on_delete=models.CASCADE, related_name='products')

    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(products, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='product_images/')