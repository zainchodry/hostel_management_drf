from django.urls import path
from .views import AllocationListCreateView, AllocationDetailView

urlpatterns = [
    path("", AllocationListCreateView.as_view()),
    path("<int:pk>/", AllocationDetailView.as_view()),
]