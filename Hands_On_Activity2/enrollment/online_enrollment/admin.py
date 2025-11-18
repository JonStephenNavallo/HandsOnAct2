from django.contrib import admin
from .models import account, student_detail, department, instructor, subject,login

admin.site.register(account)
admin.site.register(student_detail)
admin.site.register(department)
admin.site.register(instructor)
admin.site.register(subject)
admin.site.register(login)

# Register your models here.
