from django.conf import settings
from django.db import models

from products.models import Product


class Basket(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,    related_name='basket_items',)
    product = models.ForeignKey( Product,on_delete=models.CASCADE,related_name='basket_items',)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f'{self.user} - {self.product} x{self.quantity}'


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='orders',)
    quantity = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.PENDING,)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Order #{self.pk} ({self.user})'


class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items',)
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='order_items',)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.order} - {self.product} x{self.quantity}'
