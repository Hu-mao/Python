from django.urls import path
from . import views

urlpatterns = [
    # Головна
    path('', views.home, name='home'),

    # Товари
    path(
        'product/<int:product_id>/',
        views.product_detail,
        name='product_detail'
    ),

    # Попередні завдання
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
    path('register/', views.register, name='register'),
    path('register-data/', views.register_data, name='register_data'),
    path('create-card/', views.create_card, name='create_card'),

    # Завдання 1
    path('login/', views.login_view, name='login'),

    # Завдання 2
    path('calculator/', views.calculator, name='calculator'),

    # Завдання 3
    path(
        'shop-registration/',
        views.shop_registration,
        name='shop_registration'
    ),

    # Завдання 4
    path(
        'programmer-day/',
        views.programmer_day,
        name='programmer_day'
    ),
]