from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Task

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("task_list")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})

class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = "task_list.html"
    paginate_by = 10

    def get_queryset(self):
        qs = Task.objects.filter(owner=self.request.user)
        done = self.request.GET.get("done")
        search = self.request.GET.get("search")
        if done in ["true", "false"]:
            qs = qs.filter(done=(done == "true"))
        if search:
            qs = qs.filter(title__icontains=search)
        return qs

class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = "task_detail.html"
    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    fields = ["title", "description", "done", "due_date"]
    template_name = "task_form.html"
    success_url = reverse_lazy("task_list")
    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    fields = ["title", "description", "done", "due_date"]
    template_name = "task_form.html"
    success_url = reverse_lazy("task_list")
    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = "task_confirm_delete.html"
    success_url = reverse_lazy("task_list")
    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)
