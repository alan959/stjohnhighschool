from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from import_export.formats.base_formats import XLSX, CSV
from .resources import AdmissionFormResource
# from .models import AboutPage, Principal, Admission, AdmissionForm, FeeStructure, Faculty, Gallery, FAQ
from .models import (AboutPage, Principal, Admission, AdmissionForm,
                     FeeStructure, Faculty, Gallery, FAQ, StudentProfile)
from django.contrib.auth.models import User

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display  = ['user', 'student_id', 'student_class', 'section',
                     'roll_number', 'gender', 'status']
    list_filter   = ['student_class', 'section', 'status', 'gender']
    search_fields = ['user__first_name', 'user__last_name', 'student_id', 'roll_number']
    list_editable = ['student_class', 'section', 'status']
    fieldsets = (
        ('Account', {
            'fields': ('user', 'student_id', 'roll_number', 'status')
        }),
        ('Academic', {
            'fields': ('student_class', 'section', 'admitted_date')
        }),
        ('Personal', {
            'fields': ('photo', 'date_of_birth', 'gender', 'phone', 'address')
        }),
        ('Parent Info', {
            'fields': ('father_name', 'mother_name', 'parent_phone')
        }),
    )

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display  = ['question', 'category', 'is_active', 'order']
    list_filter   = ['category', 'is_active']
    search_fields = ['question', 'answer']
    list_editable = ['category', 'is_active', 'order']

@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display  = ['title', 'category', 'is_featured', 'date', 'order', 'uploaded_at']
    list_filter   = ['category', 'is_featured']
    search_fields = ['title', 'description']
    list_editable = ['category', 'is_featured', 'order']
    fieldsets = (
        ('Media', {
            'fields': ('title', 'image', 'video_url', 'description')
        }),
        ('Settings', {
            'fields': ('category', 'date', 'order', 'is_featured')
        }),
    )


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display  = ['name', 'designation', 'department', 'subject', 'phone', 'order']
    list_filter   = ['department']
    search_fields = ['name', 'designation', 'subject']
    list_editable = ['order', 'designation']
    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'photo', 'designation', 'department', 'subject')
        }),
        ('Contact Details', {
            'fields': ('email', 'phone', 'address')
        }),
        ('Other', {
            'fields': ('joined_year', 'order')
        }),
    )

# ── Branding ──
admin.site.site_header = "St. John High School"
admin.site.site_title  = "SJHS Admin Portal"
admin.site.index_title = "School Administration"

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ['title', 'updated_at']

@admin.register(Principal)
class PrincipalAdmin(admin.ModelAdmin):
    list_display = ['name', 'updated_at']

@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_open', 'updated_at']

@admin.register(AdmissionForm)
class AdmissionFormAdmin(ImportExportModelAdmin):
    resource_classes = [AdmissionFormResource]
    formats          = [XLSX, CSV]
    list_display     = ['student_name', 'applying_class', 'gender',
                        'father_name', 'phone', 'email', 'status', 'submitted_at']
    list_filter      = ['status', 'applying_class', 'gender']
    search_fields    = ['student_name', 'father_name', 'phone', 'email']
    readonly_fields  = ['submitted_at']
    list_editable    = ['status']
    list_per_page    = 25
    fieldsets = (
        ('Student Information', {
            'fields': ('student_name', 'date_of_birth', 'applying_class', 'gender')
        }),
        ('Parent Information', {
            'fields': ('father_name', 'mother_name', 'phone', 'email', 'address')
        }),
        ('Documents', {
            'fields': ('photo', 'birth_certificate', 'report_card')
        }),
        ('Application Status', {
            'fields': ('status', 'submitted_at')
        }),
    )

@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display  = ['class_name', 'academic_year', 'tuition_fee',
                     'admission_fee', 'development_fee', 'updated_at']
    list_editable = ['tuition_fee', 'admission_fee', 'development_fee']
    list_filter   = ['academic_year']