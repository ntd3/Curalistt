import re 
from django.db import models
from django.utils.text import slugify
from django.conf import settings

def extract_youtube_id(url: str) -> str:
    patterns = [
        r"(?:|\/embed\/|\/shorts\/|youtu\.be\/)([0-9A-Za-z_-]{11})",

    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return ""

class Course(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="courses",null=True,blank=True,)
    title = models.CharField(max_length=120)
    tag = models.CharField(max_length=40, default="General")
    description = models.TextField(blank=True)
    slug = models.SlugField(unique=True, blank=True)
    upvotes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or "course"
            slug = base
            counter = 1
            while Course.objects.filter(slug=slug).exists():
                slug = f"{base}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args,**kwargs)

    def __str__(self):
        return self.title

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=140)
    url = models.URLField()
    note = models.CharField(max_length=240, blank=True)
    youtube_id = models.CharField(max_length=20, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order","id"]
    def save(self, *args,**kwargs):
        self.youtube_id = extract_youtube_id(self.url)
        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.course.title} - {self.title}"

class CourseVote(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course,on_delete=models.CASCADE, related_name="votes")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user","course"], name="unique_user_course_vote")
        ]

class LessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="completions")
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user","lesson"], name="unique_user_lesson_progress")
        
        ]