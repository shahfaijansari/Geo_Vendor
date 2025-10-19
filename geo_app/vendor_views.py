from django.shortcuts import render,HttpResponse,redirect
from .models import Vendor,BusinessListing
from django.contrib import messages
from django.http import JsonResponse

icon={
    "Shop":"fas fa-shopping-bag",
    'Hospital':"fas fa-hospital",
    'Hotel':'fas fa-hotel',
    'Restaurent':"fas fa-utensils",
    "School":"fas fa-school",
    "General Store":"fas fa-store",
    "Wholesalers":"fas fa-store-alt",
    "Retailers":"fas fa-shopping-cart",
    "Others":"fas fa-tag"
}
def vendor_logout(request):
    request.session.flush()
    return redirect('vendorlogin')

def edit_profile(request):
    vendor_email=request.session.get('sessionEmail')
    vendor_role=request.session.get('role')
    if not vendor_email or vendor_role!='vendor':
        messages.error(request,'Unauthorized Access')
        return redirect('vendorlogin')
    if request.method=='GET':
        vendor_email=request.session['sessionEmail']
        vendor_object=Vendor.objects.get(email=vendor_email)
        
        context={
            "vendor_key":vendor_object
        }
        return render(request,'geo_app/vendor/vendor_edit_profile.html',context)
    if request.method=='POST':
        uname=request.POST['name']
        uphone=request.POST['phone']
        ucity=request.POST['city']
        uaddress=request.POST['address']
        vendor_email=request.session['sessionEmail'] #Logged in user Email
        vendor_object=Vendor.objects.get(email=vendor_email)
        
        vendor_object.phone=uphone
        vendor_object.name=uname
        vendor_object.address=uaddress
        vendor_object.city=ucity

        vendor_object.save() #-----it will save objet with new modified values------#
        return redirect('vendorhome') #here url name give /fill



def vendor_registration(request):
    if request.method=="GET":
        return render(request,'geo_app/vendor/vendor_registration.html')
    if request.method=="POST":
        vname=request.POST['Name']
        vemail=request.POST['Email']
        vpass=request.POST['password']
        vphone=request.POST['phone']
        vaddress=request.POST['address']
        vcity= request.POST['city']
        vprofile=request.FILES['profile'] 
        vendor_obj= Vendor(name=vname,email=vemail,password=vpass,phone=vphone,address=vaddress,city=vcity,profile_pic=vprofile)
        vendor_obj.save()
        return redirect('vendorlogin')


def vendor_login(request):
    if request.method=='GET':
        return render(request,'geo_app/vendor/vendor_login.html')
    if request.method=='POST':
        vid=request.POST['vendor_id']
        vpass=request.POST['Password']
        Vendor_list=Vendor.objects.filter(email=vid,password=vpass)

        if len(Vendor_list)>0:
            request.session['sessionEmail']=vid
            request.session['role']='vendor'
            return redirect('vendorhome')
            
        else:
            messages.error(request,"invalid Email/Password")
            return redirect('vendorlogin')

def vendor_home(request):
    vendor_email=request.session.get('sessionEmail')
    vendor_role=request.session.get('role')
    if not vendor_email or vendor_role!='vendor':
        messages.error(request,'Unauthorized Access')
        return redirect('vendorlogin')
    else:
        vendor_email=request.session['sessionEmail'] #Logged in user Email
        vendor_object=Vendor.objects.get(email=vendor_email)
        context={
            "vendor_key":vendor_object
        }
        return render(request,'geo_app/vendor/vendor_home.html',context)
    

def addBusiness(request):
    vendor_email=request.session.get('sessionEmail')
    vendor_role=request.session.get('role')
    if not vendor_email or vendor_role!='vendor':
        messages.error(request,'Unauthorized Access')
        return redirect('vendorlogin')
    if request.method=='GET':
        email=request.session['sessionEmail']
        
        context={
            'email':vendor_email
        }
        # return redirect("add_business",context)
        return render(request,'geo_app/vendor/business_detail.html',context)
    # if 'sessionEmail' not in request.serssion.keys():
    #     return redirect('vendorlogin')
    # else:
    #     email = Vendor.objects.get(email=)



    if request.method=='POST':
        category=request.POST['category']
        business_name=request.POST['business_name']
        phone_no=request.POST['phone']
        address=request.POST['address']
        city=request.POST['city']
        description=request.POST['description']
        email=request.session['sessionEmail'] #Logged in user Email
        addBusiness_object=BusinessListing(email=email,business_category=category,bussiness_name=business_name,address=address,city=city,vendor_phone=phone_no,description=description,business_icon=icon[category])
        addBusiness_object.save()
        return redirect("map_location")
def mapLocation(request):
    if request.method=="GET":
        return render(request,"geo_app/vendor/map_location.html")
    if request.method=='POST':
        latitude=request.POST["lat"]
        longitude=request.POST["long"]
        email=request.session["sessionEmail"]
        obj=BusinessListing.objects.get(email=email)
        obj.location_lat=latitude
        obj.location_long=longitude
        obj.save()
        return redirect("vendorhome")

def user_email_existence(request):
    u_email_id= request.GET['u_email']
    data={
        'exist':Vendor.objects.filter(email__iexact=u_email_id).exists()
    }
    return JsonResponse(data)