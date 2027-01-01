from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    stock = models.IntegerField()
    image_url = models.URLField()

    
class Offer(models.Model):
    code=models.CharField(max_length=50)
    description=models.CharField(max_length=200)
    discount=models.FloatField()
