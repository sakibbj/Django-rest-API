from django.db import models

# Create your models here.
class Student(models.Model):
    students_id = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    subject = models.CharField(max_length=50)

    def __str__(self):
        return self.name
