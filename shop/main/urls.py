
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path(
        'product/<int:product_id>/',
        views.product_detail,
        name='product_detail'
    ),

    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),

    path('register/', views.register, name='register'),
    path('register-data/', views.register_data, name='register_data'),

    path('create-card/', views.create_card, name='create_card'),
]
