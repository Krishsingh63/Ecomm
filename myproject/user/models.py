from django.db import models

# Create your models here.
# user ke andar models .py ke andar likhenge
# name type ke data ko store krne ke liye ham CharField ka use krte hai
class  tblcontact(models.Model):
  name=models.CharField(max_length=70,null=True)
  email=models.EmailField(max_length=100,null=True)
  mobile=models.CharField(max_length=20,null=True) 
  message=models.TextField(null=True)
  # text bass likhna hai to ham textfeild ka use krte hai

class tblgallery(models.Model):
  
  title=models.CharField(max_length=50)
  # image upload krne ke liye ham image feild ka use krte hai
  picture=models.ImageField(upload_to="static/gallery/",null=True)  

class tblcategory(models.Model):
    title=models.CharField(max_length=100,null=True)
    picture=models.ImageField(upload_to="static/category/",null=True,blank=True)
    def __str__(self):
       return self.title


class tblproduct(models.Model):
    title=models.CharField(max_length=300)
    product_info=models.TextField(null=True)
    product_category=models.ForeignKey(tblcategory,on_delete=models.CASCADE,null=True)
    price=models.FloatField(null=True)
    discounted_price=models.FloatField(null=True)
    weight=models.CharField(max_length=80,null=True)
    picture=models.ImageField(upload_to="static/product/",null=True,blank=True)
    posted_date=models.DateField(null=True)

class tblregister(models.Model):
    name=models.CharField(max_length=100,null=True)
    email=models.EmailField(primary_key=True,max_length=100,default="")
    password=models.CharField(max_length=40,null=True)
    mobile=models.IntegerField(max_length=20,null=True)
    picture=models.ImageField(upload_to="static/upic/",null=True,blank=True)
    address=models.TextField(null=True)
    pincode=models.IntegerField(max_length=10,null=True)
    landmark=models.CharField(max_length=100,null=True)
    regdate=models.DateField(null=True)
