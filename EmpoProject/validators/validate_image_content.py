from PIL import Image, UnidentifiedImageError
from django.core.exceptions import ValidationError

def validate_image_content(image):
    try:
        img = Image.open(imagen)
        img.verify()
    
    except (UnidentifiedImageError, OSError):
        raise ValidationError(
            "El archivo no contiene una imagen válida."
        )

    finally:
        image.seek(0)