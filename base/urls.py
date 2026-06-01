from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.home, name='home'),

    path('register/', views.register, name="register"),

    path('login/', views.login_view, name="login"),

    path('logout/', views.logout_view, name="logout"),
    
    path('room/', views.room, name="room"),

    path('room-detail/<int:id>/', views.room_detail, name="room-detail"),

    path('book-room/<int:id>/',views.Create_Booking,name="book-room"),

    path('booking-list/',views.booking_list,name="booking-list"),

    path('booking-detail/<int:id>/', views.booking_detail, name="booking-detail"),

    path('update-booking/<int:id>/edit',views.update_booking,name="update-booking"),

    path('cancel-booking/<int:id>/', views.cancel_booking, name="cancel-booking"),

    path('message/', views.contact_view, name="message"),

]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)