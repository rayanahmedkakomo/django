from django.shortcuts import render, redirect
from .models import Task

def home(request):
    if request.method == 'POST':
        title = request.POST['title']
        if title.strip():  # Only create if not empty
            Task.objects.create(title=title)
        return redirect('home')  # Refresh the page

    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'todo/index.html', {'tasks': tasks})