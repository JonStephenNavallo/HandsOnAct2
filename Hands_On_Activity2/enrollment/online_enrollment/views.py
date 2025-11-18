from django.shortcuts import render
from .models import account, student_detail, department, instructor, subject
from .forms import AccountForm, StDetailForm, InstructorForm, LoginForm, RegisterForm


def account_list(request):
    accounts = account.objects.all()
    return render(request, 'account_list.html', {'accounts': accounts})

def student_detail_list(request):
    student_details = student_detail.objects.all()
    return render(request, 'student_detail_list.html', {'student_details': student_details})

def department_list(request):
    departments = department.objects.all()
    return render(request, 'department_list.html', {'departments': departments})

def instructor_list(request):
    instructors = instructor.objects.all()
    return render(request, 'instructor_list.html', {'instructors': instructors})

def subject_list(request):
    subjects = subject.objects.all()
    return render(request, 'subject_list.html', {'subjects': subjects})



def account_form(request):
    if request.method == 'POST':
        form = AccountForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'account_list.html')
    else:
        form = AccountForm()
    return render(request, 'account_forms.html', {'form': form})


def stdetail_form(request):
    if request.method == 'POST':
        form = StDetailForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'stdetail_forms.html')
    else:
        form = StDetailForm()
    return render(request, 'stdetail_forms.html', {'form': form})


def instructor_form(request):
    if request.method == 'POST':
        form = InstructorForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'instructor_forms.html')
    else:
        form = InstructorForm()
    return render(request, 'instructor_forms.html', {'form': form})







def login_form(request):
    if request.method == 'POST':
        logform = LoginForm(request.POST)
        if logform.is_valid():
            logform.save()
            return render(request, 'login_form.html')
    else:
        logform = LoginForm()
    return render(request, 'login_form.html', {'logform': logform})


def register_form(request):
    if request.method == 'POST':
        regform = RegisterForm(request.POST)
        if regform.is_valid():
            regform.save()
            return render(request, 'login_form.html')
    else:
        regform = RegisterForm()
    return render(request, 'register_form.html', {'regform': regform})


