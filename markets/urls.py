from django.urls import path
from . import views

urlpatterns = [
    path('', views.watchlist, name='watchlist'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('targets/', views.targets, name='targets'),
    path('vwap-live/', views.vwap_live, name='vwap_live'),
]
