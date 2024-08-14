from io import BytesIO

from django.core.files.base import ContentFile
from django.db.models.signals import pre_save
from PIL import Image


def register_events(model=None):
    pre_save.connect(_pre_save_receiver, sender=model)
    return model


def _pre_save_receiver(instance, **kwargs):
    """signal to compress image before saving"""

    if instance.image:
        img = Image.open(instance.image)
        img = img.convert("RGB")

        img_io = BytesIO()
        img.save(img_io, format="JPEG", optimize=True, quality=20)

        img_content = ContentFile(img_io.getvalue(), instance.image.name)
        instance.image.save(instance.image.name, img_content, save=False)
