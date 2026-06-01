from django.contrib import admin

# Register your models here.
from .models import RoomCategory,Amenity,Room,RoomImage,Booking,Payment,Review,AmenityCategory,Contact

admin.site.register(RoomCategory)
admin.site.register(Amenity)
admin.site.register(Room)
admin.site.register(RoomImage)
admin.site.register(Booking)
admin.site.register(Payment)
admin.site.register(Review)
admin.site.register(AmenityCategory)
admin.site.register(Contact)
class RoomImageInline(admin.TabularInline):
    model=RoomImage
    extra=3
