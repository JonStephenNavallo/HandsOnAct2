from django.urls import path
from . import views

urlpatterns=[
    path('account/',views.account_list, name='account_list'),
    path('accountform/',views.account_form, name='account_form'),
    path('student_detail/',views.student_detail_list,name='student_detail_list'),
    path('stdetailform/',views.stdetail_form, name='stdetail_form'),
    path('department/',views.department_list, name='department_list'),
    path('instructor/',views.instructor_list, name='instructor_list'),
    path('instructorform/',views.instructor_form, name='instructor_form'),
    path('subject/',views.subject_list, name='subject_list'),
    path('login/',views.login_form, name='login_form'),
    path('register/',views.register_form, name='register_form'),
]