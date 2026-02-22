from django.urls import path
from .views import (
    CreateComplaintView,
    MyComplaintsView,
    ComplaintDetailView,
    AllComplaintsView,
    UpdateComplaintByAdminView,
)

urlpatterns = [
    path("create/", CreateComplaintView.as_view()),
    path("my/", MyComplaintsView.as_view()),
    path("all/", AllComplaintsView.as_view()),
    path("<uuid:pk>/", ComplaintDetailView.as_view()),
    path("admin/update/<uuid:pk>/", UpdateComplaintByAdminView.as_view()),
]