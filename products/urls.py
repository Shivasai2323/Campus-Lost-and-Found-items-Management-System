
from django.urls import path
from . import views
urlpatterns=[
    path('home/',views.home,name='homeurl'),
    path('report/',views.itemdetails,name='reporturl'),
    
    path('displayall/',views.displayitemsall,name='displayallurl'),
]