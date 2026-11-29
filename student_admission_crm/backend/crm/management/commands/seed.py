from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from crm.models import *
class Command(BaseCommand):
 def handle(self,*args,**kwargs):
  admin,_=User.objects.get_or_create(username="admin",defaults={"email":"admin@example.com","is_staff":True,"is_superuser":True})
  admin.set_password("Admin@123"); admin.save()
  Profile.objects.get_or_create(user=admin,defaults={"role":"ADMIN"})
  for name,fee in [("Python Full Stack",45000),("Java Full Stack",50000),("Data Science & AI",60000),("MCA Admission",70000)]:
   Course.objects.get_or_create(name=name,defaults={"fee":fee,"duration":"6 Months","active":True})
  self.stdout.write(self.style.SUCCESS("Seeded. Login: admin / Admin@123"))
