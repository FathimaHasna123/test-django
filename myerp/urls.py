"""
URL configuration for myerp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from home.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('productApi/', ProductApi.as_view(),name='productApi'),
    path('productApi/<int:id>', ProductApi.as_view(),name='productUpdateApi'),
    path('suppliers/', SupplierApi.as_view(),name='suppliersApi'),
    path('stockApi/', StockApi.as_view(),name='stockApi'),
    path('orderApi/', OrderApi.as_view(),name='orderApi'),
    path('orderApi/<int:id>', OrderApi.as_view(),name='orderUpdateApi'),
]
