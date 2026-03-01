from django.urls import path
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

# Simple view for issues list
@login_required
def issue_list(request):
    return render(request, 'issues/list.html')

# Simple view for issue detail
@login_required
def issue_detail(request, pk):
    return render(request, 'issues/detail.html', {'issue_id': pk})

urlpatterns = [
    path('', issue_list, name='issue-list'),
    path('<int:pk>/', issue_detail, name='issue-detail'),
]