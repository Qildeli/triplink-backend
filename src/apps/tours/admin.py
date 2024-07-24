from django.contrib import admin

from .models import Tour, TourImage


class HotelInline(admin.TabularInline):
    model = Tour.hotel.through
    extra = 1
    verbose_name = "Related Hotel"
    verbose_name_plural = "Related Hotels"


class TourImageInline(admin.TabularInline):
    model = TourImage
    extra = 1


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = (
        "tour_name",
        "location",
        "start_date",
        "end_date",
        "available",
        "approved",
        "recommended",
        "views_count",
        "user",
    )
    search_fields = ("tour_name", "location")
    list_filter = (
        "available",
        "approved",
        "recommended",
        "transfer_type",
        "insurance",
        "start_date",
        "end_date",
    )
    inlines = (HotelInline, TourImageInline)
    filter_horizontal = ("hotel",)


@admin.register(TourImage)
class TourImageAdmin(admin.ModelAdmin):
    list_display = ("tour", "image")
