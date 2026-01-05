from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=100, null=True)
    description=models.TextField(max_length=100, null=True)
    price=models.DecimalField(max_digits=10, decimal_places=2, null=True)
    created_at=models.DateField(null=True)
    img=models.ImageField(null=True, upload_to="Media/picture")
    def __str__(self):
        return self.name

class Review(models.Model):
    title=models.CharField(max_length=100, null=True)
    content=models.TextField(max_length=100, null=True)
    rating=models.IntegerField( null=True)
    created_at=models.DateField(null=True)
    img=models.ImageField(null=True, upload_to="Media/picture")
    def __str__(self):
        return self.title
    
class Event(models.Model):
    name=models.CharField(max_length=100, null=True)
    location=models.CharField(max_length=100, null=True)
    date=models.DateField(null=True)
    description=models.TextField(max_length=100, null=True)
    img=models.ImageField(null=True, upload_to="Media/picture")

    def __sr__(self):
        return self.name