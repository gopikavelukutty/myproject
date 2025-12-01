from django.shortcuts import render,HttpResponse,HttpResponseRedirect
from .models import Userprofile
from django.contrib.auth import authenticate


# Create your views here.
def index(request):
    return render(request,'index.html')


def login(request):
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        user=authenticate(request,email=email,password=password)
        if user is not None:
           return HttpResponse('Login Successfull')
        else:
           return HttpResponse('Invalid credentials')
    return render(request,'login.html')


def register(request):
    if request.method=='POST':
        username=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        phonenumber=request.POST.get('phonenumber')
        address=request.POST.get('address')
        dob=request.POST.get('dob')
        user=Userprofile.objects.create_user(username=username,password=password,email=email,phonenumber=phonenumber,dob=dob,address=address,name=username)
        user.save()
        return HttpResponse("User Registered Suucessfully")
        return HttpResponseRedirect('/indexapp/login')
    return render(request,'register.html')
