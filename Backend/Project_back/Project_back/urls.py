"""
URL configuration for Project_back project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import path, include, re_path
from Bank_service import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('bank-service/', include('Bank_service.urls')),
    re_path("login", views.LoginUser),
    re_path("register/", views.Register),
    re_path("make-transaction/", views.MakeTransaction),
    re_path("apply-loan/", views.ApplyLoan),
    re_path("financial-history/", views.FinancialHistory),
    path("transactions-for-user/<int:identification>/", views.TransactionForUser.as_view(), name="transactions-for-user"),
    path("loans-for-user/<int:identification>/", views.LoanForUser.as_view(), name="loans-for-user"),
]
