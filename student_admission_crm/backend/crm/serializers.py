from rest_framework import serializers
from .models import *
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    role=serializers.CharField(source="profile.role",read_only=True)
    class Meta: model=User; fields=["id","username","first_name","last_name","email","role"]

class CourseSerializer(serializers.ModelSerializer):
    class Meta: model=Course; fields="__all__"
class EnquirySerializer(serializers.ModelSerializer):
    course_name=serializers.CharField(source="course.name",read_only=True)
    counselor_name=serializers.CharField(source="assigned_counselor.username",read_only=True)
    class Meta: model=Enquiry; fields="__all__"; read_only_fields=["enquiry_id"]
class CallSerializer(serializers.ModelSerializer):
    class Meta: model=CallRecord; fields="__all__"; read_only_fields=["user"]
class FollowupSerializer(serializers.ModelSerializer):
    class Meta: model=Followup; fields="__all__"; read_only_fields=["created_by"]
class AdmissionSerializer(serializers.ModelSerializer):
    class Meta: model=Admission; fields="__all__"; read_only_fields=["admission_id","student_id"]
class PaymentSerializer(serializers.ModelSerializer):
    class Meta: model=Payment; fields="__all__"
class ActivitySerializer(serializers.ModelSerializer):
    user_name=serializers.CharField(source="user.username",read_only=True)
    class Meta: model=ActivityLog; fields="__all__"
