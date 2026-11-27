from django.urls import path
from .views import *

urlpatterns = [
    path('categories/', CategoryListCreateView.as_view()),
    path('categories/<int:pk>/', CategoryDetailView.as_view()),
    path('', ProductListCreateView.as_view()),
    path('<int:pk>/', ProductDetailView.as_view()),
    path('reviews/', ReviewListCreateView.as_view()),
    path('favorites/', FavoriteListCreateView.as_view()),
    path('favorites/<int:pk>/', FavoriteDeleteView.as_view()),
]