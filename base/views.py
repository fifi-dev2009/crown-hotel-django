
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render,redirect
from django.contrib import messages
from django.utils import timezone
from django.db.models import Avg,Count,Q
from datetime import date,timedelta
from .models import Room,Booking,Review,Amenity
from .forms import BookingForm,ContactForm


def home(request):
    rooms= Room.objects.all()[:3]
    reviews = Review.objects.order_by('-created_at')[:4]
    form = ContactForm()
    context={'form':form}
    context={"hotel_name":"Crown","reviews":reviews,"rooms":rooms,"form":form}
    return render(request,'base/home.html', context)

# to create user account
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user )
        messages.success(request, f"Welcome, {user.username}! Your account has been created successfully!")
        return redirect("home")
    return render(request, 'base/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username=username, password=password)
        if user is not None:
            login(request,user)
            return redirect("home")

          
        else:
            context={'error':'Invalid Username or Password'}
            return render(request, 'base/login.html',context )
    
    return render(request,'base/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

#for room page 
def room(request):
    rooms_qs = Room.objects.filter(is_available=True).prefetch_related('images')

    category = request.GET.get('category', '')
    if category:
        rooms_qs = rooms_qs.filter(category=category)
    
    max_price = request.GET.get('max_price', '')
    if max_price:
        rooms_qs = rooms_qs.filter(price__lte=max_price)

    guest_count = request.GET.get('guest_count', '')
    if guest_count:
        rooms_qs = rooms_qs.filter(capacity__gte=guest_count)
    
    rooms_qs = rooms_qs.annotate(review_count=Count('reviews'), avg_rating=Avg('reviews__rating'))

    sort = request.GET.get('sort', '')
    if sort=='price_desc':
        rooms_qs = rooms_qs.order_by('-price') 
    else:
        rooms_qs = rooms_qs.order_by('price')
        
    # form =BookingForm(request.POST)
    # if request.method =='POST':
    #     if form.is_valid():
    #         form.save()

    context={"rooms":rooms_qs,'room_count':rooms_qs.count(),'selected_type':category,'sort':sort,'guest_count':guest_count,"hotel_name": "Crown",}
    return render(request, 'base/room.html',context)

def room_detail(request,id):
    room = get_object_or_404(
        Room.objects.prefetch_related('images','review_user'),
        id=id,
        is_available=True
        )
    
    avg_rating = room.reviews.aggregate(avg=Avg('rating'))['avg'] or 0
    review_count = room.reviews.count()

    similar_rooms = Room.objects.filter(
        is_available=True
    ).exclude(id=room.id).annotate(avg_rating=Avg('reviews__rating')).order_by('price')[:3]

    initial={
        'check_in': date.today()+ timedelta(days=1),
        'check_out': date.today() + timedelta(days=3)

    }
    booking_form = BookingForm(initial=initial)

    primary_image = room.images.filter(is_primary=True).first()
    gallery_images = room.images.all()
    context={"room":room, "hotel_name":"Crown", "avg_rating":round(avg_rating, 1), "review_count":review_count, "similar_rooms":similar_rooms, "booking_form":booking_form, "primary_image":primary_image, "gallery_images":gallery_images,'reviews':room.reviews.order_by('-created_at')}

    return render(request, 'base/room_detail.html',context)

@login_required
def Create_Booking(request, id):
    room = Room.objects.get( id=id)

    bookings = BookingForm(request.POST or None)

    if request.method == 'POST':
       
        if bookings.is_valid():
            booking = bookings.save(commit=False)
            
            booking.room = room
            booking.user = request.user 
            check_in = request.POST.get('check_in')
            check_out = request.POST.get('check_out')

            existing_bookings = Booking.objects.filter(
                room = room,
                check_in__lt = check_out,
                check_out__gt = check_in
                )

            if existing_bookings.exists():
                messages.error(request,"Room is already booked for other dates")

            else:

               booking.save()
               messages.success(request, "Booking successful!")
            
            return redirect ('booking-detail', id=booking.id)

    context={'bookings':bookings, 'room':room}
    return render(request,'base/booking_form.html',context)


def booking_list(request):
    if request.user.is_authenticated:
        bookings = Booking.objects.filter(user=request.user)
    else:
        bookings = Booking.objects.filter(user=None)


    context={'bookings':bookings}
    return render(request,'base/booking_list.html',context)

def booking_detail(request,id):
    booking = Booking.objects.get(id=id)
    context={'booking':booking}
    return render(request,'base/booking_detail.html',context)

def update_booking(request,id):
    booking = Booking.objects.get(id=id)

    if request.method == 'POST':
        bookings = BookingForm(request.POST, instance=booking)
        if bookings.is_valid():
            bookings.save()
            return redirect('booking-list')
    else:
        bookings = BookingForm(instance=booking)

    context={'bookings':bookings}
    return render(request,'base/booking_update.html',context)

def cancel_booking(request,id):
    booking = Booking.objects.get(id=id)
    booking.status = 'cancelled'
    booking.save()
    return redirect('booking-list')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            if request.user.is_authenticated:
                contact.user = request.user
            contact.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect('home')
    context={'form':form}
    return render(request,'base/home.html',context)