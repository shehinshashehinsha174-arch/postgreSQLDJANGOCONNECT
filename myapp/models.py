from django.db import models

# Create your models here.

class catogory(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class products(models.Model):
    CATOGORY = models.ForeignKey(catogory, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.FloatField()
    stock = models.IntegerField()
    description = models.TextField()
    def __str__(self):
        return self.name