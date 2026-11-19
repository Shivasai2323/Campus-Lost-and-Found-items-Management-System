from django.shortcuts import render,redirect
from .models import products
from claim.models import claim
from django.contrib.auth.decorators import login_required
# Create your views here.



@login_required(login_url='loginurl')
def itemdetails(request):
    if request.method=='GET':
        return render(request,'report1.html')
    elif request.method=='POST':
        student=request.user
        name=request.POST.get('name','').strip()
        description=request.POST.get('description','').strip()
        category=request.POST.get('category','').strip()
        location=request.POST.get('location','').strip()
        status=request.POST.get('status')

        products.objects.create(name=name,
                                description=description,
                                Category=category,
                                location=location,
                                status=status,
                                student=request.user)
        


        return redirect('homeurl')

    
@login_required(login_url='loginurl')
def displayitems(request):
    
    if request.method=='GET':
        user=request.user
        losts=products.objects.filter(student=user,status='LOST')
        founds=products.objects.filter(student=user,status='FOUND')

        losts_msg=''
        found_msg=''
        if len(losts)==0:
            losts_msg='no lost items are reported'
            
        if len(founds)==0:
            found_msg='no found items are reported'

        return {
            'losts':losts,
            'founds':founds,
            'losts_msg':losts_msg,
            'found_msg':found_msg
        }

        
@login_required(login_url='loginurl')
def home(request):
    if request.method=='GET':
        context={'user':request.user}
        context.update(dashboard(request))
        context.update(displayitems(request))

        return render(request,'home1.html',context)
    
def displayitemsall(request):
    if request.method=='GET':
        user=request.user
        items=products.objects.exclude(student=user)
        claimitem=claim.objects.all()
        itemsall=items.exclude(id__in=claimitem.values_list('item_id', flat=True))
        if itemsall:
            return render(request,'displayitems.html',{'items':itemsall})
        else:
                    
            return render(request,'displayitems.html',{'msg':'no lost or found are posted'})


def dashboard(request):
    if request.method=='GET':
        lost=products.objects.filter(status='LOST' ,student=request.user)
        found=products.objects.filter(status='FOUND',student=request.user)
        items=products.objects.filter(student=request.user)
        claims=claim.objects.filter(student=request.user)

        lost_count=lost.count()
        found_count=found.count()
        items_count=items.count()
        claims_count=claims.count()

        return {'lost_count':lost_count,
                 'found_count':found_count,
                 'items_count':items_count,
                 'claims_count':claims_count}
        
    