from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404

from Crudoperations.forms import StudentForm
from Crudoperations.models import Student


# Check if user is admin/staff
def is_admin(user):
    return user.is_authenticated and user.is_staff


# ============================
# CRUD VIEWS (Admin Only)
# ============================

@login_required
@user_passes_test(is_admin)
def index(request):
    students = Student.objects.all()
    return render(request, 'index.html', {'students': students})


@login_required
@user_passes_test(is_admin)
def create_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm()
    return render(request, 'studentform.html', {'form': form})


@login_required
@user_passes_test(is_admin)
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm(instance=student)

    return render(request, 'studentform.html', {'form': form})


@login_required
@user_passes_test(is_admin)
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('index')


# ============================
# AUTHENTICATION
# ============================

def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.is_staff:
                return redirect('index')   # admin dashboard

            return redirect('user_dashboard')  # normal user

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})



# USER DASHBOARD (Logged in users only)


@login_required
def user_dashboard(request):
    return render(request, 'user_dashboard.html')


#
# LOGOUT


def logout_user(request):
    logout(request)
    return redirect('login')


def home(request):
    return render(request, 'home.html')
