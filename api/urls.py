from django.contrib import admin
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

router.register(r'viewsets_posts', views.PostViewSet)


urlpatterns = [
    
    path("home",views.home),
    path('generics_posts/', views.PostListView.as_view(), name='generics_post-list'),
    path('django_posts/', views.post_list, name='django_post-list'),
    path('posts/', views.post_list, name='post_list'),
    path('posts/<int:pk>/', views.post_detail, name='post_detail'),
] + router.urls