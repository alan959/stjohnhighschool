from django.contrib import admin
from django.urls import  path
from home import views


urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("contact/", views.contact, name="contact"),
    path('about/', views.about, name='about'),
    path('principal/', views.principal_view, name='principal'),
    path('admissions/', views.admission, name='admission'),
    path('admissions/apply/', views.admission_form, name='admission_form'),
    path('fees/', views.fees, name='fees'),
    path('faculty/', views.faculty, name='faculty'),
    path('gallery/', views.gallery, name='gallery'),
    path('faq/', views.faq, name='faq'),
    path('student/login/',  views.student_login,  name='student_login'),
    path('student/portal/', views.student_portal, name='student_portal'),
    path('student/logout/', views.student_logout, name='student_logout'),
    path('student/login/',    views.student_login,    name='student_login'),
path('student/register/', views.student_register, name='student_register'),
path('student/resend-otp/', views.resend_otp,     name='resend_otp'),
path('student/portal/',   views.student_portal,   name='student_portal'),
path('student/logout/',   views.student_logout,   name='student_logout'),
    ]
