from django.urls import path
from .views import IssueListCreateView, IssueDetailView, IssueStatusUpdateView

urlpatterns = [
    path('', IssueListCreateView.as_view(), name='issue-list'),
    path('<int:pk>/', IssueDetailView.as_view(), name='issue-detail'),
    path('<int:pk>/status/', IssueStatusUpdateView.as_view(), name='issue-status-update'),
]