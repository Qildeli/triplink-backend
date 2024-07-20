from django_filters import rest_framework as filters

from apps.tours.models import Tour


class TourFilter(filters.FilterSet):
    location = filters.CharFilter(field_name="location", lookup_expr="icontains")
    start_date = filters.DateFilter(field_name="start_date")
    min_views = filters.NumberFilter(field_name="views_count", lookup_expr="gte")
    max_views = filters.NumberFilter(field_name="views_count", lookup_expr="lte")

    class Meta:
        model = Tour
        fields = ("location", "start_date", "views_count")
