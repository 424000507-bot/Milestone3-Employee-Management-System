from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard_web, name='dashboard_web'),
    path('login/', auth_views.LoginView.as_view(template_name='myapp/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', views.register_view, name='register'),
    path('api/employees/', views.api_employees, name='api_employees'),
    path('api/employees/<int:pk>/', views.api_employee_detail, name='api_employee_detail'),
]