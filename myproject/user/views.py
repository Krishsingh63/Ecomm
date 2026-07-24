from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
from datetime import datetime

def index(request):

  data=tblcategory.objects.all().order_by("-id")[0:12]
  pdata=tblproduct.objects.all().order_by("-id")[0:24]
  d={"cat":data,"products":pdata}
  return render(request,"index.html",d)
def about(request):
  return render(request,"about.html")  
def team(request):
  return render(request,"team.html")
def gallery(request):
  data=tblgallery.objects.all()
  d={"gal":data}
  return render(request,"gallery.html",d)
def category(request):
  return render(request,"category.html")
def services(request):
  return render(request,"services.html")
def product(request):
  category_id=request.GET.get("x")
  cdata=tblcategory.objects.all().order_by("-id")
  pdata=""
  if category_id:
      pdata=tblproduct.objects.filter(product_category=category_id)
  else:
      pdata=tblproduct.objects.all().order_by("-id")
  d={"categories":cdata,"products":pdata}
  return render(request,"product.html",d)
def login(request):
  if request.method=="POST":
    email=request.POST.get("email")
    password=request.POST.get("passwd")
    x=tblregister.objects.filter(email=email,password=password)
    if x.count()==1:
      request.session["name"]=str(x[0].name)
      request.session["userpic"]=str(x[0].picture)
      request.session["email"]=email
      return HttpResponse("<script>alert('Login Successfully');location.href='/product/'</script>")
    else:
      return HttpResponse("<script>alert('Invalid Email or Password');location.href='/login/'</script>")
  return render(request,"login.html")
def details(request):
  return render(request,"details.html")
def register(request):
    if request.method=="POST":
        Name=request.POST.get("uname")
        Email=request.POST.get("uemail")
        Password=request.POST.get("upass")
        Mobile=request.POST.get("umob")
        Address=request.POST.get("uaddress")
        Pincode=request.POST.get("upin")
        Landmark=request.POST.get("umark")
        date=request.POST.get("udate")
        File_name=request.FILES.get("upic")
        x=tblregister.objects.filter(email=Email)
        if x.count()>0:
            return HttpResponse("<script>alert('Email Already Exists');location.href='/register/'</script>")
        tblregister(name=Name,email=Email,password=Password,mobile=Mobile,address=Address,pincode=Pincode,landmark=Landmark,regdate=datetime.now(),picture=File_name).save()
        return HttpResponse("<script>alert('Registration Successfully');location.href='/login/'</script>")
    return render(request,"register.html")
def profile(request):
  email=request.session.get("email")
  if request.method=="POST":
        Name=request.POST.get("uname")
        Password=request.POST.get("upass")
        Mobile=request.POST.get("umob")
        Address=request.POST.get("uaddress")
        Pincode=request.POST.get("upin")
        Landmark=request.POST.get("umark")
        date=request.POST.get("udate")
        File_name=request.FILES.get("upic")
        user=tblregister.objects.get(email=email)
        user.name=Name
        user.password=Password
        user.mobile=Mobile
        user.address=Address
        user.pincode=Pincode
        user.landmark=Landmark
        user.picture=File_name
        user.regdate=datetime.now().date()
        user.save()
        request.session["name"]=str(Name)
        return HttpResponse("<script>alert('Profile Updated Successfully');location.href='/profile/'</script>")
  data=tblregister.objects.all().filter(email=email)
  d={"data":data}
  return render(request,"profile.html",d)
def cart(request):
  return render(request,"cart.html")
def contact(request):
    if request.method=="POST":
     Name=request.POST.get("name")
     Mobile=request.POST.get("mob")
     Email=request.POST.get("email")
     Message=request.POST.get("msg")
     #d={"a":Name,"b":Mobile,"c":Email,"d":Message}
     tblcontact(name=Name,email=Email,mobile=Mobile,message=Message).save()
     return HttpResponse("<script>alert('Data Saved Successfully');location.href='/index/'</script>")
    return render(request,"contact.html")
def orders(request):
  return render(request,"orders.html")

def dashboard(request):
  return render(request, "dashboard.html")
def logout(request):
  user=request.session.get("email")
  if user:
    del request.session["email"]
    return redirect("/login/")
  return render(request,"logout.html")