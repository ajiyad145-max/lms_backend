from django.db import models

from accounts.models import User
from course_management.models import Course
# Create your models here.
class Review(models.Model):
    student=models.ForeignKey(User,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    message=models.TextField(null=True)
    rating=models.FloatField()
