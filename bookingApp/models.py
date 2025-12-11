from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import Choices
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_name = models.CharField(max_length=50,unique=True)
    country_image = models.ImageField(upload_to='country_images/')
    def __str__(self):
        return self.country_name

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(12),
                                                       MaxValueValidator(100)],
                                           null=True, blank=True)
    ROLE_CHOICES = (
        ('client', 'client'),
        ('owner', 'owner'),
    )
    role = models.CharField(choices=ROLE_CHOICES,default='client')
    created_date = models.DateTimeField(auto_now_add=True)
    user_image = models.ImageField(null=True,blank=True,upload_to='user_images/')
    country = models.ForeignKey(Country, on_delete=models.CASCADE,null=True,blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'

class City(models.Model):
    city_name = models.CharField(max_length=50,unique=True)
    city_image = models.ImageField(upload_to='city_images/')

    def __str__(self):
        return f'{self.city_name}'

class Hotel(models.Model):
    hotel_name = models.CharField(max_length=50,unique=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE,related_name='city_hotels')
    stars = models.IntegerField(choices=[(i, str(i))for i in range(1,6)])
    address = models.CharField(max_length=100)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    description = models.TextField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    def __str__(self):
        return f'{self.hotel_name}'

    def get_avg_rating(self):
        all_reviews = self.reviews.all()
        if all_reviews.exists():
            avg_rate = round(sum([i.stars for i in all_reviews]) / all_reviews.count(),1)
            if avg_rate > 7:
                return {'avg_rating': avg_rate,'comment':'Хорошо'}
            elif avg_rate > 8:
                return {'avg_rating': avg_rate,'comment':'Отлично'}
            elif avg_rate > 9:
                return {'avg_rating': avg_rate,'comment':'Превосходно'}
            else:
                return {'avg_rating': avg_rate,'comment':'Нормально'}
        return 0

    def get_count_rating(self):
        return self.reviews.count()

class Service(models.Model):
    service_name = models.CharField(max_length=50)
    service_logo = models.ImageField(upload_to='service_images/')
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,related_name='hotel_services')

    def __str__(self):
        return f'{self.service_name}'

class HotelImage(models.Model):
    image = models.ImageField(upload_to='hotel_images/')
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,related_name='hotel_images')

    def __str__(self):
        return f'{self.hotel}'

class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,related_name='hotel_rooms')
    room_number = models.PositiveSmallIntegerField()
    STATUS_CHOICES = (
            ('free','free'),
            ('booked','booked'),
            ('occupied','occupied'),
    )
    room_status = models.CharField(choices=STATUS_CHOICES,default='free')
    TYPE_CHOICES = (
        ('LUX','LUX'),
        ('HALF-LUX','HALF-LUX'),
        ('ONE-SUITE','ONE-SUITE'),
        ('TWO-SUITE','TWO-SUITE'),
    )
    room_type = models.CharField(choices=TYPE_CHOICES)
    description_room = models.TextField()
    price = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.room_number},{self.hotel}'
class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE,related_name='room_images')
    room_image = models.ImageField(upload_to='room_images/')

    def __str__(self):
        return f'{self.room}'

class Booking(models.Model):
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.client},{self.hotel}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE,related_name='reviews_user')
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,related_name='reviews')
    stars = models.IntegerField(choices=[(i, str(i))for i in range(1,10)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user},{self.hotel}'

