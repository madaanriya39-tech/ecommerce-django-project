from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('cart/', views.cart, name='cart'),
    path('payment/', views.payment, name='payment'),
    path('register/', views.register, name='register'),
path('login/', views.login_page, name='login'),
path('wishlist/', views.wishlist, name='wishlist'),
]