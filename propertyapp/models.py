from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    usertype = models.CharField(max_length=50,null=True)
    date_joined = models.DateTimeField(auto_now_add=True)

class Customer(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    email = models.EmailField()
    username = models.CharField(max_length=50)
    image = models.ImageField()

class Reviewer(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    email = models.EmailField()
    username = models.CharField(max_length=50)
    image = models.ImageField()
    pan = models.CharField(max_length=50)

class Product(models.Model):
    name = models.CharField(max_length=50,null=True)
    price = models.IntegerField(null=True)
    description = models.CharField(max_length=1000,null=True)
    category = models.CharField(max_length=50,null=True)
    date = models.DateTimeField(auto_now_add=True)
    ram = models.CharField(max_length=50,null=True)
    processor = models.CharField(max_length=50,null=True)
    storage = models.CharField(max_length=50,null=True)
    display = models.CharField(max_length=500,null=True)
    camera = models.CharField(max_length=500,null=True)
    battery = models.CharField(max_length=50,null=True)
    warranty = models.CharField(max_length=50,null=True)
    company = models.CharField(max_length=200,null=True)

class Images(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    image = models.ImageField(null=True)

class Purchase(models.Model):
    user = models.ForeignKey(Customer,on_delete=models.CASCADE,null=True)
    card = models.CharField(max_length=50,null=True)
    date = models.DateTimeField(auto_now_add=True)

class Cart(models.Model):
    user = models.ForeignKey(Customer,on_delete=models.CASCADE,null=True)
    purchase = models.ForeignKey(Purchase,on_delete=models.CASCADE,null=True)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.IntegerField()
    status = models.CharField(max_length=50,default="Cart")
    date = models.DateTimeField(auto_now_add=True)
    total = models.IntegerField()

class Review(models.Model):
    user = models.ForeignKey(Reviewer,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    comment = models.CharField(max_length=500)
    review = models.CharField(max_length=2000)
    rating = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

class Reviewmedia(models.Model):
    review = models.ForeignKey(Review,on_delete=models.CASCADE)
    image = models.ImageField(null=True)
    video = models.FileField(null=True)

class Productfeedback(models.Model):
    user = models.ForeignKey(Customer,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    comment = models.CharField(max_length=2000)
    rating = models.CharField(max_length=50,null=True)
    date = models.DateTimeField(auto_now_add=True)

class Qna(models.Model):
    user = models.ForeignKey(Customer,on_delete=models.CASCADE)
    review = models.ForeignKey(Reviewer,on_delete=models.CASCADE,null=True)
    question=models.CharField(max_length=2000)
    answer=models.CharField(max_length=2000,null=True)
    date = models.DateTimeField(auto_now_add=True)


