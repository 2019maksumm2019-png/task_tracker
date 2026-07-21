from django.shortcuts import render
from django.urls import reverse_lazy

from .forms import TaskForm, RegistrationForm
from .models import Task, Comment   
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from .mixins import UserIsAuthorOrExecutorMixin

class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'task_list.html'
    context_object_name = 'tasks'

def get_queryset(self):
        tasts = Task.objects.filter(Q(author=self.request.user) | Q(executors=self.request.user))
        return tasts.order_by('status', 'priority', 'deadline') 

class TaskDetailView(LoginRequiredMixin, UserIsAuthorOrExecutorMixin, DetailView):
    model = Task
    template_name = 'task_detail.html'
    context_object_name = 'task'

    def post(self, request, *args, **kwargs):
        task = self.get_object()
        content = request.POST.get('content')
        if content:
            task.comments.create(author=request.user, content=content)
        return self.get(request, *args, **kwargs)


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'task_form.html'
    success_url = reverse_lazy('task_list')
    form_class = TaskForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class TaskUpdateView(LoginRequiredMixin, UserIsAuthorOrExecutorMixin , UpdateView):
    model = Task
    template_name = 'task_form.html'
    success_url = reverse_lazy('task_list')
    form_class = TaskForm

class TaskDeleteView(LoginRequiredMixin, UserIsAuthorOrExecutorMixin, DeleteView):
    model = Task
    template_name = 'task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

class CommentDeleteView(LoginRequiredMixin, DeleteView):
    model = Comment
    template_name = 'comment_confirm_delete.html'

    def get_success_url(self):
        return reverse_lazy('task_detail', kwargs={'pk': self.object.task.pk})

class CustomLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

class CustomLogoutView(LoginRequiredMixin, LogoutView):
    next_page = reverse_lazy('login')

class Register_view(CreateView):
    model = User
    template_name = 'register.html'
    success_url = reverse_lazy('login')
    form_class = RegistrationForm