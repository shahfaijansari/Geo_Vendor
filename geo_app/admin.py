from django.contrib import admin
from .models import Contact,User,Vendor, FeedBack,BusinessListing

# Register your models here.
# admin.site.register(Contact)


admin.site.register(BusinessListing)

class Contact_Admin(admin.ModelAdmin):
    list_display=["name","email","question","date"]
admin.site.register(Contact,Contact_Admin)

# admin.site.register(FeedBack)
class Feedback_Admin(admin.ModelAdmin):
    list_display=["name","email","rating", "remarks", "date"]
admin.site.register(FeedBack,Feedback_Admin)

# admin.site.register(User)
class user_Admin(admin.ModelAdmin):
    list_display=["name","email","city","phone"]
admin.site.register(User,user_Admin)

# admin.site.register(Vendor)
class vendor_Admin(admin.ModelAdmin):
    list_display=["name","email","phone","address","city"]
admin.site.register(Vendor,vendor_Admin)

admin.site.site_header="Admin Dashboard"
admin.site.site_title="Geo Vendor Pointing in the right direction"
admin.site.index_title="Geo Vendor Portal"