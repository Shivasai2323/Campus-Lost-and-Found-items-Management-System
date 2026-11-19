from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from .models import User
from django.contrib.auth.decorators import login_required
# Create your views here.


def register(request):
    if request.method=='GET':
        return render(request,'register.html')
    elif request.method=='POST':
        data1=request.POST.dict()
        
        name=request.POST.get('username','').strip()
        email=request.POST.get('email','').strip()
        password=request.POST.get('password','').strip()
        confirmpassword=request.POST.get('confirm_password','').strip()
        if password != confirmpassword:
            return render(request,'register.html',{'msg':'password not match'})
        
        
        if not User.objects.filter(email=email).exists():
            print('abc')
            User.objects.create_user(
                username=name,
                email=email,
                password=password
            )
            return render(request,'login.html')
        else:
            return render(request,'register.html',{'msg':'email already exists'})
        


        
def login_view(request):
    if request.method=='GET':
        return render(request,'login.html')
    elif request.method=='POST':
        data1=request.POST.dict()
        email=request.POST.get('email','').strip()
        password=request.POST.get('password','').strip()
        print(data1)          
        if User.objects.filter(email=email).exists():
            user_obj=User.objects.get(email=email)
            user=authenticate(request,
                              email=email,
                              password=password)
            
            if user is not None:
                login(request, user)
                print("Login successful")
                return redirect('homeurl')
            else:
                print("Invalid  password")
                msg='invalid password'

        else:
            msg='email not found'
        return render(request,'login.html',{'msg':msg})
        
        


def logout_view(request):
    logout(request)
    return redirect('loginurl')

def forgetpassword(request):
    if request.method=='GET':
        return render(request,'forgetpassword.html')
    elif request.method=='POST':
        print('this is the forget view')
        username=request.POST.get('username','').strip()
        email=request.POST.get('email','').strip()
        password=request.POST.get('password','').strip()
        confirmpassword=request.POST.get('confirm_password','').strip()
        print(password,confirmpassword)
        if not (password == confirmpassword):
            print(password,confirmpassword)
            return render(request,'forgetpassword.html',{'msg':'passoword not matched'})
            
        
        if User.objects.filter(username=username).exists():
            if User.objects.filter(email=email).exists():
                if User.objects.get(username=username,email=email):
                    user=User.objects.get(email=email)
                    user.set_password(password)
                    user.save()
                    return redirect('loginurl')
                else:
                    msg='username and email not matched '
            else:
                msg='email not found'
        else:
            msg='username not found'
        return render(request,'forgetpassword.html',{'msg':msg})

