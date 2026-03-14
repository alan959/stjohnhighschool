from django.shortcuts import render, HttpResponse
from .forms import AdmissionApplicationForm
from django.contrib import messages
import json
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import (AboutPage, Principal, Admission, AdmissionForm,
                     FeeStructure, Faculty, Gallery, FAQ, StudentProfile)
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.utils.crypto import get_random_string
from django.core.cache import cache

def student_login(request):
    if request.user.is_authenticated and not request.user.is_staff:
        return redirect('student_portal')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and not user.is_staff:
            login(request, user)
            return redirect('student_portal')
        else:
            messages.error(request, 'Invalid Student ID or Password.')
    return render(request, 'student_login.html', {})

def student_register(request):
    if request.user.is_authenticated:
        return redirect('student_portal')
    if request.method == 'POST':
        step = request.POST.get('step')

        # Step 1 — collect details and send OTP
        if step == '1':
            first_name = request.POST.get('first_name', '').strip()
            last_name  = request.POST.get('last_name', '').strip()
            email      = request.POST.get('email', '').strip()
            username   = request.POST.get('username', '').strip()
            password1  = request.POST.get('password1')
            password2  = request.POST.get('password2')

            # Validations
            if User.objects.filter(username=username).exists():
                messages.error(request, 'This Student ID is already taken.')
                return render(request, 'student_register.html', {'step': 1, 'form_data': request.POST})
            if User.objects.filter(email=email).exists():
                messages.error(request, 'An account with this email already exists.')
                return render(request, 'student_register.html', {'step': 1, 'form_data': request.POST})
            if password1 != password2:
                messages.error(request, 'Passwords do not match.')
                return render(request, 'student_register.html', {'step': 1, 'form_data': request.POST})
            if len(password1) < 6:
                messages.error(request, 'Password must be at least 6 characters.')
                return render(request, 'student_register.html', {'step': 1, 'form_data': request.POST})

            # Generate OTP and cache registration data
            otp = get_random_string(length=6, allowed_chars='0123456789')
            cache_key = f'register_{email}'
            cache.set(cache_key, {
                'first_name': first_name,
                'last_name':  last_name,
                'email':      email,
                'username':   username,
                'password':   password1,
                'otp':        otp,
            }, timeout=600)  # 10 minutes

            # Send OTP email
            send_mail(
                subject='St. John High School — Email Verification OTP',
                message=f'''Dear {first_name},

Your OTP for account registration is: {otp}

This OTP is valid for 10 minutes.

If you did not request this, please ignore this email.

— St. John High School''',
                from_email='noreply@stjohnhighschool.in',
                recipient_list=[email],
                fail_silently=False,
            )
            return render(request, 'student_register.html', {
                'step': 2,
                'email': email,
            })

        # Step 2 — verify OTP and create account
        elif step == '2':
            email    = request.POST.get('email')
            otp_input = request.POST.get('otp', '').strip()
            cache_key = f'register_{email}'
            data = cache.get(cache_key)

            if not data:
                messages.error(request, 'OTP expired. Please register again.')
                return render(request, 'student_register.html', {'step': 1})

            if otp_input != data['otp']:
                messages.error(request, 'Invalid OTP. Please try again.')
                return render(request, 'student_register.html', {'step': 2, 'email': email})

            # Create user
            user = User.objects.create_user(
                username   = data['username'],
                email      = data['email'],
                password   = data['password'],
                first_name = data['first_name'],
                last_name  = data['last_name'],
            )
            # Create basic student profile
            from .models import StudentProfile
            StudentProfile.objects.create(
                user       = user,
                student_id = data['username'],
                status     = 'Active',
            )
            cache.delete(cache_key)
            login(request, user)
            messages.success(request, f'Welcome {user.first_name}! Your account has been created.')
            return redirect('student_portal')

    return render(request, 'student_register.html', {'step': 1})

