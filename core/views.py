from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model, logout
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
from .models import Course, Assignment, Submission
from .serializers import CourseSerializer, AssignmentSerializer, SubmissionSerializer

User = get_user_model()

def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            if user.role == 'student':
                return redirect('student')
            return redirect('management')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def register_view(request):
    if request.method == "POST":
        user = User.objects.create(
            username=request.POST['username'],
            email=request.POST['email'],
            role=request.POST['role']
        )
        user.set_password(request.POST['password'])
        user.save()
        return redirect('login')
    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def management_dashboard(request):
    return render(request, 'management_dashboard.html')

@login_required
def student_dashboard(request):
    courses = Course.objects.filter(students=request.user)
    return render(request, 'student_dashboard.html', {
        'courses': courses
    })

@login_required
def course_assignments(request, course_id):
    if not Course.objects.filter(id=course_id, students=request.user).exists():
        return redirect('student')
    assignments = Assignment.objects.filter(course_id=course_id)
    return render(request, 'assignments.html', {
        'assignments': assignments
    })

@login_required
def submit_assignment(request, assignment_id):
    assignment = Assignment.objects.get(id=assignment_id)
    if request.user not in assignment.course.students.all():
        return redirect('student')
    if request.method == "POST":
        Submission.objects.create(
            assignment_id=assignment_id,
            student=request.user,
            answer=request.POST['answer']
        )
    return redirect('student')

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer

class SubmissionViewSet(viewsets.ModelViewSet):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer
