from django.urls import path
from . import views

urlpatterns = [
    # Главная страница
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    
    # Города
    path('cities/', views.city_list, name='city_list'),
    path('cities/<slug:slug>/', views.city_detail, name='city_detail'),
    
    # Достопримечательности
    path('attractions/', views.attraction_list, name='attraction_list'),
    path('attractions/<slug:slug>/', views.attraction_detail, name='attraction_detail'),
    
    # Культура
    path('culture/', views.culture, name='culture'),
    path('culture/<slug:slug>/', views.culture_article, name='culture_article'),
    
    # История
    path('history/', views.history, name='history'),
    path('history/<slug:slug>/', views.history_period, name='history_period'),
]
