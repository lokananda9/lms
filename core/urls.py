from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    login_view, register_view, logout_view,
    management_dashboard, student_dashboard, course_assignments, submit_assignment,
    CourseViewSet, AssignmentViewSet, SubmissionViewSet
)

router = DefaultRouter()
router.register('courses', CourseViewSet)
router.register('assignments', AssignmentViewSet)
router.register('submissions', SubmissionViewSet)

urlpatterns = [
    path('', login_view, name='login'),
    path('register/', register_view),
    path('logout/', logout_view, name='logout'),
    path('management/', management_dashboard, name='management'),
    path('student/', student_dashboard, name='student'),
    path('course/<int:course_id>/assignments/', course_assignments),
    path('assignment/<int:assignment_id>/submit/', submit_assignment),
    path('api/', include(router.urls)),
]
