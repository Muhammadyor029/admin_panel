from django.contrib import admin
from unfold.admin import ModelAdmin  
from .models import Product
@admin.register(Product)
class ProductAdmin(ModelAdmin):  
    list_display = ("title", "price", "category", "created_at")
    list_filter = ("category",)
    search_fields = ("title", "description")
    list_filter_submit = True