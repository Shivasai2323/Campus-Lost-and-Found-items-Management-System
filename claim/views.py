from django.shortcuts import render,redirect
from .models import claim
from products.models import products
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required(login_url='loginurl')
def claimitem(request,id):
    if request.method=='POST':
        item=products.objects.get(id=id)

        if item:
            claim.objects.create(student=request.user,item=item)
        return redirect('displayallurl')
    
@login_required(login_url='loginurl')
def myclaim(request):
    print(request.user)
    try:
        user=request.user
        print(user)
        items=claim.objects.filter(student=user)
        print(items)
    except claim.DoesNotExist:
        return render(request,'myclaim.html',{'msg':'no items are claimed'})

    return render(request,'myclaim.html',{'items':items})


    