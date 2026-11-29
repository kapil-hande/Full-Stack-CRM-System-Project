from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import *
router=DefaultRouter()
router.register("courses",CourseViewSet); router.register("enquiries",EnquiryViewSet); router.register("calls",CallViewSet)
router.register("followups",FollowupViewSet); router.register("admissions",AdmissionViewSet); router.register("payments",PaymentViewSet)
router.register("activities",ActivityViewSet)
urlpatterns=[path("dashboard/",dashboard),path("users/",users),path("",include(router.urls))]
