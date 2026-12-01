from django.urls import path, re_path
from . import views

urlpatterns = [

    path('', views.home, name='home'),


    re_path(r'^news(?:/.*)?$', views.news, name='news'),
    re_path(r'^management(?:/.*)?$', views.management, name='management'),
    re_path(r'^facts(?:/.*)?$', views.facts, name='facts'),
    re_path(r'^contacts(?:/.*)?$', views.contacts, name='contacts'),

    re_path(r'^history/?$', views.history, name='history'),
    re_path(r'^history/people/?$', views.history_people, name='history_people'),
    re_path(r'^history/photos/?$', views.history_photos, name='history_photos'),
    re_path(r'^history(?:/.*)?$', views.history, name='history_fallback'),
    # Товари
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