from django.shortcuts import render,redirect
from django.http import HttpResponse
from.models import *
from django.contrib.auth.models import User,auth
from.form import *


# Create your views here.
def home(request):
    x=product.objects.all()
    y=category.objects.all()
    return render(request,'home.html',{'pro':x,'cat':y})

def productview(request,p_id):
    x=product.objects.get(id=p_id)
    return render(request,'productview.html',{'pro':x,})

def categoryview(request,c_id):
    x=product.objects.filter(category=c_id)
    return render(request,'category.html',{'pro':x,})

def saveuserfn(request):

    if request.method=="POST":
        a=request.POST['name']
        b=request.POST['email']
        c=request.POST['firstname']
        d=request.POST['lastname']
        e=request.POST['password']
        f=request.POST['confirmpassword']
        
        if e==f:
                if User.objects.filter(username=a).exists():
                    return render(request,'registration.html',{'er':"username taken"})
                elif User.objects.filter(email=b).exists():
                    return render(request,'registration.html',{'em':"Emailid taken"})
                        
                        
            
            
            
                else:
                    User.objects.create_user(username=a,email=b,first_name=c,last_name=d,password=e)
                    # return HttpResponse("user entered")  
                    return redirect('/login/')     
                    
                            
    else:
            #return HttpResponse("password not matching")
            return render(request,'registration.html',{'result':"passwordnotmatching"})
      

def logfn(request):
    
     if request.method == 'POST':
            u=request.POST['name']
            p=request.POST['password']
            x=auth.authenticate(username=u,password=p)
            if x:
             auth.login(request,x)
             return redirect('/')
            else:
             return render(request,'login.html',{'r':'invalid credentials'})
     else:
          return render(request,'login.html')       
def logoutfn(request):
     auth.logout(request)     
     return redirect('/login')  

def searchfn(request):
    a=request.GET['qw']
    x=product.objects.filter(name__icontains=a)
    return render(request,'searchresult.html',{'pro':x})     

def addproductfn(request):
     if request.method=='POST':
         f=ProductForm(request.POST,request.FILES)
         if f.is_valid():
             x=f.save(commit=False)
             x.us=request.user
             x.save()
             return redirect('/')
     f=ProductForm()
     return render(request,'addproduct.html',{'form':f})

def editproductfn(request,p_id):
     if request.method=='POST':
         p=product.objects.get(id=p_id)
         f=ProductForm(request.POST,request.FILES,instance=p)
         if f.is_valid():
             f.save()
             return redirect('/')
     else:      
        p=product.objects.get(id=p_id)

        f=ProductForm(instance=p)
        return render(request,'editproduct.html',{'form':f})

def deletefn(request,p_id):
    if request.method == 'POST':
        x=product.objects.get(id=p_id)
        x.delete()
        return redirect('/')
    else:
        x=product.objects.get(id=p_id)
        return render(request,'delete.html',{'del':x})
    