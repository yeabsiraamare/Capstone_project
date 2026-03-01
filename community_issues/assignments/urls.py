from django.urls import path
from .views import (
    AssignmentCreateView, AssignmentDetailView,
    WorkerAssignmentsView, AssignmentUpdateView
)

urlpatterns = [
    path('issues/<int:issue_id>/assign/', AssignmentCreateView.as_view(), name='assignment-create'),
    path('<int:pk>/', AssignmentDetailView.as_view(), name='assignment-detail'),
    path('<int:pk>/update/', AssignmentUpdateView.as_view(), name='assignment-update'),
    path('worker/assigned/', WorkerAssignmentsView.as_view(), name='worker-assignments'),
]