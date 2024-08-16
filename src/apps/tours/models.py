import os
import sys
import uuid
from enum import Enum
from io import BytesIO

from django.core.files.uploadedfile import InMemoryUploadedFile
from django.db import models
from django.db.models import F, Min
from PIL import Image

from apps.base.models import BaseModel
from apps.hotels.models import Hotel
from apps.users.models import User
from apps.utils.signals.image_signals import register_events


def image_file_path(instance, filename):
    """Generate file path for new tour image."""

    ext = os.path.splitext(filename)[1]
    filename = f"{uuid.uuid4()}{ext}"

    return os.path.join("tours", filename)


def thumbnail_file_path(instance, filename):
    """Generate file path for new tour image."""

    ext = os.path.splitext(filename)[1]
    filename = f"{uuid.uuid4()}{ext}"

    return os.path.join("thumbnail", filename)


class Transfers(Enum):
    NONE = ""
    ONE_WAY = "One way"
    RETURN = "Return"


class Tour(BaseModel):
    """Model for tours"""

    tour_name = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(max_length=1250, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    available = models.BooleanField(default=True)
    approved = models.BooleanField(default=False)
    recommended = models.BooleanField(default=False)  # recommended by travelers
    views_count = models.IntegerField(default=0)  # counts how many times tour has viewed
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="tours", null=True, blank=True
    )  # provider who owns/registers tour
    hotel = models.ManyToManyField(Hotel, related_name="tours")
    transfer_type = models.CharField(
        max_length=20,
        choices=[(tag.name, tag.value) for tag in Transfers],
        default=Transfers.NONE,
    )
    insurance = models.BooleanField(default=False)

    def __str__(self):
        return self.tour_name

    @property
    def duration(self):
        if self.start_date and self.end_date:
            start_date = self.start_date
            end_date = self.end_date
            return (end_date - start_date).days
        return None

    @property
    def initial_price(self):
        hotels = self.hotel.all()
        if hotels.exists():
            return hotels.aggregate(Min("price"))["price__min"]
        return None

    def increment_views(self):
        self.views_count = F("views_count") + 1
        self.save(update_fields=["views_count"])


@register_events
class TourImage(BaseModel):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to=image_file_path)
    thumbnail = models.ImageField(upload_to=thumbnail_file_path, null=True, blank=True)

    def save(self, **kwargs):
        """Method for saving tour image in thumbnails."""

        img = Image.open(self.image)
        img_name = self.image.name.split(".")[0]

        output_width = 600

        width_percent = output_width / float(img.width)
        output_height = int((float(img.height) * float(width_percent)))

        output_size = (output_width, output_height)
        output_thumb = BytesIO()

        if img.height > 600 or img.width > 600:
            img.thumbnail(output_size)
            img.save(output_thumb, format="JPEG", quality=90)

        self.thumbnail = InMemoryUploadedFile(
            output_thumb,
            "ImageField",
            f"{img_name}_thumb.jpg",
            "image/jpeg",
            sys.getsizeof(output_thumb),
            None,
        )

        super(TourImage, self).save()