def resend_otp(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        cache_key = f'register_{email}'
        data = cache.get(cache_key)
        if data:
            otp = get_random_string(length=6, allowed_chars='0123456789')
            data['otp'] = otp
            cache.set(cache_key, data, timeout=600)
            send_mail(
                subject='St. John High School — New OTP',
                message=f'Your new OTP is: {otp}\n\nValid for 10 minutes.',
                from_email='noreply@stjohnhighschool.in',
                recipient_list=[email],
                fail_silently=False,
            )
            messages.success(request, 'New OTP sent to your email.')
        else:
            messages.error(request, 'Session expired. Please register again.')
            return redirect('student_register')
    return render(request, 'student_register.html', {'step': 2, 'email': email})

def student_logout(request):
    logout(request)
    return redirect('student_login')

@login_required(login_url='student_login')
def student_portal(request):
    try:
        profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        profile = None
    return render(request, 'student_portal.html', {'profile': profile})

def student_login(request):
    if request.user.is_authenticated:
        return redirect('student_portal')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if not user.is_staff:  # only students, not admin
                login(request, user)
                return redirect('student_portal')
            else:
                messages.error(request, 'Please use the admin login for staff accounts.')
        else:
            messages.error(request, 'Invalid Student ID or Password.')
    return render(request, 'student_login.html', {})

@login_required(login_url='student_login')
def student_portal(request):
    try:
        profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        profile = None
    return render(request, 'student_portal.html', {'profile': profile})

def student_logout(request):
    logout(request)
    return redirect('student_login')

def faq(request):
    faqs = FAQ.objects.filter(is_active=True)
    # group by category
    categories = {}
    for f in faqs:
        cat = f.category or 'General'
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(f)
    # for AI search — pass all as JSON
    faq_data = [{'q': f.question, 'a': f.answer} for f in faqs]
    return render(request, 'faq.html', {
        'categories': categories,
        'faq_json': json.dumps(faq_data),
    })

def gallery(request):
    category = request.GET.get('category', 'all')
    items = Gallery.objects.all() if category == 'all' else Gallery.objects.filter(category=category)
    categories = Gallery.CATEGORY_CHOICES
    return render(request, 'gallery.html', {
        'items': items,
        'categories': categories,
        'active_category': category,
    })

def faculty(request):
    departments = [
        ('Primary', 'Primary School'),
        ('Middle', 'Middle School'),
        ('Secondary', 'Secondary School'),
        ('Sr.Secondary', 'Sr. Secondary School'),
        ('Admin', 'Administration'),
    ]
    faculty_by_dept = []
    for code, label in departments:
        members = Faculty.objects.filter(department=code)
        if members.exists():
            faculty_by_dept.append({'label': label, 'members': members})
    return render(request, 'faculty.html', {'faculty_by_dept': faculty_by_dept})


def fees(request):
    fees = FeeStructure.objects.all()
    return render(request, 'fees.html', {'fees': fees})

def admission_form(request):
    if request.method == 'POST':
        form_data = AdmissionForm(
            student_name   = request.POST.get('student_name'),
            date_of_birth  = request.POST.get('date_of_birth'),
            applying_class = request.POST.get('applying_class'),
            gender         = request.POST.get('gender'),
            father_name    = request.POST.get('father_name'),
            mother_name    = request.POST.get('mother_name'),
            phone          = request.POST.get('phone'),
            email          = request.POST.get('email'),
            address        = request.POST.get('address'),
            birth_certificate = request.FILES.get('birth_certificate'),
            report_card    = request.FILES.get('report_card'),
            photo          = request.FILES.get('photo'),
        )
        form_data.save()
        messages.success(request, '✅ Application submitted successfully! We will contact you soon.')
        return redirect('admission_form')
    return render(request, 'admission_form.html', {})

from django.shortcuts import redirect

def admission_form(request):
    if request.method == 'POST':
        form = AdmissionApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'admission_success.html')
    else:
        form = AdmissionApplicationForm()
    return render(request, 'admission_form.html', {'form': form})

def admission(request):
    admission = Admission.objects.first()
    return render(request, 'admission.html', {'admission': admission})

def principal_view(request):
    principal = Principal.objects.first()
    return render(request, 'principal.html', {'principal': principal})
def index(request):
    principal = Principal.objects.first()
    return render(request, "index.html", {'principal': principal})

# Create your views here.
def index(request):
    context = {
        'variable': "This is a variable from views.py"
    }
    return render(request, "index.html", context)
def about(request):
    about = AboutPage.objects.first()
    return render(request, 'about.html', {'about': about})  
def services(request):
    return HttpResponse("This is my services page") 
def contact(request):   
    return HttpResponse("This is my contact page")  
                                         
