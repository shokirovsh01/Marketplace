from django.contrib import admin

from .models import Category, Favorite, Product, Review

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Review)
admin.site.register(Favorite)
