from django.urls import path
from . import views

urlpatterns = [
    path('', views.countries_list, name='countries_list'),
    path('country/<str:code>/', views.country_detail, name='country_detail'),
    path('regions/', views.regions_list, name='regions_list'),
    path('region/<str:region>/', views.region_detail, name='region_detail'),
    path('capital/<str:capital>/', views.capital_detail, name='capital_detail'),
    path('languages/', views.language_search, name='language_search'),
]