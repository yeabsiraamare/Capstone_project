from django.db import models
from django.conf import settings
from issues.models import Issue
from django.utils import timezone

class Assignment(models.Model):
    issue = models.OneToOneField(Issue, on_delete=models.CASCADE, related_name="assignment")
    worker = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="assignments",
        limit_choices_to={'role': 'worker'}
    )
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="assigned_issues"
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    resolution_notes = models.TextField(blank=True)
    resolution_photo = models.ImageField(upload_to="resolutions/", null=True, blank=True)

    def __str__(self):
        return f"{self.issue.title} → {self.worker.username}"

    def complete(self):
        self.completed_at = timezone.now()
        self.issue.status = 'resolved'
        self.issue.save()
        self.save()

    class Meta:
        ordering = ['-assigned_at']