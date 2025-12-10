from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView
from .models import Job
from .forms import JobForm
from django.contrib.auth.decorators import login_required

class HomeView(ListView):
    model = Job
    template_name = 'main/index.html'  
    context_object_name = 'jobs'
    paginate_by = 6
    
    def get_queryset(self):
        return Job.objects.filter(is_active=True).order_by('-created_at')

class JobDetailView(DetailView):
    model = Job
    template_name = 'main/detail.html'  
    context_object_name = 'job'

@login_required
def add_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = JobForm()
    
    return render(request, 'main/job.html', {'form': form})