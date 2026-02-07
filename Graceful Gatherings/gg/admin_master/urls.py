from django.urls import path
from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('bookingList2/',views.bookingList2,name='bookingList2'),
    path('userList/',views.userAllList,name='userList'),
    path('feedbackList/',views.feedbackList,name='feedbackList'),
    path('vendorsAddList/',views.vendorsAddList,name='vendorsAddList'),
    path('vendoredit/',views.vendoredit,name='vendoredit'),
    path('vendordupdate/',views.vendordupdate,name='vendordupdate'),
    path('vendordelete/',views.vendordelete,name='vendordelete'),

    path('changePassword/',views.changePassword,name='changePassword'),
    
    
    
    ]