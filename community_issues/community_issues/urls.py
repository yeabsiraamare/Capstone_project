"""
URL configuration for community_issues project.
"""
from issues import views_html
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from users.views_dashboard import dashboard
from django.contrib.auth import views as auth_views
from users.views import RegisterView, LoginView, UserProfileView
from issues.views import IssueListCreateView, IssueDetailView, IssueStatusUpdateView
from assignments.views import (
    AssignmentCreateView, AssignmentDetailView,
    WorkerAssignmentsView, AssignmentUpdateView
)

schema_view = get_schema_view(
    openapi.Info(
        title="Community Issue Reporting API",
        default_version='v1',
        description="API for reporting and managing community issues",
        contact=openapi.Contact(email="your-email@example.com"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

# Frontend URLs
frontend_urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('dashboard/', dashboard, name='dashboard'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    
    # Issue HTML views
    path('issues/', views_html.issue_list, name='issue-list'),
    path('issues/create/', views_html.issue_create, name='issue-create'),
    path('issues/<int:pk>/', views_html.issue_detail, name='issue-detail'),
    
    # Worker frontend URLs
    path('worker/assignments/', views_html.worker_assignments, name='worker-assignments'),
]

# API URLs
api_urlpatterns = [
    path('api/auth/', include('users.urls')),
    path('api/issues/', include('issues.urls')),
    path('api/assignments/', include('assignments.urls')),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Frontend URLs
    path('', include(frontend_urlpatterns)),
    
    # API URLs
    path('', include(api_urlpatterns)),
    
    # API Documentation
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)