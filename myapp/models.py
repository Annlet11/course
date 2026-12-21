from django.db import models

# Create your models here.
class Course(models.Model):
    course_id=models.AutoField(primary_key=True)
    course_name=models.CharField(max_length=20)
    course_price=models.IntegerField()