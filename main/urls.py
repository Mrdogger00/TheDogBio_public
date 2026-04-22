from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('init-admin/', views.create_admin, name='init_admin'),
]