from django.urls import path
from .views import login_wiew,logout_wiew,register_view

urlpatterns = [
    path('login/',login_wiew,name="login"),
    path("logout/",logout_wiew,name="logout"),
    path("register/",register_view,name="register")
]