from django.contrib import admin
from .models import ProductSearching
# Register your models here.

@admin.register(ProductSearching)
class ProductSearchingAdmin(admin.ModelAdmin):
    list_display = ["name"]
