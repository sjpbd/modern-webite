import os
from io import BytesIO
from django.core.files.base import ContentFile
from PIL import Image, ImageOps


def optimize_image_field(field_file, max_width=1200, quality=82):
    """
    Resize oversized images and convert PNG/JPEG uploads to lightweight WebP.
    Returns True if the field_file was replaced with an optimized WebP.
    """
    if not field_file or not getattr(field_file, 'name', None):
        return False

    ext = os.path.splitext(field_file.name)[1].lower()
    if ext in ('.svg', '.ico', '.webp', '.gif'):
        return False

    try:
        field_file.open('rb')
        raw_bytes = field_file.read()
        original_size = len(raw_bytes)

        with Image.open(BytesIO(raw_bytes)) as img:
            img = ImageOps.exif_transpose(img)

            if img.width > max_width:
                ratio = max_width / float(img.width)
                new_height = max(1, int(img.height * ratio))
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)

            if img.mode not in ('RGB', 'RGBA'):
                img = img.convert('RGBA' if 'A' in img.getbands() else 'RGB')

            out = BytesIO()
            img.save(out, format='WEBP', quality=quality, method=4)
            webp_bytes = out.getvalue()

        # Only replace if WebP is actually smaller
        if len(webp_bytes) >= original_size:
            return False

        base_name = os.path.splitext(os.path.basename(field_file.name))[0]
        new_name = f"{base_name}.webp"
        field_file.save(new_name, ContentFile(webp_bytes), save=False)
        return True
    except Exception:
        return False
