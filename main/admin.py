from django.contrib import admin
from .models import Course, Student


class StudentInline(admin.TabularInline):
    model = Student
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'created', 'student_count')
    inlines = [StudentInline]

    def student_count(self, obj):
        return obj.students.count()
    student_count.short_description = 'Studentlar soni'


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'course', 'age', 'email')
    list_filter = ('course',)
    search_fields = ('full_name', 'email')
