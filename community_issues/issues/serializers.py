from rest_framework import serializers
from .models import Issue
from users.serializers import UserSerializer

class IssueSerializer(serializers.ModelSerializer):
    created_by_details = UserSerializer(source='created_by', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = Issue
        fields = [
            'id', 'title', 'description', 'category', 'category_display',
            'location', 'latitude', 'longitude', 'photo', 'status',
            'status_display', 'created_by', 'created_by_details',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_by', 'created_at', 'updated_at']

class IssueCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Issue
        fields = [
            'title', 'description', 'category', 'location',
            'latitude', 'longitude', 'photo'
        ]