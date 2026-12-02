from django.urls import path
from .views import RegisterView,profileView,LogoutView

from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [
    path('login/',TokenObtainPairView.as_view(),name='tokenobtain'),
    path('login/refresh/',TokenRefreshView.as_view(),name='tokenrefresh'),
    
    path('register/',RegisterView.as_view(),name='register'),
    path('profile/',profileView.as_view(),name='profile'),
    path('logout/',LogoutView.as_view(),name='logout'),
]
