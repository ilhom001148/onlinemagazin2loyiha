from django.contrib import admin
from .models import Category,Product,ProductImage,Comment


class ProductImageInline(admin.TabularInline):
    model = ProductImage


class ProductAdmin(admin.ModelAdmin):
    list_displey=['title','id','date','category','author']
    inlines = [ProductImageInline]


admin.site.register(Category)
admin.site.register(Product,ProductAdmin)
admin.site.register(ProductImage)
admin.site.register(Comment)