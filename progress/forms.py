from django import forms
from .models import Category, Exercises


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']


class ExercisesForm(forms.ModelForm):
    class Meta:
        model = Exercises
        fields = ['category', 'name']