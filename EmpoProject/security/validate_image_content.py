import warnings

from django.core.exceptions import ValidationError
from PIL import Image

from .constants import (
    ALLOWED_IMAGE_FORMATS,
    MAX_IMAGE_HEIGHT,
    MAX_IMAGE_PIXELS,
    MAX_IMAGE_WIDTH,
)


def validate_image_content(image):
    try:
        image.seek(0)

        with warnings.catch_warnings():
            warnings.simplefilter(
                "error",
                Image.DecompressionBombWarning,
            )

            img = Image.open(image)

            if img.format not in ALLOWED_IMAGE_FORMATS:
                raise ValidationError(
                    "Solo se permiten imágenes JPEG o PNG."
                )

            ancho, alto = img.size

            if (
                ancho > MAX_IMAGE_WIDTH
                or alto > MAX_IMAGE_HEIGHT
                or ancho * alto > MAX_IMAGE_PIXELS
            ):
                raise ValidationError(
                    "La imagen supera las dimensiones permitidas."
                )

            img.verify()

    except (
        OSError,
        SyntaxError,
        Image.DecompressionBombError,
        Image.DecompressionBombWarning,
    ) as exc:
        raise ValidationError(
            "La imagen es inválida o supera los límites de seguridad."
        ) from exc

    finally:
        image.seek(0)