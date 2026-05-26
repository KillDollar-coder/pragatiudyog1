from django.urls import path
from pragatiudyog import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('location/', views.location, name='location'),
    path('contact/', views.contact, name='contact'),
]


