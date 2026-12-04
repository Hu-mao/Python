from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('readers/', views.reader_list, name='reader_list'),
    path('reader/<int:pk>/', views.reader_detail, name='reader_detail'),
]