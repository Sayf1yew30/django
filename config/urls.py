"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from pages.views import bosh_sahifa , post_batafsil, post_yaratish, post_ochirish,post_tahrirlash, PostListCreateAPI,PostDetailAPI
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', bosh_sahifa, name='home'),
    path('post/<int:pk>/',post_batafsil, name='post_detail'),
    path('yangi/', post_yaratish, name='post_yaratish'),
    path('post/<int:pk>/tahrirlash/', post_tahrirlash, name='post_tahrirlash'),  # <-- YANGI
    path('post/<int:pk>/ochirish/', post_ochirish, name='post_ochirish'),   
    path('api/posts',PostListCreateAPI.as_view(),name='api_posts'),
      path('api/posts/<int:pk>/', PostDetailAPI.as_view(), name='api_post_detail'),  # <-- YANGI MANZIL

]
