from django.urls import path,include
from sampleApp import views
urlpatterns=[
    path("",views.index,name='sampleApp'),
    path("contact",views.contact,name='contact'),
]