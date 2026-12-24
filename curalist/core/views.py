from django.db.models import F 
from django.shortcuts import get_object_or_404, redirect, render
from .models import Course, Lesson
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count 
from django.http import HttpResponseForbidden, JsonResponse
from django.views.decorators.http import require_POST
from .forms import CourseForm
from .models import CourseVote, LessonProgress

def home(request):
    tag_filter = request.GET.get("tag","").strip()
    courses = (
        Course.objects.annotate(vote_count=Count("votes", distinct=True))
        .select_related("author")
        .prefetch_related("lessons")
        .order_by("-vote_count","-created_at")
        )
    if tag_filter:
        courses = courses.filter(tag__iexact=tag_filter)

    tags = (
        Course.objects.values_list("tag", flat=True)
        .distinct()
        .order_by("tag")
    )
    voted_course_ids = set()
    if request.user.is_authenticated:
        voted_course_ids = set(
            CourseVote.objects.filter(user=request.user).values_list("course_id", flat=True)
        )
    return render(request, "core/home.html", {
        "courses":courses,
        "tags":tags,
        "active_tag":tag_filter,
        "voted_course_ids": voted_course_ids,
    })
@login_required
def create_course(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        tag = request.POST.get("tag", "General").strip() or "General"
        description = request.POST.get("description", "").strip()
        lesson_titles = request.POST.getlist("lesson_title")
        lesson_urls = request.POST.getlist("lesson_url")
        lesson_notes = request.POST.getlist("lesson_note")

        if title and any(u.strip() for u in lesson_urls ):
            course = Course.objects.create (
                author=request.user,
                title = title,
                tag = tag,
                description = description,
            )
            order = 1
            for l_title, l_url, l_note in zip(lesson_titles,lesson_urls, lesson_notes):
                l_url = l_url.strip()
                if not l_url:
                    continue
                Lesson.objects.create(
                    course=course,
                    title=l_title.strip() or f"Lesson {order}",
                    url=l_url,
                    note=l_note.strip(),
                    order=order,
                )
                order += 1
            return redirect("course_detail", slug=course.slug)
        return render(request, "core/create.html", {"error":"Please enter a course title and at least one valid link."})

    return render(request, "core/create.html")

def course_detail(request,slug):
    course = get_object_or_404(
        Course.objects.annotate(vote_count=Count("votes", distinct=True))
        .select_related("author")
        .prefetch_related("lessons"),
        slug=slug,
        )
    has_voted = False
    completed_lesson_ids = set()
    if request.user.is_authenticated:
        has_voted = CourseVote.objects.filter(user=request.user, course=course).exists()
        completed_lesson_ids = set(
            LessonProgress.objects.filter(
                user=request.user, lesson__course=course
            ).values_list("lesson_id", flat=True)
        )
    return render(request, "core/detail.html",{"course":course, "has_voted": has_voted, "completed_lesson_ids":completed_lesson_ids, }, )
def signup(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "core/auth_form.html", {"form": form, "title": "Create Account"})

@login_required
@require_POST
def toggle_upvote(request, slug):
    course = get_object_or_404(Course, slug=slug)
    vote, created = CourseVote.objects.get_or_create(user=request.user, course=course)
    if not created:
        vote.delete()
    return redirect(request.META.get("HTTP_REFERER","home"))

@login_required
@require_POST
def toggle_lesson_progress(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    progress, created = LessonProgress.objects.get_or_create(
        user=request.user, lesson=lesson
    )
    if not created:
        progress.delete()
    total = lesson.course.lessons.count()
    done = LessonProgress.objects.filter(
        user=request.user, lesson__course=lesson.course
    ).count()
    return JsonResponse({"completed": created, "done": done, "total": total})

@login_required
@require_POST
def delete_course(request,slug):
    course = get_object_or_404(Course, slug=slug)
    if course.author != request.user:
        return HttpResponseForbidden("You can only delete your own courses.")
    course.delete()
    return redirect("home")
