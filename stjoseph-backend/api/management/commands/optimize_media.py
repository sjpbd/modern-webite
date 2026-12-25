import os
from django.core.management.base import BaseCommand
from api.image_utils import optimize_image_field
from api.signals import IMAGE_MODEL_FIELDS


class Command(BaseCommand):
    help = 'Convert existing large PNG/JPEG media files to optimized WebP images.'

    def handle(self, *args, **options):
        converted = 0
        bytes_saved = 0

        for model, fields in IMAGE_MODEL_FIELDS:
            for obj in model.objects.all():
                updated_fields = []
                for field_name, max_width in fields:
                    field_file = getattr(obj, field_name, None)
                    if not field_file or not getattr(field_file, 'name', None):
                        continue

                    try:
                        old_path = field_file.path
                        old_size = os.path.getsize(old_path) if os.path.exists(old_path) else 0
                    except Exception:
                        old_path = None
                        old_size = 0

                    if optimize_image_field(field_file, max_width=max_width):
                        updated_fields.append(field_name)
                        try:
                            new_size = os.path.getsize(field_file.path)
                            bytes_saved += max(0, old_size - new_size)
                            if old_path and old_path != field_file.path and os.path.exists(old_path):
                                os.remove(old_path)
                        except Exception:
                            pass
                        converted += 1

                if updated_fields:
                    obj.save(update_fields=updated_fields)

        mb_saved = bytes_saved / (1024 * 1024)
        self.stdout.write(
            self.style.SUCCESS(f'Optimized {converted} images, saved {mb_saved:.2f} MB.')
        )
