from django.contrib import admin
from .models import Department, Equipment, PatientReview, ConsultationRequest, ClinicalTrial

admin.site.register(Department)
admin.site.register(Equipment)
admin.site.register(PatientReview)
admin.site.register(ConsultationRequest)
admin.site.register(ClinicalTrial)
