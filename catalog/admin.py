from django.contrib import admin

from .models import Brand, Category, Product, Seller, Shop


@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'shop')
    list_filter = ('shop',)
    search_fields = ('name', 'shop__name')


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'shop')
    list_filter = ('shop',)
    search_fields = ('name', 'shop__name')


@admin.register(Seller)
class SellerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'shop', 'rating', 'location')
    list_filter = ('shop', 'rating')
    search_fields = ('name', 'location', 'shop__name')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'shop',
        'category',
        'brand',
        'seller',
        'price',
        'stock',
    )
    list_filter = ('shop', 'category', 'brand', 'seller')
    search_fields = (
        'name',
        'description',
        'shop__name',
        'category__name',
        'brand__name',
        'seller__name',
    )
