from django.db import models


# Create your models here.
class category(models.Model):
    category_name = models.CharField(max_length=100, default='unknown')
    owner = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='subcategory',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.category_name