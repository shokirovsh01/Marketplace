from rest_framework import serializers
from .models import Basket, Order, OrderItem


class BasketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Basket
        fields = ['id', 'user', 'product', 'quantity', 'total_price']
        read_only_fields = ['user', 'total_price']


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'order', 'product', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'total_price', 'quantity', 'status', 'created_at', 'items']
        read_only_fields = ['user', 'total_price', 'quantity', 'status', 'created_at']
