from django.urls import path, include
from . import views

urlpatterns = [
    # Главная страница (каталог)
    path('', views.product_list, name='product_list'),
    
    # Корзина
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
    
    # Оформление заказа
    path('order/create/', views.order_create, name='order_create'),
    
    # Авторизация (вход, выход, сброс пароля - встроенные в Django)
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Регистрация (наша новая страница)
    path('register/', views.register, name='register'),
    
    # Личный кабинет
    path('profile/', views.profile, name='profile'),
]