from django.urls import path 
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_course, name="create_course"),
    path("c/<slug:slug>/", views.course_detail, name="course_detail"),
    path("c/<slug:slug>/upvote/", views.toggle_upvote, name="upvote_course"),
    path("signup/", views.signup, name="signup"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="core/auth_form.html",
            extra_context={"title":"Log In"},
        ),
        name="login",

    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("c/<slug:slug>/delete/", views.delete_course, name="delete_course"),
    path("lesson/<int:lesson_id>/toggle/", views.toggle_lesson_progress, name="toggle_lesson_progress"),

]