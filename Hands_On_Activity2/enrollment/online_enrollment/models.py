from django.db import models

class account(models.Model):
    student_name = models.CharField(max_length=100)
    student_id_number = models.CharField()
    course_enrolled = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.student_name}"

class student_detail(models.Model):
    address = models.CharField(max_length=100)
    contact_number = models.IntegerField()
    civil_status = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    birth_date = models.DateField()
    def __str__(self):
        return f"{self.address}"

class department(models.Model):
    program_head = models.CharField(max_length=100)
    members = models.CharField(max_length=100)
    organizations = models.CharField(max_length=100)
    budget = models.IntegerField()
    events = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.program_head}"

class instructor(models.Model):
    instructors_name = models.CharField(max_length=100)
    subjects = models.CharField(max_length=100)
    payroll = models.IntegerField()
    specialization = models.CharField(max_length=100)
    contact = models.IntegerField()
    def __str__(self):
        return f"{self.instructors_name}"

class subject(models.Model):
    course = models.CharField(max_length=100)
    year = models.IntegerField()
    section = models.CharField(max_length=100)
    schedule = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.course}"
    

class login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.username}"

class register(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.username}"