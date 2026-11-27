from django.conf import settings
from django.db import models


class Category(models.Model):
    seller = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='categories',)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Product(models.Model):
    seller = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='products',)
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products',)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='reviews',)
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='reviews',)
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user} - {self.product} ({self.rating})'


class Favorite(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='favorited_by',)
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='favorites',)

    def __str__(self):
        return f'{self.user} -> {self.product}'
