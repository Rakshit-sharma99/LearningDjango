from django.db import models

# Create your models here.
class Emp(models.Model):
    firstname = models.CharField(max_length=250)
    lastname = models.CharField(max_length=250)
    salary = models.IntegerField()
    age = models.IntegerField()

    def __str__(self):
        return f"{self.firstname} {self.lastname}"

class Author(models.Model):
    name=models.CharField(max_length=250)
    email=models.EmailField()
    description=models.CharField(max_length=250)
    def __str__(self):
        return self.name
# Old Book model (replaced by the library Book model at the bottom of this file).
# Two models with the same name in one app clash, so this one is commented out.
# class Book(models.Model):
#     title=models.CharField(max_length=250)
#     author=models.ForeignKey(Author,on_delete=models.CASCADE)
#     published_date=models.DateField()
#     def __str__(self):
#         return self.title
    

class Blogpost(models.Model):
    title=models.CharField(max_length=50)
    post=models.CharField(max_length=400)
    thumbnail=models.ImageField(upload_to='images/',null=True,blank=True)
    def __str__(self):
        return self.title
    

from django.contrib.auth.models import User
class Customer(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    phone=models.CharField(max_length=15)
    address = models.CharField(max_length=250)


from django.db import models

class Feedback(models.Model):

    feedbackid = models.AutoField(primary_key=True)

    studentname = models.CharField(max_length=100)

    subject = models.CharField(max_length=100)

    comments = models.TextField()

    def __str__(self):
        return self.studentname
    
























from django.db import models

class Book(models.Model):
    isbn = models.IntegerField(unique=True)
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.FloatField()
    isavailable = models.BooleanField()

    def __str__(self):
        return self.title
