from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from django.template import loader
from django.contrib.auth.decorators import login_required
# from .models import Booking_LIst
from user.models import Booking_List
from admin_master.models import userList,vendor,feedback
from django.contrib import messages
from django.db.models import Q



# Create your views here.
def bookingList2(request):
    b=Booking_List.objects.all()
    a=loader.get_template('bookingList2.html')
    return HttpResponse(a.render({'rec':b}))

def userAllList(request):
    allUser = userList.objects.all()
    return render(request,'clientlist.html',{'allData':allUser})

def feedbackList(request):
    c=feedback.objects.all()
    a=loader.get_template('feedbackList.html')
    return HttpResponse(a.render({'x':c}))

def vendorsAddList(request):
       datas=vendor.objects.all()
       if request.POST:
          fullname=request.POST['fullname'].strip()
          email=request.POST['email'].strip()
          mobile=request.POST['mobile'].strip()
          services=request.POST['services'].strip()
          if vendor.objects.filter(Q(fullname=fullname) | Q(email=email) | Q(mobile=mobile)).exists():
              messages.error(request,'Already exist!')
              return redirect('vendorsAddList')
          else :
                data=vendor(fullname=fullname,email=email,mobile=mobile,services=services)
                data.save()
                messages.error(request,'Added successfully!')
                return redirect('vendorsAddList')
        
       return render(request,'vendorAdd-List.html',{'rec':datas})

def vendoredit(request):
    if request.POST:
        edit=request.POST['eid']
        data=vendor.objects.get(id=edit)
        response={'fullname':data.fullname,'email':data.email,'mobile':data.mobile,'services':data.services,'status':data.status,'editid':data.id}
        return JsonResponse(response) 

def vendordupdate(request):

    datas=vendor.objects.all()
    if request.POST:
        fullname=request.POST['fullname'].strip()
        email=request.POST['email'].strip()
        mobile=request.POST['mobile'].strip()
        services=request.POST['services'].strip()
        status=request.POST['status'].strip()
        if vendor.objects.filter(Q(fullname=fullname) | Q(email=email) | Q(mobile=mobile)).exists():
            messages.error(request,'Already exist!')
            return redirect('vendors')
        else :
            data=vendor(fullname=fullname,email=email,mobile=mobile,services=services,status=status)
            data.save()
            messages.error(request,'Added successfully!')
            return redirect('vendors')
        
    return render(request,'vendorList.html',{'rec':datas})
       
    # a=loader.get_template('vendorList.html')
    # return HttpResponse(a.render({'rec':datas}))
    
def vendoredit(request):
    if request.POST:
        edit=request.POST['eid']
        data=vendor.objects.get(id=edit)
        response={'fullname':data.fullname,'email':data.email,'mobile':data.mobile,'services':data.services,'status':data.status,'editid':data.id}
        return JsonResponse(response)    

def vendordelete(request):
    msg=''
    if request.POST:
        dptid=request.POST['id']
        data = vendor.objects.get(id=dptid)
        data.delete()
        msg = " successfully deleted "
    return JsonResponse({'delete':msg}) 
    
def vendordupdate(request):
    message=''
    id=request.POST['eid']
    fullname=request.POST['fullname'].strip()
    email=request.POST['email'].strip()
    mobile=request.POST['mobile'].strip()
    services=request.POST['services'].strip()
    status=request.POST['status'].strip()
            
    if  not fullname:
            messages.warning=(request,'please fill fullname')
            return redirect('vendordupdate')
           
    else:
          if not  email:  
              messages.warning=(request,'please fill email')
              return redirect('vendordupdate')
          
          elif not mobile:
              messages.warning=(request,'please fill mobile')

          elif vendor.objects.filter(Q(fullname=fullname) | Q(email=email) | Q(mobile=mobile) ).exclude(id=id).exists():
                  messages.error(request,"already Exists")
                  return redirect('vendordupdate')

          else:
                  
                  data=vendor.objects.get(id=id)
                  data.fullname=fullname
                  data.email=email
                  data.mobile=mobile
                  data.services=services
                  data.status=status
                  data.save()
                  messages.success(request,"successfully Added")   
                #   return redirect('admin_department')
    return JsonResponse({"msg":message})


def vendordelete(request):
    msg=''
    if request.POST:
        dptid=request.POST['id']
        data = vendor.objects.get(id=dptid)
        data.delete()
        msg = " successfully deleted "
    return JsonResponse({'delete':msg}) 

def changePassword(request):
    a=loader.get_template('changepswd.html')
    return HttpResponse(a.render())

