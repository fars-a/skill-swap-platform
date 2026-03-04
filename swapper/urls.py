from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/login/'), name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('skill/add/', views.skill_create, name='skill_create'),
    path('skill/<int:pk>/delete/', views.skill_delete, name='skill_delete'),
    path('request/<int:pk>/', views.request_swap, name='request_swap'),
    path('requests/', views.manage_requests, name='manage_requests'),
    path('request/<int:pk>/<str:action>/', views.request_action, name='request_action'),
]
