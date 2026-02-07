from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from .models import Booking_List,feedback_db
from django.contrib import messages


# Create your views here.
def index(request):
    a=loader.get_template('index-UD.html')
    return HttpResponse(a.render())

def profile(request):
    a=loader.get_template('profile.html')
    return HttpResponse(a.render())

def packages(request):
    a=loader.get_template('packageList.html')
    return HttpResponse(a.render())

def feedback(request):
    message = ''
    if request.POST:
        name = request.POST['name']
        feedback = request.POST['message']
        if not name or not feedback:
            message="Please provide both fields"
        else :
            feed = feedback_db(fullName=name,feedback=feedback)
            feed.save()
    records=feedback_db.objects.all()
    a=loader.get_template('feedback.html')
    return HttpResponse(a.render({'message':message,'records':records}))

def bookingList1(request):
    a=loader.get_template('bookingList1.html')
    return HttpResponse(a.render())


def createEvent(request):
    if request.method == 'POST':
        Name = request.POST['name']
        Address = request.POST['address']
        Booking_Date = request.POST['bookingDate']
        DateOfWedding = request.POST['dateOfWedding']
        EndDateOfWedding = request.POST['endDateOfWedding']
        GuestCount = request.POST['guestCount']
        Venue = request.POST['venue']
        AdditionalRequirements = request.POST['otherRequirments']
        Package = request.POST['package_rate']
        Contact = request.POST['contact']
        Email = request.POST['email']

        if not Contact or not Email:
            messages.warning(request, 'Please fill both contact and email')
        elif Booking_List.objects.filter(contact=Contact).exists():
            messages.warning(request, 'Contact number already exists')
        elif Booking_List.objects.filter(email=Email).exists():
            messages.error(request, 'Email already exists')
        else:
            Book = Booking_List(name=Name, address=Address, contact=Contact, email=Email,
                                booking_date=Booking_Date, date_of_wedding=DateOfWedding,
                                end_date_of_wedding=EndDateOfWedding, guest_count=GuestCount,
                                venue=Venue, additional_requirement=AdditionalRequirements,
                                selected_package=Package)
            Book.save()
            messages.success(request, 'Successfully added')

    records = Booking_List.objects.all()
    template = loader.get_template('registration.html')
    context = {'records': records}
    return HttpResponse(template.render(context, request))  



# ---------------::::::::::::::::::: view for index page starts Here::::::::::::::::::-----------------




def U_index(request):
    a=loader.get_template('U_index.html')
    return HttpResponse(a.render())

def U_collaboraters(request):
    a=loader.get_template('U_collaboraters.html')
    return HttpResponse(a.render())

def U_gallery(request):
    a=loader.get_template('U_gallery.html')
    return HttpResponse(a.render())

def U_team(request):
    a=loader.get_template('U_team.html')
    return HttpResponse(a.render())

def U_contact(request):
    a=loader.get_template('U_contact.html')
    return HttpResponse(a.render())

def U_packageList(request):
    a=loader.get_template('U_packageList.html')
    return HttpResponse(a.render())

