from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    GENDER_CHOICES = [('Male','Male'),('Female','Female'),('Other','Other')]
    STATUS_CHOICES = [('Active','Active'),('Inactive','Inactive'),('Graduated','Graduated')]

    user           = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id     = models.CharField(max_length=20, unique=True)
    roll_number    = models.CharField(max_length=10, blank=True)
    student_class  = models.CharField(max_length=20, blank=True)
    section        = models.CharField(max_length=5, blank=True)
    date_of_birth  = models.DateField(blank=True, null=True)
    gender         = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    photo          = models.ImageField(upload_to='students/', blank=True, null=True)
    phone          = models.CharField(max_length=15, blank=True)
    address        = models.TextField(blank=True)
    father_name    = models.CharField(max_length=200, blank=True)
    mother_name    = models.CharField(max_length=200, blank=True)
    parent_phone   = models.CharField(max_length=15, blank=True)
    status         = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    admitted_date  = models.DateField(blank=True, null=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Student Profile"

    def __str__(self):
        return f"{self.user.get_full_name()} — {self.student_class}"

class FAQ(models.Model):
    question   = models.CharField(max_length=500)
    answer     = models.TextField()
    category   = models.CharField(max_length=100, blank=True, default='General')
    order      = models.PositiveIntegerField(default=0)
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
        ordering = ['order', 'created_at']

    def __str__(self):
        return self.question

class Gallery(models.Model):
    CATEGORY_CHOICES = [
        ('all',      'All'),
        ('academic', 'Academic'),
        ('sports',   'Sports'),
        ('events',   'Events'),
        ('cultural', 'Cultural'),
        ('campus',   'Campus'),
    ]
    title       = models.CharField(max_length=200)
    category    = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='all')
    image       = models.ImageField(upload_to='gallery/', blank=True, null=True)
    video_url   = models.URLField(blank=True, null=True, help_text="YouTube embed URL")
    description = models.TextField(blank=True)
    date        = models.DateField(blank=True, null=True)
    order       = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = "Gallery Item"
        verbose_name_plural = "Gallery"
        ordering            = ['order', '-uploaded_at']

    def __str__(self):
        return f"{self.title} ({self.category})"

class Faculty(models.Model):
    DEPARTMENT_CHOICES = [
        ('Primary', 'Primary School'),
        ('Middle', 'Middle School'),
        ('Secondary', 'Secondary School'),
        ('Sr.Secondary', 'Sr. Secondary School'),
        ('Admin', 'Administration'),
    ]
    name        = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)
    department  = models.CharField(max_length=20, choices=DEPARTMENT_CHOICES)
    subject     = models.CharField(max_length=200, blank=True)
    photo       = models.ImageField(upload_to='faculty/', blank=True, null=True)
    email       = models.EmailField(blank=True)
    phone       = models.CharField(max_length=15, blank=True)
    address     = models.TextField(blank=True)
    joined_year = models.PositiveIntegerField(blank=True, null=True)
    order       = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name    = "Faculty Member"
        verbose_name_plural = "Faculty Members"
        ordering        = ['order', 'name']

    def __str__(self):
        return f"{self.name} — {self.designation}"

class FeeStructure(models.Model):
    CLASS_CHOICES = [
        ('Nursery', 'Nursery'),
        ('LKG', 'Lower KG'),
        ('UKG', 'Upper KG'),
        ('1', 'Class 1'), ('2', 'Class 2'), ('3', 'Class 3'),
        ('4', 'Class 4'), ('5', 'Class 5'), ('6', 'Class 6'),
        ('7', 'Class 7'), ('8', 'Class 8'), ('9', 'Class 9'),
        ('10', 'Class 10'),
    ]
    class_name        = models.CharField(max_length=20, choices=CLASS_CHOICES, unique=True)
    admission_fee     = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    tuition_fee       = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    development_fee   = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    computer_fee      = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    exam_fee          = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    transport_fee     = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    hostel_fee        = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    scholarship_info  = models.TextField(blank=True)
    academic_year     = models.CharField(max_length=20, default='2025-2026')
    updated_at        = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Fee Structure"
        ordering = ['class_name']

    def __str__(self):
        return f"{self.class_name} — {self.academic_year}"

    def total_yearly(self):
        return (self.tuition_fee * 12) + self.development_fee + self.computer_fee + (self.exam_fee * 2) + self.hostel_fee

    def total_monthly(self):
        return self.tuition_fee + self.transport_fee

