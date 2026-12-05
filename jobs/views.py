from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Job, Application
from .forms import RegisterForm, JobForm, ApplicationForm

# MVT-architecture

def register(request):
    form = RegisterForm()

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('user_login')

    return render(request, "register.html", {"form": form})


def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_staff:
                return redirect('manage_jobs')

            return redirect('job_list')

        return HttpResponse("Invalid username or password")

    return render(request, "login.html")


def user_logout(request):
    logout(request)
    return redirect('user_login')


def job_list(request):
    search = request.GET.get('search')

    if search:
        jobs = Job.objects.filter(
            Q(title__icontains=search) |
            Q(company__icontains=search) |
            Q(location__icontains=search) |
            Q(description__icontains=search)
        )
    else:
        jobs = Job.objects.all()

    return render(request, "job_list.html", {"jobs": jobs})


def job_detail(request, id):
    job = Job.objects.get(id=id)
    return render(request, "job_detail.html", {"job": job})


@login_required
def apply_job(request, id):
    job = Job.objects.get(id=id)

    if Application.objects.filter(user=request.user, job=job).exists():
        return HttpResponse("You have already applied for this job")

    form = ApplicationForm()

    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.job = job
            application.save()
            return redirect('my_applications')

    return render(request, "apply.html", {"form": form, "job": job})


@login_required
def my_applications(request):
    applications = Application.objects.filter(user=request.user)
    return render(request, "my_applications.html", {"applications": applications})


def manage_jobs(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('user_login')

    jobs = Job.objects.all()
    return render(request, "manage_jobs.html", {"jobs": jobs})


def add_job(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('user_login')

    form = JobForm()

    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_jobs')

    return render(request, "add_job.html", {"form": form})


def edit_job(request, id):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('user_login')

    job = Job.objects.get(id=id)
    form = JobForm(instance=job)

    if request.method == "POST":
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('manage_jobs')

    return render(request, "edit_job.html", {"form": form})


def delete_job(request, id):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('user_login')

    job = Job.objects.get(id=id)
    job.delete()
    return redirect('manage_jobs')


def view_applications(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('user_login')

    applications = Application.objects.all()
    return render(request, "view_applications.html", {"applications": applications})