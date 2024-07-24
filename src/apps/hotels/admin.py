from django.contrib import admin

from apps.hotels.models import Hotel


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ("name", "stars", "price", "meal_type", "website_url")
    search_fields = ("name",)
    list_filter = ("stars", "meal_type")
