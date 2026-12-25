from django.db.models.signals import pre_save
from django.dispatch import receiver
from .image_utils import optimize_image_field
from .models import (
    TeamMember, Brother, Obituary, Ministry, News, NewsImage,
    HeroSlide, HolyPerson, AboutPageConfig, AboutGalleryImage,
    SiteConfiguration,
)

# (Model, [(field_name, max_width), ...])
IMAGE_MODEL_FIELDS = [
    (TeamMember, [('image', 900)]),
    (Brother, [('image', 900)]),
    (Obituary, [('image', 900)]),
    (Ministry, [('image', 1200)]),
    (News, [('image', 1400)]),
    (NewsImage, [('image', 1400)]),
    (HeroSlide, [('image', 1600)]),
    (HolyPerson, [('image', 900)]),
    (AboutPageConfig, [('image1', 1200), ('image2', 1200)]),
    (AboutGalleryImage, [('image', 1200)]),
    (SiteConfiguration, [('logo', 600), ('provincial_image', 900)]),
]


def _optimize_instance_images(sender, instance, **kwargs):
    fields = dict(IMAGE_MODEL_FIELDS).get(sender, [])
    for field_name, max_width in fields:
        field_file = getattr(instance, field_name, None)
        if field_file and not getattr(field_file, '_committed', True):
            optimize_image_field(field_file, max_width=max_width)


for _model, _fields in IMAGE_MODEL_FIELDS:
    pre_save.connect(_optimize_instance_images, sender=_model, weak=False)
