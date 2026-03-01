from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from issues.models import Issue
from users.models import User

@login_required(login_url='/login/')
def issue_list(request):
    """HTML view for listing issues"""
    return render(request, 'issues/list.html')

@login_required(login_url='/login/')
def issue_detail(request, pk):
    """HTML view for issue details"""
    issue = get_object_or_404(Issue, pk=pk)
    
    # Get all workers for assignment dropdown (only for admin)
    workers = None
    if request.user.role == 'admin':
        workers = User.objects.filter(role='worker')
        print(f"🔍 Found {workers.count()} workers for assignment")
        for worker in workers:
            print(f"  - {worker.username} (ID: {worker.id})")
    
    return render(request, 'issues/detail.html', {
        'issue': issue,
        'workers': workers
    })

@login_required(login_url='/login/')
def issue_create(request):
    """HTML view for creating issues"""
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        category = request.POST.get('category')
        location = request.POST.get('location')
        photo = request.FILES.get('photo')
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')
        
        if title and description and category and location:
            issue = Issue.objects.create(
                title=title,
                description=description,
                category=category,
                location=location,
                photo=photo,
                latitude=latitude if latitude else None,
                longitude=longitude if longitude else None,
                created_by=request.user
            )
            messages.success(request, 'Issue reported successfully!')
            return redirect(f'/issues/{issue.id}/')
        else:
            messages.error(request, 'Please fill in all required fields')
    
    return render(request, 'issues/create.html')

@login_required(login_url='/login/')
def worker_assignments(request):
    """HTML view for worker assignments"""
    print(f"🔍 Current user: {request.user.username}, Role: {request.user.role}")
    
    # Check if user is a worker
    if request.user.role != 'worker':
        messages.error(request, f'Access denied. You are logged in as {request.user.username} with role {request.user.role}')
        return redirect('dashboard')
    
    return render(request, 'worker/assignments.html')