from django import forms
from .models import Task, Comment

class TaskForm(forms.ModelForm):

    deadline = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}), required=False)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control mb-3'
            field.widget.attrs['placeholder'] = field.label
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority', 'deadline']