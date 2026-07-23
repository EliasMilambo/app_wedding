from django.urls import path
from wedding.views import index, welcome, login_user,  logout_user, dashboard

app_name = 'wedding'

urlpatterns = [
    path('', index, name='index'),
    path('welcome/', welcome, name='welcome'),
    path('login/', login_user, name='login_user'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', logout_user, name='logout'),

]