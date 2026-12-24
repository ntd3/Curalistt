from django.contrib import admin
from .models import Course,Lesson

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title","tag","upvotes","created_at")
    inlines = [LessonInline]
