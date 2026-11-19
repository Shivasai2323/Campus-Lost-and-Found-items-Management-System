from django.urls import path
from . import views
urlpatterns=[
    path('claim/<int:id>/',views.claimitem,name='claimurl'),
    path('myclaims/',views.myclaim,name='myclaimurl'),
]