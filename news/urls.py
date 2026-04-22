from django.urls import path
from . import views

urlpatterns = [
    path('', views.news_list, name='news'),
    path('add/', views.add_news, name='add_news'),
    path('<int:news_id>/delete/', views.del_news, name='del_news'),
    path('<int:id>/', views.news_detail, name='news_detail'),
    path('<int:news_id>/edit/', views.edit_news, name='edit_news'),
]