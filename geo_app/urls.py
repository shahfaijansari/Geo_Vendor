from django.urls import path
from .import views,user_views,vendor_views

urlpatterns = [
  path('',views.home,name='home'), 
  path('about_us/',views.about_us,name='about'), 
  path('contact_us/',views.contact_us,name='contact'), 
  
  #for User
  path('feedback/',user_views.feedback,name='feedback'), 
  path('user_registration/',user_views.user_registration,name='user_registration'),
  path('login/',user_views.login,name='login'), 
  path('user_home/',user_views.user_home,name='user_home'),
  path('user_edit_profile/',user_views.edit_profile,name='user_edit_profile'),
  path('user_logout/',user_views.user_logout,name='user_logout'),
  path('view_location/',user_views.view_location,name='view_location'),

  #for Vendor
  path('vendor_registration/',vendor_views.vendor_registration,name='vendorregistration'),
  path('vendor_login/',vendor_views.vendor_login,name='vendorlogin'), 
  path('vendor_home/',vendor_views.vendor_home,name='vendorhome'), 
  path('vendor_edit_profile/',vendor_views.edit_profile,name='vendor_edit_profile'), 
  path('vendor_logout/',vendor_views.vendor_logout,name='vendor_logout'), 
  path('add_business/',vendor_views.addBusiness,name='add_business'), 
  path('map_location/',vendor_views.mapLocation,name='map_location'), 
  path('user_email_existence/',vendor_views.user_email_existence,name='user_email_existence'), 
  

]