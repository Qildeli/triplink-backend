import re

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def only_numbers_validator(value):
    if not re.findall(r"^[0-9]+$", value):
        raise ValidationError(
            _("please provide valid number"),
            code="invalid_number",
        )
