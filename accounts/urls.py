from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordChangeDoneView
from .views import register, profile_view, profile_edit

urlpatterns = [
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('register/', register, name='register'),
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', profile_edit, name='profile_edit'),
    path('password/', PasswordChangeView.as_view(template_name='accounts/password_change.html'), name='password_change'),
    path('password/done/', PasswordChangeDoneView.as_view(template_name='accounts/password_done.html'), name='password_change_done'),
]
