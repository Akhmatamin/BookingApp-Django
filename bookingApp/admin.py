from django.contrib import admin
from django.contrib.admin import TabularInline

from .models import Country,UserProfile,City,Hotel,Service,HotelImage,Room,RoomImage,Booking,Review
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin

class HotelImageInline(TabularInline):
    model = HotelImage
    extra = 1

class HotelServiceInline(TabularInline, TranslationInlineModelAdmin):
    model = Service
    extra = 1

class RoomImageInline(TabularInline):
    model = RoomImage
    extra = 1


@admin.register(Hotel)
class CountryAdmin(TranslationAdmin):
    inlines = (HotelImageInline,HotelServiceInline,)
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



@admin.register(Room)
class CountryAdmin(TranslationAdmin):
    inlines = (RoomImageInline,)
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Country, City)
class CountryAdmin(TranslationAdmin):

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

admin.site.register(UserProfile)
admin.site.register(Booking)
admin.site.register(Review)

# Register your models here.
