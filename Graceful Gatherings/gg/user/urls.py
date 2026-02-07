"""
URL configuration for gg project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('index/',views.index,name='index'),
    path('profile/',views.profile,name='profile'),
    path('createEvent/',views.createEvent,name='createEvent'),
    path('packages/',views.packages,name='packages'),
    path('feedback/',views.feedback,name='feedback'),



    path('bookingList1/',views.bookingList1,name='bookingList1'),






# -----------:::::::::::::  URL for index page    :::::::::::::-------------


    path('U_index/',views.U_index,name='U_index'),
    # path('U_packageList/',views.U_packageList,name='U_packageList'),
    path('U_collaboraters/',views.U_collaboraters,name='U_collaboraters'),
    path('U_gallery/',views.U_gallery,name='U_gallery'),
    path('U_team/',views.U_team,name='U_team'),
    path('U_contact/',views.U_contact,name='U_contact'),
    path('U_packageList/',views.U_packageList,name='U_packageList'),



]
