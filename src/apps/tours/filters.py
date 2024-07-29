from django_filters import rest_framework as filters

from apps.hotels.models import Meals
from apps.tours.models import Tour, Transfers


class TourFilter(filters.FilterSet):
    """Filter class for the Tour instances."""

    location = filters.CharFilter(field_name="location", lookup_expr="icontains")
    min_views = filters.NumberFilter(field_name="views_count", lookup_expr="gte")
    max_views = filters.NumberFilter(field_name="views_count", lookup_expr="lte")
    transfer_type = filters.MultipleChoiceFilter(
        field_name="transfer_type",
        choices=[(tag.name, tag.value) for tag in Transfers],
        conjoined=False,
    )
    insurance = filters.BooleanFilter(field_name="insurance")
    recommended = filters.BooleanFilter(field_name="recommended")

    # Custom date filter
    date_range = filters.DateFromToRangeFilter(method="filter_by_date_range")

    # Hotel filters
    hotel_price = filters.RangeFilter(field_name="hotel__price")
    hotel_stars = filters.RangeFilter(field_name="hotel__stars")
    hotel_meal_type = filters.ChoiceFilter(
        field_name="hotel__meal_type",
        choices=[(meal.value, meal.value) for meal in Meals],
    )

    class Meta:
        model = Tour
        fields = (
            "location",
            "views_count",
            "transfer_type",
            "insurance",
            "hotel_price",
            "hotel_stars",
            "hotel_meal_type",
        )

    def filter_by_date_range(self, queryset, name, value):
        start_date = value.start
        end_date = value.stop
        if start_date and end_date:
            return queryset.filter(start_date__gte=start_date, end_date__lte=end_date)
        return queryset
