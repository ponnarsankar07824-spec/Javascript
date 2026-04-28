from django.db import models

# Create your models here
class students(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField(null=True, blank=True)
    course = models.CharField(max_length=50)
    address = models.TextField(null=True, blank=True)


    def __str__(self):
        return self.name

