from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('', views.contact_list_view, name='contact_list'),
    path('contact/new/', views.contact_form_view, name='create_contact'),
    path('contact/edit/<int:pk>/', views.contact_form_view, name='edit_contact'),
    path('contact/delete/<int:pk>/', views.delete_contact_view, name='delete_contact'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]