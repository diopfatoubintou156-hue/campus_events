from django.urls import path
from django.contrib.auth import views as auth
from . import views

app_name = "users"

urlpatterns = [
    path("login/", auth.LoginView.as_view(template_name="users/login.html"), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("register/", views.register, name="register"),
    path("profile/", views.profile, name="profile"),
]
