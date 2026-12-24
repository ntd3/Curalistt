from django import forms
from .models import Course

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title","tag","description"]

    def clean_tag(self):
        tag = (self.cleaned_data.get("tag") or "General").strip()
        return tag or "General"