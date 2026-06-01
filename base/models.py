from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinValueValidator,MaxValueValidator
from django.core.exceptions import ValidationError


# Create your models here.

#Room Category- all type of room available
class RoomCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name
    
class AmenityCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Amenity(models.Model):
    category = models.ForeignKey(AmenityCategory, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)

    is_core = models.BooleanField(default=False)
    is_premium = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name}"

#Room - linked to : room category 1:N relationship, amenities M:N
class Room(models.Model):
    category = models.ForeignKey(RoomCategory,on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    amenities = models.ManyToManyField(Amenity, blank=True)
    capacity = models.IntegerField(default=1)
    is_available= models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering =['price']

    def __str__(self):
        return f"{self.name}"
      
class RoomImage(models.Model):
    """Multiple images per room"""
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="images")
    image=models.ImageField(upload_to="room_images/")
    is_primary =models.BooleanField(default=False)
    caption= models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Image for {self.room.name}" 
    
#many to many relationship exist between room and guest hence the junction table booking    
class Booking(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    num_guests=models.PositiveIntegerField(default=1)
    num_rooms=models.PositiveIntegerField(default=1)
    STATUS_CHOICES=(
        ('pending','Pending'),
        ('confirmed','Confirmed'),
        ('cancelled','Cancelled'),
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=12,decimal_places=2,default=0)
    special_requests=models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering =['-created_at']
    
    def __str__(self):
        return f"{self.user}-{self.room.name} ({self.check_in} to {self.check_out})"

    def nights(self):
        return ({self.check_out}-{self.check_in}).days


    def save(self,*args,**kwargs):
        if self.check_in and self.check_out:
            nights=({self.check_out}-{self.check_in}).days
            self.total_price = self.room.price*nights
        super().save(*args,**kwargs)
    

class Payment(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    STATUS_CHOICES=(
        ('pending','Pending'),
        ('paid','Paid'),      
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    payment_method = models.CharField(max_length=50) # still change this payment method to paystack or something, more professional
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for {self.booking}"
    
class Review(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="reviews")
    room = models.ForeignKey(Room, on_delete=models.CASCADE,related_name="reviews")
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])#still later change to 5 star ranking
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}-{self.room.name} {self.rating}review"
    
class Contact(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    guest_name=models.CharField(max_length=100)
    guest_email=models.EmailField()
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message
      

