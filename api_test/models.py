from django.db import models

# Create your models here.

class testmodel(models.Model):

    name = models.CharField(max_length=50)
    age = models.IntegerField()
    email = models.CharField(max_length=50)
