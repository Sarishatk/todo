from django import forms
from todo_list.models import Task

class todoform(forms.ModelForm):

    class Meta:

        model = Task

        fields = ['task','is_completed','priority']