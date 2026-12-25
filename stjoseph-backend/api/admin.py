from django.contrib import admin
from django.urls import path
from django.shortcuts import redirect, render
from django.utils.html import format_html
from .models import (
    TeamMember, Brother, Obituary, Ministry, News, NewsImage,
    Resource, ContactMessage, FAQ, Quote, HeroSlide,
    SiteSetting, HistoryEvent, SiteConfiguration, AboutPageConfig,
    AboutGalleryImage, MinistryCategory, HolyPerson
)

# Register your models here.

@admin.register(HolyPerson)
class HolyPersonAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'order', 'is_active')
    list_filter = ('title', 'is_active', 'canonization_date')
    search_fields = ('name', 'biography')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'order', 'is_active', 'image_preview')
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'role', 'custom_role')
    list_filter = ('role', 'is_active')

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 50px; border-radius: 4px;" />', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image'

@admin.register(Brother)
class BrotherAdmin(admin.ModelAdmin):
    list_display = ('name', 'current_ministry', 'location', 'order', 'is_active', 'image_preview')
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'current_ministry', 'location')
    list_filter = ('is_active',)
    change_list_template = "admin/api/brother/change_list.html"

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 50px; border-radius: 4px;" />', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('bulk-upload/', self.admin_site.admin_view(self.bulk_upload_view), name='brother-bulk-upload'),
        ]
        return custom_urls + urls

    def bulk_upload_view(self, request):
        if request.method == "POST":
            excel_file = request.FILES.get("excel_file")
            if excel_file:
                try:
                    import openpyxl
                    wb = openpyxl.load_workbook(excel_file)
                    ws = wb.active
                    
                    # Assuming first row is header
                    for row in ws.iter_rows(min_row=2, values_only=True):
                        # Expected columns: Name, Date of Birth, Date of Profession, Ministry, Location, Bio
                        # Adjust indices as needed, assuming simple structure for now
                        if row[0]:  # Name is required
                            Brother.objects.get_or_create(
                                name=row[0],
                                defaults={
                                    'date_of_birth': row[1] if len(row) > 1 else None,
                                    'date_of_profession': row[2] if len(row) > 2 else None,
                                    'current_ministry': row[3] if len(row) > 3 else '',
                                    'location': row[4] if len(row) > 4 else '',
                                    'bio': row[5] if len(row) > 5 else '',
                                    'is_active': True
                                }
                            )
                    self.message_user(request, "Bulk upload completed successfully.")
                    return redirect("admin:api_brother_changelist")
                except Exception as e:
                    self.message_user(request, f"Error processing file: {str(e)}", level="error")
            else:
                self.message_user(request, "Please upload a file.", level="error")

        context = dict(
            self.admin_site.each_context(request),
            title="Bulk Upload Brothers"
        )
        return render(request, "admin/api/brother/bulk_upload.html", context)


@admin.register(Obituary)
class ObituaryAdmin(admin.ModelAdmin):
    list_display = ('name', 'date_of_death', 'years_of_service', 'order', 'image_preview')
    list_editable = ('order',)
    search_fields = ('name',)
    list_filter = ('date_of_death',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 50px; border-radius: 4px;" />', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image'

@admin.register(MinistryCategory)
class MinistryCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('name',)

@admin.register(Ministry)
class MinistryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'location', 'district', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'location', 'district', 'contact_person')
    list_filter = ('category', 'is_active', 'district')
    prepopulated_fields = {'slug': ('name',)}

