from django.shortcuts import render,HttpResponse,redirect
from .models import Contact,FeedBack,User
from django.contrib import messages

def home(request):
    data=[]    #emptyList to store user Feedback with pic
    # return HttpResponse("<h1>This Is Home Page</h1>")
    #how to send data from views to templetes
    feedback_list=FeedBack.objects.order_by('-date')
    for f in feedback_list:
        data.append({
            "name":f.name,
            "rating":f.rating,
            "remarks":f.remarks,
            "pic":User.objects.get(email=f.email).profile_pic.url
        })
    context={"title":"GeoVendor",
             'feedback_key':data,
             
            }
    return render(request,'geo_app/html/home.html',context)


def about_us(request):
    # return HttpResponse("<h1> This is About Us Page </h1>")
    return render(request,'geo_app/html/about_us.html')

def contact_us(request):
    if request.method=="GET":   
    # return HttpResponse("<h1>This is contact Us Page</h1>")
        return render(request,'geo_app/html/contact.html')
    if request.method=="POST":
        uname=request.POST["user_name"] #request.POST is a built in dict and key is your control name
        uemail=request.POST["user_email"]
        uquery=request.POST["user_query"]

        contact_obj=Contact(name=uname,email=uemail,question=uquery)
        contact_obj.save() #object data will be mapped with Contact Table

        messages.success(request,"Thank you For Contact We will soon reply")
        return redirect("contact") #logical name of the end
        # return render(request,'geo_app/html/contact.html')



