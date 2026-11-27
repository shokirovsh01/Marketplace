from django.shortcuts import render
from django.db.models import Avg,F,Sum
from rest_framework import generics,permissions,status
from rest_framework.response import Response
from rest_framework.views import APIView

from .tasks import order_created_task

from products.models import Category,Product,Review
from users.models import SellerProfile,User
from .models import *
from .serializers import *


# Create your views here.

class BasketListCreateView(generics.ListCreateAPIView):
    serializer_class = BasketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Basket.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        product = serializer.validated_data['product']
        quantity = serializer.validated_data.get('quantity',1)
        serializer.save(user = self.request.user,total_price=product.price*quantity)

class BasketDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BasketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Basket.objects.filter(user=self.request.user)

    
class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)


class OrderCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        basket_items = Basket.objects.filter(user=request.user)
        if not basket_items.exists():
            return Response({'error':'basket empty'},status=status.HTTP_400_BAD_REQUEST)

        total_price = sum(item.total_price for item in basket_items)
        total_quantity = sum(item.quantity for item in basket_items)

        order = Order.objects.create(user=request.user,total_price=total_price,quantity=total_quantity)

        for item in basket_items:
            OrderItem.objects.create(
                order=order,product=item.product,quantity=item.quantity,price = item.product.price,
            )
        
        basket_items.delete()    
        order_created_task.delay(order.id, request.user.username)
        return Response(OrderSerializer(order).data,status=status.HTTP_201_CREATED)

class AdminStatsView(APIView):
    permission_classes = [permissions.IsAdminUser]
    
    def get(self,request):
        total_revenue = Order.objects.aggregate(total=Sum('total_price'))['total'] or 0
        return Response({
            'users_count': User.objects.count(),
            'sellers_count': SellerProfile.objects.count(),
            'categories_count': Category.objects.count(),
            'products_count': Product.objects.count(),
            'orders_count': Order.objects.count(),
            'total_revenue': total_revenue,
        })

class SellerStatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self,request):
        if not hasattr(request.user,'seller_profile'):
            return Response({'error':'PLz create Seller Profile for this task'},status=status.HTTP_403_FORBIDDEN)

        seller_items = OrderItem.objects.filter(product__seller=request.user)
        sold_quantity = seller_items.aggregate(total=Sum('quantity'))['total'] or 0
        revenue = seller_items.aggregate(
            total=Sum(F('price') * F('quantity'))
        )['total'] or 0 
        avg_rating = Review.objects.filter(product__seller=request.user).aggregate(avg=Avg('rating'))['avg'] or 0

        return Response({
            'categories_count': Category.objects.filter(seller=request.user).count(),
            'products_count': Product.objects.filter(seller=request.user).count(),
            'sold_quantity': sold_quantity,
            'revenue': revenue,
            'avg_rating': round(avg_rating, 2),
        })

