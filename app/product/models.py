
# Create your models here.

from django.db import models

class ProductSearching(models.Model):
    name = models.ForeignKey("center.Product", on_delete=models.PROTECT)
    class Meta:
        ordering = ["id"]
