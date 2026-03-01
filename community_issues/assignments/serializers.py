from rest_framework import serializers
from .models import Assignment
from issues.serializers import IssueSerializer
from users.serializers import UserSerializer

class AssignmentSerializer(serializers.ModelSerializer):
    issue_details = IssueSerializer(source='issue', read_only=True)
    worker_details = UserSerializer(source='worker', read_only=True)
    assigned_by_details = UserSerializer(source='assigned_by', read_only=True)

    class Meta:
        model = Assignment
        fields = [
            'id', 'issue', 'issue_details', 'worker', 'worker_details',
            'assigned_by', 'assigned_by_details', 'assigned_at',
            'completed_at', 'notes', 'resolution_notes', 'resolution_photo'
        ]
        read_only_fields = ['assigned_by', 'assigned_at']

class AssignmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = ['issue', 'worker', 'notes']

class AssignmentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = ['resolution_notes', 'resolution_photo']