from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from .models import *

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username','email','password','first_name','last_name',
                  'age','phone_number','role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Incorrect username or password")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user' : {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserReviewProfileSerializer(serializers.ModelSerializer):
    country = CountrySerializer()
    class Meta:
        model = UserProfile
        fields = ['username','user_image','country']

class UserReviewOwnerProfileSerializer(serializers.ModelSerializer):
    country = CountrySerializer()
    class Meta:
        model = UserProfile
        fields = ['username']

class CityHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']

class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name','city_image']


class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['image']

class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['room_image']

class RoomListSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['room_type','room_number','room_status','price','room_images']

class RoomDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'


class RoomCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

class HotelListSerializer(serializers.ModelSerializer):
    hotel_images = HotelImageSerializer(read_only=True,many=True)
    city = CityHotelSerializer()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id','hotel_name', 'hotel_images','city','description','stars','get_avg_rating','get_count_rating']


    def get_avg_rating(self, obj):
        return obj.avg_rating

    def get_count_rating(self, obj):
        return obj.get_count_rating

class HotelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'

class CityDetailSerializer(serializers.ModelSerializer):
    city_hotels = HotelListSerializer(read_only=True,many=True)
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image','city_hotels']

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name','service_logo']

class ReviewSerializer(serializers.ModelSerializer):
    user = UserReviewProfileSerializer()
    class Meta:
        model = Review
        fields = ['user','stars','comment']

class ReviewSerializer(serializers.ModelSerializer):
    user = UserReviewProfileSerializer()
    class Meta:
        model = Review
        fields = ['user','stars','comment']

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class HotelDetailSerializer(serializers.ModelSerializer):
    hotel_services = ServiceSerializer(many=True,read_only=True)
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    hotel_rooms = RoomListSerializer(many=True)
    reviews = ReviewSerializer(many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    city = CityHotelSerializer()
    country = CountrySerializer()
    owner = UserReviewOwnerProfileSerializer()
    class Meta:
        model = Hotel
        fields = ['hotel_name','stars','address','city','country','description','owner',
                  'hotel_services','hotel_images','hotel_rooms','reviews','get_avg_rating','get_count_rating']

    def get_avg_rating(self, obj):
        return obj.avg_rating

    def get_count_rating(self, obj):
        return obj.get_count_rating



class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'



