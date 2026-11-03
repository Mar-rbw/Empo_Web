

def validate_image_size(self):
    if self.size > 2 * 1024 * 1024:
        raise ValidationError("La imagen no puede superar la 2MB")
