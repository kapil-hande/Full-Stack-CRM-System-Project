from rest_framework import viewsets,status
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Count,Q
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.models import User
import uuid
from .models import *
from .serializers import *

class Base(viewsets.ModelViewSet):
    def log(self,obj,action):
        if isinstance(obj,Enquiry): ActivityLog.objects.create(enquiry=obj,action=action,user=self.request.user)

class CourseViewSet(Base):
    queryset=Course.objects.all(); serializer_class=CourseSerializer
class EnquiryViewSet(Base):
    queryset=Enquiry.objects.select_related("course","assigned_counselor").all(); serializer_class=EnquirySerializer
    def perform_create(self,serializer):
        phone=serializer.validated_data["phone"]
        if Enquiry.objects.filter(phone=phone).exists(): raise serializers.ValidationError({"phone":"Duplicate mobile number already exists."})
        obj=serializer.save(enquiry_id=f"ENQ-{uuid.uuid4().hex[:8].upper()}"); self.log(obj,"Enquiry Created")
    def perform_update(self,serializer):
        old=self.get_object().status; obj=serializer.save()
        if old!=obj.status:self.log(obj,f"Status changed: {old} -> {obj.status}")
        else:self.log(obj,"Enquiry Updated")
class CallViewSet(Base):
    queryset=CallRecord.objects.all(); serializer_class=CallSerializer
    def perform_create(self,serializer):
        obj=serializer.save(user=self.request.user); self.log(obj.enquiry,"Call Recorded")
class FollowupViewSet(Base):
    queryset=Followup.objects.select_related("enquiry").all(); serializer_class=FollowupSerializer
    def perform_create(self,serializer):
        obj=serializer.save(created_by=self.request.user); self.log(obj.enquiry,"Follow-up Scheduled")
class AdmissionViewSet(Base):
    queryset=Admission.objects.all(); serializer_class=AdmissionSerializer
    def perform_create(self,serializer):
        obj=serializer.save(
            admission_id=f"ADM-{uuid.uuid4().hex[:8].upper()}",
            student_id=f"STU-{uuid.uuid4().hex[:8].upper()}",
        )
        obj.enquiry.status="CONVERTED"; obj.enquiry.save(update_fields=["status","updated_at"])
        self.log(obj.enquiry,"Admission Created / Lead Converted")
class PaymentViewSet(Base):
    queryset=Payment.objects.all(); serializer_class=PaymentSerializer
    def perform_create(self,serializer):
        obj=serializer.save(); self.log(obj.admission.enquiry,f"Payment Recorded: {obj.amount}")
class ActivityViewSet(Base):
    queryset=ActivityLog.objects.select_related("user").all(); serializer_class=ActivitySerializer; http_method_names=["get"]

@api_view(["GET"])
def dashboard(request):
    now=timezone.localdate(); today_start=timezone.make_aware(timezone.datetime.combine(now,timezone.datetime.min.time()))
    today_end=today_start+timedelta(days=1)
    e=Enquiry.objects.all()
    data={
      "total_leads":e.count(),"todays_new_enquiries":e.filter(enquiry_date__gte=today_start,enquiry_date__lt=today_end).count(),
      "todays_followups":Followup.objects.filter(scheduled_at__gte=today_start,scheduled_at__lt=today_end,status="PENDING").count(),
      "missed_followups":Followup.objects.filter(scheduled_at__lt=timezone.now(),status="PENDING").count(),
      "admissions":Admission.objects.filter(admission_date__gte=today_start,admission_date__lt=today_end).count(),
      "pending_leads":e.exclude(status__in=["CONVERTED","NOT_INTERESTED","LOST"]).count(),
      "total_calls":CallRecord.objects.count(),"converted_leads":e.filter(status="CONVERTED").count(),
      "by_status":list(e.values("status").annotate(count=Count("id"))),
      "by_source":list(e.values("source").annotate(count=Count("id"))),
      "by_course":list(e.values("course__name").annotate(count=Count("id"))),
    }
    data["conversion_percentage"]=round((data["converted_leads"]/data["total_leads"]*100),2) if data["total_leads"] else 0
    return Response(data)

@api_view(["GET"])
def users(request):
    return Response(UserSerializer(User.objects.filter(is_active=True).select_related("profile"),many=True).data)
