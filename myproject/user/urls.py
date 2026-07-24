from django.urls import path
from . import views

urlpatterns=[
  path("",views.index),
  path("index/",views.index),
  path("aboutus/",views.about),
  path("category/",views.category),
  path("gallery/",views.gallery),
  path("team/",views.team),
  path("services/",views.services),
  path("product/",views.product),
  path("login/",views.login),
  path("details/",views.details),
  path("register/",views.register),
  path("profile/",views.profile),
  path("cart/",views.cart),
  path("contact/",views.contact),
  path("orders/",views.orders),
  path("dashboard/",views.dashboard),
  path("logout/",views.logout),
]
