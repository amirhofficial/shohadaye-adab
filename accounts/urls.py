

from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.SchoolLoginView.as_view(), name='login'),
    path('logout/', views.SchoolLogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
