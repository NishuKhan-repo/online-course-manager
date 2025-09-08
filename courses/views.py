from django.shortcuts import render
from .models import Course
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def instructor_dashboard(request):
    # if not request.users.is_instructor:
    #     return render(request, 'courses/not_authorized.html')
    courses = Course.objects.filter(instructor=request.user)
    return render(request, 'courses/instructor_dashboard.html', {'courses': courses})

@login_required
def student_dashboard(request):
    # if not request.users.is_student:
    #     return render(request, 'courses/not_authorized.html')
    enrollments = request.user.enrollments.all()
    return render(request, 'courses/student_dashboard.html', {'enrollments': enrollments})

def home(request):
    return render(request, 'index.html')
