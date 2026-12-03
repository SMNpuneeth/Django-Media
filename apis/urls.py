from django.urls import path
from . import views
urlpatterns = [
    path('upload/', views.upload, name='upload'),
    path('display/<int:id>/', views.display, name='display'),
    path('displaymulti/', views.displaymulti, name='displaymulti'),
]