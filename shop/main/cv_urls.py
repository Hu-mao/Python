from django.urls import path
from . import cv_views

urlpatterns = [
    path('', cv_views.cv_home, name='cv_home'),
]