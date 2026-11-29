from django.contrib import admin
from .models import *
admin.site.register([Course,Profile,Enquiry,CallRecord,Followup,Admission,Payment,ActivityLog])
