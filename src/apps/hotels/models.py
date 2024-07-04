from enum import Enum

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.base.models import BaseModel


class Meals(Enum):
    NONE = ""
    BREAKFAST = "Breakfast"
    BREAKFAST_AND_DINNER = "BreakfastAndDinner"
    ALL_INCLUSIVE = "AllInclusive"


class Hotel(BaseModel):
    name = models.CharField(max_length=255)
    stars = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)], default=None
    )
    price = models.DecimalField(max_digits=10, decimal_places=2)
    meal_type = models.CharField(
        choices=[(meal.value, meal.value) for meal in Meals],
        null=True,
        blank=True,
        default=Meals.NONE,
    )
    website_url = models.URLField(max_length=556, null=True, blank=True)

    def __str__(self):
        return self.name
