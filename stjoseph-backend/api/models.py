"""
Models for St. Joseph Province API
"""

from django.db import models
from django.utils.text import slugify


class TeamMember(models.Model):
    """Administration team members"""
    ROLE_CHOICES = [
        ('provincial', 'Provincial Superior'),
        ('vicar', 'Vicar Provincial'),
        ('councilor', 'Councilor'),
        ('treasurer', 'Treasurer'),
        ('secretary', 'Secretary'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    custom_role = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to='team/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        indexes = [
            models.Index(fields=['is_active', 'order']),
        ]

    def __str__(self):
        return f"{self.name} - {self.get_role_display()}"


class Brother(models.Model):
    """Brothers directory"""
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='brothers/', blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    date_of_profession = models.DateField(blank=True, null=True)
    current_ministry = models.CharField(max_length=300, blank=True, null=True)
    location = models.CharField(max_length=200, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        indexes = [
            models.Index(fields=['is_active', 'name']),
        ]

    def __str__(self):
        return f"Br. {self.name}"

    @property
    def first_letter(self):
        return self.name[0].upper() if self.name else ''


class Obituary(models.Model):
    """Obituary for departed brothers"""
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='obituaries/', blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    date_of_death = models.DateField()
    date_of_profession = models.DateField(blank=True, null=True)
    years_of_service = models.PositiveIntegerField(blank=True, null=True)
    biography = models.TextField()
    quote = models.TextField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order (lower numbers appear first)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', '-date_of_death']
        verbose_name_plural = 'Obituaries'

    def __str__(self):
        return f"Br. {self.name} ({self.date_of_death.year})"


class MinistryCategory(models.Model):
    """Categories for ministries"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Ministry Categories'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Ministry(models.Model):
    """Ministries and apostolates"""
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(MinistryCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='ministries')
    image = models.ImageField(upload_to='ministries/', blank=True, null=True)
    description = models.TextField()
    location = models.CharField(max_length=200, blank=True, null=True)
    district = models.CharField(max_length=100, blank=True, null=True)
    latitude = models.DecimalField(max_digits=10, decimal_places=8, blank=True, null=True)
    longitude = models.DecimalField(max_digits=11, decimal_places=8, blank=True, null=True)
    contact_person = models.CharField(max_length=200, blank=True, null=True)
    contact_email = models.EmailField(blank=True, null=True)
    contact_phone = models.CharField(max_length=50, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Ministries'
        indexes = [
            models.Index(fields=['is_active', 'category']),
            models.Index(fields=['slug']),
            models.Index(fields=['district']),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class News(models.Model):
    """News and announcements"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    excerpt = models.TextField(blank=True, null=True)
    content = models.TextField()
    image = models.ImageField(upload_to='news/', blank=True, null=True)
    author = models.CharField(max_length=200, blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    published_date = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_date', '-created_at']
        verbose_name_plural = 'News'
        indexes = [
            models.Index(fields=['is_published', '-published_date']),
            models.Index(fields=['is_featured', '-published_date']),
            models.Index(fields=['slug']),
        ]

    def __str__(self):
        return self.title


class NewsImage(models.Model):
    """Additional gallery images for a News article"""
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name='gallery_images')
    image = models.ImageField(upload_to='news/gallery/')
    caption = models.CharField(max_length=250, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'News Gallery Image'
        verbose_name_plural = 'News Gallery Images'

    def __str__(self):
        return self.caption or f"{self.news.title} - Image #{self.pk}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Resource(models.Model):
    """Resources like Newsnotes, Projects, Constitutions"""
    CATEGORY_CHOICES = [
        ('newsnotes', 'Newsnotes'),
        ('projects', 'Projects'),
        ('constitutions', 'Constitutions'),
        ('publications', 'Publications'),
        ('documents', 'Documents'),
        ('magazines', 'Digital Magazine'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=300)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to='resources/')
    thumbnail = models.ImageField(upload_to='resources/thumbnails/', blank=True, null=True)
    file_size = models.CharField(max_length=50, blank=True, null=True)
    download_count = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['is_published', 'category']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True, null=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class FAQ(models.Model):
    """Frequently Asked Questions"""
    question = models.CharField(max_length=500)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question


class Quote(models.Model):
    """Words of Wisdom quotes"""
    text = models.TextField()
    author = models.CharField(max_length=200)
    author_title = models.CharField(max_length=300, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.author}: {self.text[:50]}..."


class HeroSlide(models.Model):
    """Hero slider images, uploaded videos, or YouTube videos"""
    MEDIA_TYPE_CHOICES = [
        ('image', 'Image'),
        ('video', 'Uploaded Video (MP4/WebM)'),
        ('youtube', 'YouTube Video Link'),
    ]

    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True, null=True)
    media_type = models.CharField(max_length=20, choices=MEDIA_TYPE_CHOICES, default='image')
    image = models.ImageField(
        upload_to='hero/',
        blank=True,
        null=True,
        help_text='Required for Image slides; optional poster/thumbnail for Video slides.'
    )
    video = models.FileField(
        upload_to='hero/videos/',
        blank=True,
        null=True,
        help_text='Upload an MP4 or WebM video (recommended <= 15 MB).'
    )
    youtube_url = models.URLField(
        max_length=500,
        blank=True,
        null=True,
        help_text='Paste a YouTube link (e.g. https://www.youtube.com/watch?v=... or https://youtu.be/...).'
    )
    button_text = models.CharField(max_length=100, blank=True, null=True)
    button_link = models.CharField(max_length=300, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.media_type == 'image' and not self.image:
            raise ValidationError({'image': 'Please upload an image for an Image slide.'})
        if self.media_type == 'video' and not self.video:
            raise ValidationError({'video': 'Please upload a video file for an Uploaded Video slide.'})
        if self.media_type == 'youtube' and not self.youtube_url:
            raise ValidationError({'youtube_url': 'Please enter a YouTube URL for a YouTube Video slide.'})

    def __str__(self):
        return f"{self.title} ({self.get_media_type_display()})"


class SiteConfiguration(models.Model):
    """Global site configuration and settings"""
    site_name = models.CharField(max_length=200, default='St. Joseph Province')
    site_tagline = models.CharField(max_length=300, blank=True, null=True)
    logo = models.ImageField(upload_to='settings/', blank=True, null=True, help_text="Upload the navbar logo")
    favicon = models.ImageField(upload_to='settings/', blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    footer_text = models.TextField(blank=True, null=True)
    
    # Provincial Message Section
    provincial_name = models.CharField(max_length=200, blank=True, null=True, default="Rev. Br. Subal Lawrence Rozario, CSC")
    provincial_image = models.ImageField(upload_to='settings/', blank=True, null=True, help_text="Image of the Provincial")
    provincial_message = models.TextField(blank=True, null=True, default="Welcome to the St. Joseph Province website...")

    class Meta:
        verbose_name = 'Site Configuration'
        verbose_name_plural = 'Site Configuration'

    def __str__(self):
        return self.site_name


class SiteSetting(models.Model):
    """Site-wide settings"""
    key = models.CharField(max_length=100, unique=True)
    value = models.TextField()
    description = models.CharField(max_length=300, blank=True, null=True)

    def __str__(self):
        return self.key


class HistoryEvent(models.Model):
    """Timeline events for history page"""
    year = models.PositiveIntegerField()
    title = models.CharField(max_length=300)
    description = models.TextField()
    image = models.ImageField(upload_to='history/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['year', 'order']

    def __str__(self):
        return f"{self.year} - {self.title}"


class HolyPerson(models.Model):
    """Holy Men & Women of the Congregation"""
    STATUS_CHOICES = [
        ('saint', 'Saint'),
        ('blessed', 'Blessed'),
        ('venerable', 'Venerable'),
        ('servant', 'Servant of God'),
    ]

    name = models.CharField(max_length=200)
    title = models.CharField(max_length=100, choices=STATUS_CHOICES)
    slug = models.SlugField(unique=True, blank=True)
    image = models.ImageField(upload_to='holy_persons/', blank=True, null=True)
    banner_image = models.ImageField(upload_to='holy_persons/banners/', blank=True, null=True)
    short_description = models.TextField(blank=True, null=True, help_text="Brief intro for list view")
    biography = models.TextField()
    
    # Life dates
    birth_date = models.DateField(blank=True, null=True)
    birth_place = models.CharField(max_length=200, blank=True, null=True)
    death_date = models.DateField(blank=True, null=True)
    death_place = models.CharField(max_length=200, blank=True, null=True)
    
    # Sainthood milestones
    feast_day = models.CharField(max_length=100, blank=True, null=True, help_text="e.g. 'January 20'")
    beatification_date = models.DateField(blank=True, null=True)
    canonization_date = models.DateField(blank=True, null=True)
    
    patronage = models.CharField(max_length=300, blank=True, null=True)
    quote = models.TextField(blank=True, null=True)
    
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title', 'name']
        verbose_name = 'Holy Person'
        verbose_name_plural = 'Holy Persons'
        indexes = [
            models.Index(fields=['is_active', 'title']),
            models.Index(fields=['slug']),
        ]

    def __str__(self):
        return f"{self.get_title_display()} {self.name}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

class AboutPageConfig(models.Model):
    """Configuration for the About Us page, including Mission, Vision, and images."""
    mission_title = models.CharField(max_length=200, default="Our Mission")
    mission_text = models.TextField(default="To be a community of faith, service, and education, following the vision of Blessed Basil Moreau, founder of the Congregation of Holy Cross. We are dedicated to educating hearts and minds, serving the poor and marginalized, and building God's kingdom in Bangladesh and beyond.")

    vision_title = models.CharField(max_length=200, default="Our Vision")
    vision_text = models.TextField(default="To be a beacon of hope and transformation, forming men and women of competence, conscience, and compassion who will make a positive difference in society. We strive to be a community that witnesses to the love of God through our educational, pastoral, and social ministries.")

    values_title = models.CharField(max_length=200, default="Our Values")
    values_text = models.TextField(default="Faith, Excellence, Service, Community, and Justice. These values guide everything we do, from the classroom to the parish, from the rehabilitation center to the remote villages where we serve.")

    image1 = models.ImageField(upload_to='about/', blank=True, null=True, help_text="First image for Mission & Vision section")
    image2 = models.ImageField(upload_to='about/', blank=True, null=True, help_text="Second image for Mission & Vision section")

    def __str__(self):
        return "About Page Configuration"


class AboutGalleryImage(models.Model):
    """Multiple images for the Home page About section auto-changing gallery"""
    config = models.ForeignKey(
        AboutPageConfig,
        on_delete=models.CASCADE,
        related_name='gallery_images'
    )
    image = models.ImageField(upload_to='about/gallery/')
    caption = models.CharField(max_length=200, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Home About Gallery Image'
        verbose_name_plural = 'Home About Gallery Images'

    def __str__(self):
        return self.caption or f"About Gallery Image #{self.pk}"

    class Meta:
        verbose_name = "About Page Configuration"
        verbose_name_plural = "About Page Configuration"

    def __str__(self):
        return "About Page Configuration"

    def save(self, *args, **kwargs):
        # Ensure only one instance of AboutPageConfig can exist
        if self.__class__.objects.count() > 0 and self.pk != self.__class__.objects.get().pk:
            raise Exception("There can be only one AboutPageConfig instance.")
        super().save(*args, **kwargs)