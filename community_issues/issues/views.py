from rest_framework import status, generics, filters
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Issue
from .serializers import IssueSerializer, IssueCreateUpdateSerializer
from assignments.models import Assignment
from users.permissions import IsResident, IsWorker, IsAdmin

class IssueListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'category']
    search_fields = ['title', 'description', 'location']
    ordering_fields = ['created_at', 'updated_at', 'title']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Issue.objects.all()
        elif user.role == 'worker':
            # Workers see issues assigned to them
            assigned_issues = Assignment.objects.filter(worker=user).values_list('issue_id', flat=True)
            return Issue.objects.filter(id__in=assigned_issues)
        else:
            # Residents see their own issues
            return Issue.objects.filter(created_by=user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return IssueCreateUpdateSerializer
        return IssueSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class IssueDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Issue.objects.all()

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return IssueCreateUpdateSerializer
        return IssueSerializer

    def get_permissions(self):
        if self.request.method == 'DELETE':
            self.permission_classes = [IsAuthenticated, IsAdmin]
        elif self.request.method in ['PUT', 'PATCH']:
            # Only creator or admin can update
            self.permission_classes = [IsAuthenticated]
        return super().get_permissions()

    def perform_update(self, serializer):
        issue = self.get_object()
        if self.request.user != issue.created_by and self.request.user.role != 'admin':
            self.permission_denied(self.request)
        serializer.save()

class IssueStatusUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            issue = Issue.objects.get(pk=pk)
        except Issue.DoesNotExist:
            return Response({'error': 'Issue not found'}, status=status.HTTP_404_NOT_FOUND)

        # Check permissions
        if request.user.role == 'worker':
            # Worker can only update assigned issues
            if not Assignment.objects.filter(issue=issue, worker=request.user).exists():
                return Response({'error': 'Not authorized to update this issue'}, 
                              status=status.HTTP_403_FORBIDDEN)
        elif request.user.role != 'admin' and request.user != issue.created_by:
            return Response({'error': 'Not authorized'}, status=status.HTTP_403_FORBIDDEN)

        new_status = request.data.get('status')
        if new_status not in dict(Issue.STATUS_CHOICES):
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)

        issue.status = new_status
        issue.save()

        # If issue is resolved, update assignment completed_at
        if new_status == 'resolved':
            try:
                assignment = Assignment.objects.get(issue=issue)
                assignment.complete()
            except Assignment.DoesNotExist:
                pass

        serializer = IssueSerializer(issue)
        return Response(serializer.data)