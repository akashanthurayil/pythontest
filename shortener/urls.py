from django.urls import path
from . import views

app_name = 'shortener'

urlpatterns = [
    path('', views.home, name='home'),
    path('created/<str:short_code>/', views.created, name='created'),
    path('<str:short_code>/', views.redirect_url, name='redirect'),
]