from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from issues.models import Issue
from assignments.models import Assignment
from django.db.models import Count, Q
from users.models import User

@login_required
def dashboard(request):
    context = {}
    
    if request.user.role == 'admin':
        # Admin dashboard stats
        context['total_issues'] = Issue.objects.count()
        context['pending_count'] = Issue.objects.filter(status='pending').count()
        context['in_progress_count'] = Issue.objects.filter(status='in_progress').count()
        context['resolved_count'] = Issue.objects.filter(status='resolved').count()
        context['workers'] = User.objects.filter(role='worker')
        
    elif request.user.role == 'worker':
        # Worker dashboard stats
        assigned_issues = Assignment.objects.filter(worker=request.user)
        context['total_issues'] = assigned_issues.count()
        context['pending_count'] = Issue.objects.filter(
            assignment__worker=request.user, 
            status='pending'
        ).count()
        context['in_progress_count'] = Issue.objects.filter(
            assignment__worker=request.user, 
            status='in_progress'
        ).count()
        context['resolved_count'] = Issue.objects.filter(
            assignment__worker=request.user, 
            status='resolved'
        ).count()
        
    else:
        # Resident dashboard stats
        user_issues = Issue.objects.filter(created_by=request.user)
        context['total_issues'] = user_issues.count()
        context['pending_count'] = user_issues.filter(status='pending').count()
        context['in_progress_count'] = user_issues.filter(status='in_progress').count()
        context['resolved_count'] = user_issues.filter(status='resolved').count()
    
    return render(request, 'dashboard/home.html', context)