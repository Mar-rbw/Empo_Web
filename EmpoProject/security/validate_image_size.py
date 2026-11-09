from django.core.exceptions import ValidationError

from .constants import MAX_IMAGE_SIZE

def validate_image_size(image):
    if image.size > MAX_IMAGE_SIZE:
        raise ValidationError("La imagen no puede superar la 2MB")