from import_export import resources, fields
from import_export.widgets import DateWidget
from .models import AdmissionForm

class AdmissionFormResource(resources.ModelResource):

    class Meta:
        model = AdmissionForm
        fields = (
            'id',
            'student_name',
            'date_of_birth',
            'applying_class',
            'gender',
            'father_name',
            'mother_name',
            'phone',
            'email',
            'address',
            'status',
            'submitted_at',
        )
        export_order = fields
        import_id_fields = ['id']
        skip_unchanged = True
        report_skipped = True