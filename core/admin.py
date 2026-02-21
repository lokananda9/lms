from django.contrib import admin
from .models import User, Course, Assignment, Submission

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'role')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    filter_horizontal = ('students',)

admin.site.register(Assignment)
admin.site.register(Submission)
