from django.urls import path, include
from . import views
from rest_framework import routers
from rest_framework.routers import DefaultRouter

router = routers.DefaultRouter()
router.register(r"users", views.UserView, "users")
router.register(r"transactions", views.TransactionView, "transactions")
router.register(r"info-loan", views.InfoloanView, "info-loan")
router.register(r"loans", views.LoanView, "loans")
router.register(r"historys", views.HistoryView, "historys")
urlpatterns = [
    path('api/', include(router.urls))
]