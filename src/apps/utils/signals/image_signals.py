from django.db.models.signals import pre_save
from PIL import Image


def register_events(model=None):
    pre_save.connect(_pre_save_receiver, sender=model)
    return model


def _pre_save_receiver(sender, instance, **kwargs):
    """signal to compress image before saving"""

    if not instance.pk:
        if instance.image:
            with Image.open(kwargs["instance"].image.path) as image:
                image.save(kwargs["instance"].image.path, optimize=True, quality=50)
