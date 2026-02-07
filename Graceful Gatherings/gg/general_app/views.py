from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.decorators import login_required
# from userDash.models import BookingList
from django.views.decorators.csrf import csrf_exempt
from admin_master.models import userList


def login(request):
    a=loader.get_template('login.html')
    return HttpResponse(a.render())

def signup(request):
    if request.POST:
        userName=request.POST['name']
        userEmail = request.POST['email']
        userMob = request.POST['mobile']
        userPassword = request.POST['password']
        newUser = userList(fullName = userName,email=userEmail,mobile=userMob,password=userPassword)
        print(newUser)
        newUser.save()
        return redirect('login')
    a=loader.get_template('sign_up.html')
    return HttpResponse(a.render())

def resetPassword(request):
    a=loader.get_template('resetPassword.html')
    return HttpResponse(a.render())

