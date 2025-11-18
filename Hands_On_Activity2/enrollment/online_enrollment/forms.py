from django import forms
from .models import account, student_detail, department, instructor, subject, login, register

class AccountForm(forms.ModelForm):
    class Meta:
        model = account
        fields = ['student_name', 'student_id_number','course_enrolled', 'email','password']

class StDetailForm(forms.ModelForm):
    class Meta:
        model = student_detail
        fields = ['address', 'contact_number','civil_status', 'gender','birth_date']

class InstructorForm(forms.ModelForm):
    class Meta:
        model = instructor
        fields = ['instructors_name', 'subjects','payroll', 'specialization','contact']


class LoginForm(forms.ModelForm):
    class Meta:
        model = login
        fields = ['username', 'password']

class RegisterForm(forms.ModelForm):
    class Meta:
        model = register
        fields = ['username', 'password']