from django.urls import path
from .views import PaymentListCreateView, PaymentDetailView

urlpatterns = [
    path("", PaymentListCreateView.as_view()),
    path("<int:pk>/", PaymentDetailView.as_view()),
]