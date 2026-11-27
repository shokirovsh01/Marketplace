from django.urls import path
from .views import *


urlpatterns = [
    path('basket/', BasketListCreateView.as_view()),
    path('basket/<int:pk>/', BasketDetailView.as_view()),
    path('', OrderListView.as_view()),
    path('create/', OrderCreateView.as_view()),
    path('admin-stats/', AdminStatsView.as_view()),
    path('seller-stats/', SellerStatsView.as_view()),
]