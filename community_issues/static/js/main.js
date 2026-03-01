// Global AJAX setup for CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const csrftoken = getCookie('csrftoken');

// Handle form submissions with AJAX
$(document).on('submit', '.ajax-form', function(e) {
    e.preventDefault();
    
    const form = $(this);
    const url = form.attr('action');
    const method = form.attr('method') || 'POST';
    
    $.ajax({
        url: url,
        method: method,
        headers: {'X-CSRFToken': csrftoken},
        data: new FormData(this),
        processData: false,
        contentType: false,
        success: function(response) {
            if (response.message) {
                showAlert('success', response.message);
            }
            if (response.redirect) {
                setTimeout(() => {
                    window.location.href = response.redirect;
                }, 1500);
            }
        },
        error: function(xhr) {
            const errors = xhr.responseJSON;
            let errorMessage = 'An error occurred. Please try again.';
            
            if (errors && typeof errors === 'object') {
                errorMessage = Object.values(errors).flat().join('<br>');
            }
            
            showAlert('danger', errorMessage);
        }
    });
});

// Show alert messages
function showAlert(type, message) {
    const alertHtml = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    $('.messages-container').html(alertHtml);
    
    // Auto dismiss after 5 seconds
    setTimeout(() => {
        $('.alert').alert('close');
    }, 5000);
}

// Image preview before upload
function readURL(input, previewId) {
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        
        reader.onload = function(e) {
            $(previewId).attr('src', e.target.result).show();
        }
        
        reader.readAsDataURL(input.files[0]);
    }
}

// Confirm delete actions
function confirmDelete(message = 'Are you sure you want to delete this item?') {
    return confirm(message);
}

// Format date
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Load issues with filters
function loadIssues(filters = {}) {
    $('#loading-spinner').show();
    
    let queryString = $.param(filters);
    $.ajax({
        url: `/api/issues/?${queryString}`,
        method: 'GET',
        headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
        },
        success: function(response) {
            displayIssues(response.results || response);
            updatePagination(response);
            $('#loading-spinner').hide();
        },
        error: function(xhr) {
            showAlert('danger', 'Failed to load issues');
            $('#loading-spinner').hide();
        }
    });
}

// Display issues in the list
function displayIssues(issues) {
    const container = $('#issues-container');
    container.empty();
    
    if (issues.length === 0) {
        container.html(`
            <div class="text-center py-5">
                <i class="fas fa-clipboard-list fa-3x text-muted mb-3"></i>
                <h5 class="text-muted">No issues found</h5>
                <p class="text-muted">Be the first to report an issue!</p>
                <a href="/issues/create/" class="btn btn-primary mt-2">
                    <i class="fas fa-plus me-2"></i>Report Issue
                </a>
            </div>
        `);
        return;
    }
    
    issues.forEach(issue => {
        const statusClass = getStatusClass(issue.status);
        const issueCard = `
            <div class="col-md-6 col-lg-4 mb-4">
                <div class="card h-100">
                    ${issue.photo ? `
                        <img src="${issue.photo}" class="card-img-top" alt="${issue.title}" style="height: 200px; object-fit: cover;">
                    ` : `
                        <div class="card-img-top bg-light d-flex align-items-center justify-content-center" style="height: 200px;">
                            <i class="fas fa-image fa-3x text-muted"></i>
                        </div>
                    `}
                    <div class="card-body">
                        <div class="d-flex justify-content-between align-items-start mb-2">
                            <h5 class="card-title mb-0">${issue.title}</h5>
                            <span class="badge ${statusClass}">${issue.status_display}</span>
                        </div>
                        <p class="card-text text-muted small">
                            <i class="fas fa-map-marker-alt me-1"></i>${issue.location}
                        </p>
                        <p class="card-text">${issue.description.substring(0, 100)}${issue.description.length > 100 ? '...' : ''}</p>
                        <div class="d-flex justify-content-between align-items-center mt-3">
                            <small class="text-muted">
                                <i class="fas fa-user me-1"></i>${issue.created_by_details?.username || 'Unknown'}
                            </small>
                            <small class="text-muted">
                                <i class="fas fa-calendar me-1"></i>${formatDate(issue.created_at)}
                            </small>
                        </div>
                    </div>
                    <div class="card-footer bg-transparent">
                        <a href="/issues/${issue.id}/" class="btn btn-outline-primary btn-sm w-100">
                            <i class="fas fa-eye me-2"></i>View Details
                        </a>
                    </div>
                </div>
            </div>
        `;
        container.append(issueCard);
    });
}

// Get status badge class
function getStatusClass(status) {
    const classes = {
        'pending': 'badge-pending',
        'in_progress': 'badge-in-progress',
        'resolved': 'badge-resolved',
        'rejected': 'badge-rejected'
    };
    return classes[status] || 'badge-secondary';
}

// Initialize image preview on file input
$(document).ready(function() {
    $('input[type="file"]').change(function() {
        const previewId = $(this).data('preview');
        if (previewId) {
            readURL(this, previewId);
        }
    });
    
    // Load issues on dashboard pages
    if ($('#issues-container').length) {
        loadIssues();
    }
    
    // Handle filter form submission
    $('#filter-form').submit(function(e) {
        e.preventDefault();
        const filters = $(this).serialize();
        loadIssues(filters);
    });
    
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});

// Check if user is logged in on every page
$(document).ready(function() {
    // Check if we have a token
    const token = localStorage.getItem('access_token');
    
    // If we're on a page that requires login and no token, redirect to login
    const publicPages = ['/login/', '/register/'];
    const currentPath = window.location.pathname;
    
    if (!token && !publicPages.includes(currentPath)) {
        window.location.href = '/login/';
    }
});

// Function to make authenticated API calls
function apiCall(url, method = 'GET', data = null) {
    const token = localStorage.getItem('access_token');
    
    return new Promise((resolve, reject) => {
        $.ajax({
            url: url,
            method: method,
            headers: {
                'Authorization': `Bearer ${token}`,
                'X-CSRFToken': getCookie('csrftoken')
            },
            data: data,
            success: resolve,
            error: function(xhr) {
                if (xhr.status === 401) {
                    // Token expired or invalid - redirect to login
                    localStorage.removeItem('access_token');
                    localStorage.removeItem('refresh_token');
                    window.location.href = '/login/';
                }
                reject(xhr);
            }
        });
    });
}