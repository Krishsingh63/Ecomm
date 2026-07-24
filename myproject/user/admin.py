from django.contrib import admin

from .models import *
# Register your models here.

class tblcontactAdmin(admin.ModelAdmin):
  # kisko kab dikhana hai ya kis sequence me dikhana hao uske liye ham list ka use krte hai vo yeha pe define krenge
  list_display=("name","email","mobile","message")
admin.site.register(tblcontact,tblcontactAdmin)

class tblgalleryAdmin(admin.ModelAdmin):
  list_display=("title","picture")
admin.site.register(tblgallery,tblgalleryAdmin)


class tblcategoryAdmin(admin.ModelAdmin):
  list_display=("id","title","picture")
admin.site.register(tblcategory,tblcategoryAdmin)

class tblproductAdmin(admin.ModelAdmin):
  list_display=("id","title","product_info","price","discounted_price","weight","picture","posted_date")
admin.site.register(tblproduct,tblproductAdmin)

class tblregisterAdmin(admin.ModelAdmin):
  list_display=("name","email","password","mobile","picture","landmark","address","pincode","regdate")
admin.site.register(tblregister,tblregisterAdmin)