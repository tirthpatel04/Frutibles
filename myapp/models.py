from django.db import models

# Create your models here.
class Register (models.Model):
    fullname=models.CharField (max_length=100)
    emailid = models.EmailField(max_length=50)
    password = models.CharField(max_length=10)
    confirmpassword = models.CharField(max_length=10)
    contact=models.IntegerField()
    address = models.TextField(max_length=255)
    image =models.ImageField(upload_to='media/',null=True)

    def  __str__(self):
        return self.fullname