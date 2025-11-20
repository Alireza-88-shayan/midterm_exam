from django.urls import path
from .views import login_page, logout_command, sign_up

urlpatterns = [
    path('sign-up/',sign_up, name='signup_url'),
    path('',login_page, name='login_url'),
    path('logout/', logout_command, name='logout_url'),
]