class AdmissionForm(models.Model):
    CLASS_CHOICES = [
        ('LKG', 'Lower KG'),
        ('UKG', 'Upper KG'),
        ('1', 'Class 1'),
        ('2', 'Class 2'),
        ('3', 'Class 3'),
        ('4', 'Class 4'),
        ('5', 'Class 5'),
        ('6', 'Class 6'),
        ('7', 'Class 7'),
        ('8', 'Class 8'),
        ('9', 'Class 9'),
        ('10', 'Class 10'),
    ]

    # Student Info
    student_name    = models.CharField(max_length=200)
    date_of_birth   = models.DateField()
    applying_class  = models.CharField(max_length=10, choices=CLASS_CHOICES)
    gender          = models.CharField(max_length=10, choices=[('Male','Male'),('Female','Female'),('Other','Other')])

    # Parent Info
    father_name     = models.CharField(max_length=200)
    mother_name     = models.CharField(max_length=200)
    phone           = models.CharField(max_length=15)
    email           = models.EmailField()
    address         = models.TextField()

    # Documents
    birth_certificate = models.FileField(upload_to='admissions/docs/', blank=True, null=True)
    report_card       = models.FileField(upload_to='admissions/docs/', blank=True, null=True)
    photo             = models.ImageField(upload_to='admissions/photos/', blank=True, null=True)

    # Meta
    submitted_at    = models.DateTimeField(auto_now_add=True)
    status          = models.CharField(max_length=20, choices=[
                        ('Pending','Pending'),
                        ('Reviewed','Reviewed'),
                        ('Accepted','Accepted'),
                        ('Rejected','Rejected'),
                      ], default='Pending')

    class Meta:
        verbose_name = "Admission Application"
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.student_name} — {self.applying_class} ({self.status})"

# class AdmissionForm(models.Model):
#     CLASS_CHOICES = [
#         ('LKG', 'Lower KG'),
#         ('UKG', 'Upper KG'),
#         ('1', 'Class 1'),
#         ('2', 'Class 2'),
#         ('3', 'Class 3'),
#         ('4', 'Class 4'),
#         ('5', 'Class 5'),
#         ('6', 'Class 6'),
#         ('7', 'Class 7'),
#         ('8', 'Class 8'),
#         ('9', 'Class 9'),
#         ('10', 'Class 10'),
#     ]
#     student_name    = models.CharField(max_length=200)
#     dob             = models.DateField()
#     gender          = models.CharField(max_length=10, choices=[('Male','Male'),('Female','Female'),('Other','Other')])
#     applying_class  = models.CharField(max_length=10, choices=CLASS_CHOICES)
#     father_name     = models.CharField(max_length=200)
#     mother_name     = models.CharField(max_length=200)
#     phone           = models.CharField(max_length=15)
#     email           = models.EmailField()
#     address         = models.TextField()
#     previous_school = models.CharField(max_length=200, blank=True)
#     submitted_at    = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         verbose_name = "Admission Application"

#     def __str__(self):
#         return f"{self.student_name} — {self.applying_class}"

class Admission(models.Model):
    title        = models.CharField(max_length=200, default="Admission Details")
    content      = models.TextField()
    is_open      = models.BooleanField(default=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Admission"

    def __str__(self):
        return self.title
#  Principal page
class Principal(models.Model):
    name        = models.CharField(max_length=200, default="Principal Name")
    message     = models.TextField()
    photo       = models.ImageField(upload_to='principal/', blank=True, null=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Principal's Message"

    def __str__(self):
        return self.name
# about page
class AboutPage(models.Model):
    title        = models.CharField(max_length=200, default="About Our School")
    content      = models.TextField()
    vision       = models.TextField(blank=True)
    mission      = models.TextField(blank=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "About Page"

    def __str__(self):
        return self.title