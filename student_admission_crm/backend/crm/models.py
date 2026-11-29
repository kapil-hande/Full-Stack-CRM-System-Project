from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    name=models.CharField(max_length=120, unique=True)
    description=models.TextField(blank=True)
    duration=models.CharField(max_length=80, blank=True)
    fee=models.DecimalField(max_digits=12,decimal_places=2,default=0)
    eligibility=models.CharField(max_length=255,blank=True)
    active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Profile(models.Model):
    ROLE_CHOICES=[("ADMIN","Admin"),("MANAGER","Manager"),("COUNSELOR","Counselor")]
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    role=models.CharField(max_length=20,choices=ROLE_CHOICES,default="COUNSELOR")
    phone=models.CharField(max_length=20,blank=True)
    def __str__(self): return self.user.username

class Enquiry(models.Model):
    STATUS=[("NEW","New"),("CONTACTED","Contacted"),("INTERESTED","Interested"),("DEMO_SCHEDULED","Demo Scheduled"),
            ("FOLLOW_UP","Follow-up"),("CONVERTED","Converted"),("NOT_INTERESTED","Not Interested"),("LOST","Lost")]
    SOURCE=[("WEBSITE","Website"),("SOCIAL","Social Media"),("PHONE","Phone"),("WALK_IN","Walk-in"),("META","Meta Ads"),("OTHER","Other")]
    enquiry_id=models.CharField(max_length=30,unique=True)
    student_name=models.CharField(max_length=150); phone=models.CharField(max_length=20); email=models.EmailField(blank=True)
    city=models.CharField(max_length=100,blank=True); source=models.CharField(max_length=30,choices=SOURCE,default="OTHER")
    course=models.ForeignKey(Course,on_delete=models.PROTECT,related_name="enquiries")
    assigned_counselor=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name="assigned_enquiries")
    status=models.CharField(max_length=30,choices=STATUS,default="NEW")
    graduation=models.CharField(max_length=120,blank=True); passing_year=models.CharField(max_length=10,blank=True)
    remarks=models.TextField(blank=True)
    enquiry_date=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=["-enquiry_date"]

class CallRecord(models.Model):
    STATUS=[("ANSWERED","Answered"),("NO_ANSWER","No Answer"),("BUSY","Busy"),("CALLBACK","Callback")]
    enquiry=models.ForeignKey(Enquiry,on_delete=models.CASCADE,related_name="calls")
    user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    call_date=models.DateTimeField(auto_now_add=True); call_status=models.CharField(max_length=30,choices=STATUS)
    remarks=models.TextField(blank=True)

class Followup(models.Model):
    STATUS=[("PENDING","Pending"),("COMPLETED","Completed"),("RESCHEDULED","Rescheduled"),("CANCELLED","Cancelled")]
    MODE=[("PHONE","Phone Call"),("WHATSAPP","WhatsApp"),("MEETING","Meeting"),("DEMO","Demo")]
    enquiry=models.ForeignKey(Enquiry,on_delete=models.CASCADE,related_name="followups")
    scheduled_at=models.DateTimeField(); mode=models.CharField(max_length=20,choices=MODE,default="PHONE")
    status=models.CharField(max_length=20,choices=STATUS,default="PENDING"); remarks=models.TextField(blank=True)
    created_by=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    created_at=models.DateTimeField(auto_now_add=True)

class Admission(models.Model):
    PAYMENT=[("PENDING","Pending"),("PARTIAL","Partial"),("PAID","Paid")]
    admission_id=models.CharField(max_length=30,unique=True)
    enquiry=models.OneToOneField(Enquiry,on_delete=models.PROTECT,related_name="admission")
    course=models.ForeignKey(Course,on_delete=models.PROTECT)
    student_name=models.CharField(max_length=150); batch=models.CharField(max_length=100,blank=True)
    fees=models.DecimalField(max_digits=12,decimal_places=2); payment_status=models.CharField(max_length=20,choices=PAYMENT,default="PENDING")
    admission_date=models.DateTimeField(auto_now_add=True); student_id=models.CharField(max_length=30,unique=True)

class Payment(models.Model):
    admission=models.ForeignKey(Admission,on_delete=models.CASCADE,related_name="payments")
    amount=models.DecimalField(max_digits=12,decimal_places=2); payment_date=models.DateTimeField(auto_now_add=True)
    payment_type=models.CharField(max_length=30,default="Installment"); reference=models.CharField(max_length=100,blank=True)

class ActivityLog(models.Model):
    enquiry=models.ForeignKey(Enquiry,on_delete=models.CASCADE,related_name="activities")
    action=models.CharField(max_length=255); user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    timestamp=models.DateTimeField(auto_now_add=True)
