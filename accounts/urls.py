from  django.urls import path
from . import views

urlpatterns=[
   
    path('login/',views.login_view,name='loginurl'),
    path('register/',views.register,name='registerurl'),
    path('logout/',views.logout_view,name='logouturl'),
    path('forget/',views.forgetpassword,name='forgeturl'),
]