class NewsImageInline(admin.TabularInline):
    model = NewsImage
    extra = 3
    fields = ('image', 'image_preview', 'caption', 'order')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 48px; border-radius: 4px;" />', obj.image.url)
        return "—"
    image_preview.short_description = 'Preview'


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_date', 'is_published', 'is_featured', 'author')
    list_editable = ('is_published', 'is_featured')
    search_fields = ('title', 'content', 'author')
    list_filter = ('is_published', 'is_featured', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [NewsImageInline]

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'file_size', 'download_count', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('title', 'description')
    list_filter = ('category', 'is_published')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_editable = ('is_read',)
    search_fields = ('name', 'email', 'subject', 'message')
    list_filter = ('is_read', 'created_at')
    readonly_fields = ('created_at',)

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('question', 'answer')
    list_filter = ('is_active',)

@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('author', 'text_preview', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('author', 'text')

    def text_preview(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    text_preview.short_description = 'Quote'

@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'media_type', 'order', 'is_active', 'media_preview')
    list_filter = ('media_type', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('title', 'subtitle')
    fieldsets = (
        ('Slide Content', {
            'fields': ('title', 'subtitle')
        }),
        ('Media Source', {
            'fields': ('media_type', 'image', 'video', 'youtube_url'),
            'description': 'Choose Media Type and provide the corresponding Image, Video file (MP4/WebM), or YouTube link.'
        }),
        ('Display & Ordering', {
            'fields': ('order', 'is_active', 'button_text', 'button_link'),
            'classes': ('collapse',)
        }),
    )

    def media_preview(self, obj):
        if obj.media_type == 'video' and obj.video:
            return format_html('<span style="color:#1e3a8a;font-weight:600;">🎬 Video</span>')
        if obj.media_type == 'youtube' and obj.youtube_url:
            return format_html('<span style="color:#b91c1c;font-weight:600;">▶ YouTube</span>')
        if obj.image:
            return format_html('<img src="{}" style="max-height: 50px; border-radius: 4px;" />', obj.image.url)
        return "No Media"
    media_preview.short_description = 'Preview'

@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'email', 'phone', 'provincial_name')
    readonly_fields = ['provincial_image_preview']
    
    fieldsets = (
        ('Site Information', {
            'fields': ('site_name', 'site_tagline', 'logo', 'favicon')
        }),
        ('Contact Information', {
            'fields': ('address', 'phone', 'email')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'youtube_url')
        }),
        ('Provincial Message', {
            'fields': ('provincial_name', 'provincial_image', 'provincial_image_preview', 'provincial_message'),
            'description': 'Configure the Provincial Superior\'s message and photo'
        }),
        ('Footer', {
            'fields': ('footer_text',),
            'classes': ('collapse',)
        }),
    )
    
    def provincial_image_preview(self, obj):
        if obj.provincial_image:
            return format_html('<img src="{}" style="max-height: 200px; border-radius: 8px;" />', obj.provincial_image.url)
        return "No Image"
    provincial_image_preview.short_description = 'Provincial Image Preview'
    
    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'description')
    search_fields = ('key', 'value', 'description')

@admin.register(HistoryEvent)
class HistoryEventAdmin(admin.ModelAdmin):
    list_display = ('year', 'title', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('title', 'description')
    list_filter = ('is_active',)

class AboutGalleryImageInline(admin.TabularInline):
    model = AboutGalleryImage
    extra = 3
    fields = ('image', 'image_preview', 'caption', 'order', 'is_active')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 48px; border-radius: 4px;" />', obj.image.url)
        return "—"
    image_preview.short_description = 'Preview'


@admin.register(AboutPageConfig)
class AboutPageConfigAdmin(admin.ModelAdmin):
    list_display = ['mission_title', 'vision_title', 'values_title', 'image1_preview', 'image2_preview']
    readonly_fields = ['image1_preview', 'image2_preview']
    inlines = [AboutGalleryImageInline]

    fieldsets = (
        ('Mission', {
            'fields': ('mission_title', 'mission_text',)
        }),
        ('Vision', {
            'fields': ('vision_title', 'vision_text',)
        }),
        ('Values', {
            'fields': ('values_title', 'values_text',)
        }),
        ('Images', {
            'fields': ('image1', 'image1_preview', 'image2', 'image2_preview',)
        }),
    )

    def image1_preview(self, obj):
        if obj.image1:
            return format_html('<img src="{}" style="max-height: 100px; border-radius: 4px;" />', obj.image1.url)
        return "No Image"
    image1_preview.short_description = 'Image 1 Preview'

    def image2_preview(self, obj):
        if obj.image2:
            return format_html('<img src="{}" style="max-height: 100px; border-radius: 4px;" />', obj.image2.url)
        return "No Image"
    image2_preview.short_description = 'Image 2 Preview'

    def has_add_permission(self, request):
        # Only allow one instance
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)