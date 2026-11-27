from django.contrib import admin
from django.urls import path
from compostas import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.inicio, name="inicio"),
    path("consejos/", views.consejos, name="consejos"),
]