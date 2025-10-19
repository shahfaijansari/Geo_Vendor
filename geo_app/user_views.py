from django.shortcuts import render,HttpResponse,redirect
from .models import FeedBack
from .models import User,BusinessListing
from django.contrib import messages

def user_logout(request):
    request.session.flush()
    return redirect('login')

def edit_profile(request):
    user_email=request.session.get('sessionEmail')
    user_role=request.session.get("role")
    if not user_email or user_role!='user':
        messages.error(request,'Unauthorised Access')
        return redirect("login")
    if request.method=="GET":
        user_email=request.session['sessionEmail'] #Logged in user Email
        user_object=User.objects.get(email=user_email)
    #select * from User where email= "scoot@gmail.com"
    # send on template
        context={
        "user_key":user_object
        }
        return render(request,'geo_app/user/user_edit_profile.html',context)

    if request.method=='POST':
        uname=request.POST['name']
        uphone=request.POST['phone']
        ucity=request.POST['city']
        uaddress=request.POST['address']
        user_email=request.session['sessionEmail'] #Logged in user Email
        user_object=User.objects.get(email=user_email)
        
        user_object.name=uname
        user_object.phone=uphone
        user_object.address=uaddress
        user_object.city=ucity

        user_object.save() #-----it will save objet with new modified values------#
        return redirect('user_home')

        

def feedback(request):
    user_email=request.session.get('sessionEmail')
    user_role=request.session.get("role")
    if not user_email or user_role!='user':
        messages.error(request,'Unauthorised Access')
        return redirect("login")
    
    if request.method=="GET":
        user_object=User.objects.get(email=user_email)
        context={"user_key":user_object}
        return render(request,'geo_app/user/feedback.html',context)
    
    if request.method=="POST":
        uname=request.POST['Name']
        uemail=request.POST['Email']
        uremark=request.POST['remark']
        urating=request.POST['Rating']
      
        feedback_obj=FeedBack(name=uname,email=uemail,rating=urating,remarks=uremark)
        feedback_obj.save()

        messages.success(request,"Thank for Your Feedback😊😊")
        return redirect(feedback)
        # return render(request,'geo_app/user/feedback.html')

#For User Login Pages------
def login(request):
    if request.method=="GET":
        return render(request,'geo_app/user/login.html')
    if request.method=="POST":
        uid=request.POST['user_id']
        upassword=request.POST['Password']
        User_list= User.objects.filter(email=uid,password=upassword)
        #select *from user where email=uid and password = upassword
        if len(User_list)>0:
            request.session["sessionEmail"]=uid
            request.session['role']="user"
            return redirect("user_home")
        else:
            messages.error(request,"Invalid credentials")
            return redirect("login")
    
    #for User dashBoard access ----
def user_home(request):
    #fetch values from session---
    user_email=request.session.get('sessionEmail')
    user_role=request.session.get("role")
    if not user_email or user_role!='user':
        messages.error(request,'Unauthorised Access')
        return redirect("login")
    else:
        user_email=request.session['sessionEmail'] #Logged in user Email
        user_object=User.objects.get(email=user_email)
        #select * from User where email= "scoot@gmail.com"
        # send on template
        context={
            "user_key":user_object
        }
        return render(request,'geo_app/user/user_home.html',context)

def user_registration(request):
    if request.method=="GET":
        return render(request,'geo_app/user/user_registration.html')
    if request.method=="POST":
        uname=request.POST['Name']
        uemail=request.POST['Email']
        upass=request.POST['password']
        ugender=request.POST['user_gender']
        uphone=request.POST['phone']
        uaddress=request.POST['address']
        ucity= request.POST['city']
        uprofile=request.FILES['profile'] 

        user_obj=User(name=uname,email=uemail,password=upass,phone=uphone,gender=ugender,address=uaddress,city=ucity,profile_pic=uprofile)
        user_obj.save()

        # messages.success(request,"Thank for Registration")
        return redirect('login')
def view_location(request):
    if request.method=='GET':
        data=BusinessListing.objects.all()
        context={
            'users':data
        }
        return render(request,'geo_app/user/view_map.html',context)


