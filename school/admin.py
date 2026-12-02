
from django.contrib import admin
from .models import (
    FieldOfStudy,
    Grade,
    Classroom,
    Subject,
    StudentProfile,
    TeacherProfile,
    Assignment,
    WeeklySchedule,
    SchoolAnnouncement,
    GradeRecord,
)


@admin.register(FieldOfStudy)
class FieldOfStudyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('level',)


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name', 'grade', 'field', 'academic_year')
    list_filter = ('grade', 'field', 'academic_year')
    search_fields = ('name',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'grade', 'field')
    list_filter = ('grade', 'field')
    search_fields = ('name',)


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_number', 'classroom')
    list_filter = ('classroom',)
    search_fields = (
        'user__username',
        'user__first_name',
        'user__last_name',
        'student_number',
    )


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = ('user',)
    filter_horizontal = ('subjects', 'classrooms')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'classroom', 'subject', 'teacher', 'due_date')
    list_filter = ('classroom', 'subject')
    search_fields = ('title', 'description')


@admin.register(WeeklySchedule)
class WeeklyScheduleAdmin(admin.ModelAdmin):
    list_display = (
        'classroom', 'weekday', 'subject',
        'teacher', 'start_time', 'end_time',
    )
    list_filter = ('classroom', 'weekday')


@admin.register(SchoolAnnouncement)
class SchoolAnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'classroom', 'author', 'is_published', 'created_at')
    list_filter = ('is_published', 'classroom')
    search_fields = ('title', 'content')


@admin.register(GradeRecord)
class GradeRecordAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'teacher', 'score', 'created_at')
    list_filter = ('subject', 'teacher')
    search_fields = (
        'student__user__first_name',
        'student__user__last_name',
        'student__user__username',
    )
