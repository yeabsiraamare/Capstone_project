from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Assignment
from issues.models import Issue
from users.models import User
from .serializers import AssignmentSerializer, AssignmentCreateSerializer, AssignmentUpdateSerializer
from users.permissions import IsAdmin, IsWorker

class AssignmentCreateView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request, issue_id):
        print(f"📝 Assignment attempt for issue {issue_id} by {request.user.username}")
        
        issue = get_object_or_404(Issue, pk=issue_id)
        
        # Check if issue already assigned
        if hasattr(issue, 'assignment'):
            print("❌ Issue already assigned")
            return Response(
                {'error': 'Issue already assigned to a worker'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Get worker ID from request
        worker_id = request.data.get('worker')
        notes = request.data.get('notes', '')
        
        print(f"Worker ID: {worker_id}, Notes: {notes}")
        
        if not worker_id:
            return Response(
                {'error': 'Worker ID is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            worker = User.objects.get(id=worker_id, role='worker')
            print(f"Found worker: {worker.username}")
        except User.DoesNotExist:
            print(f"Worker with ID {worker_id} not found")
            return Response(
                {'error': 'Worker not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Create assignment
        assignment = Assignment.objects.create(
            issue=issue,
            worker=worker,
            assigned_by=request.user,
            notes=notes
        )
        
        # Update issue status
        issue.status = 'in_progress'
        issue.save()
        
        print(f"✅ Assignment created: {assignment.id}")
        
        serializer = AssignmentSerializer(assignment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class AssignmentDetailView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer

class WorkerAssignmentsView(generics.ListAPIView):
    permission_classes = [IsAuthenticated, IsWorker]
    serializer_class = AssignmentSerializer

    def get_queryset(self):
        return Assignment.objects.filter(worker=self.request.user)

class AssignmentUpdateView(APIView):
    permission_classes = [IsAuthenticated, IsWorker]

    def patch(self, request, pk):
        assignment = get_object_or_404(Assignment, pk=pk)
        
        # Verify worker owns this assignment
        if assignment.worker != request.user:
            return Response(
                {'error': 'Not authorized to update this assignment'},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = AssignmentUpdateSerializer(assignment, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            
            # If resolution photo or notes uploaded, mark as resolved
            if request.data.get('resolution_photo') or request.data.get('resolution_notes'):
                assignment.complete()
            
            return Response(AssignmentSerializer(assignment).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)