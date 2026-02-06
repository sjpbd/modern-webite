from rest_framework import serializers
from .models import (
    TeamMember, Brother, Obituary, Ministry, News,
    Resource, ContactMessage, FAQ, Quote, HeroSlide,
    SiteSetting, HistoryEvent, SiteConfiguration, AboutPageConfig,
    MinistryCategory, HolyPerson
)

class HolyPersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = HolyPerson
        fields = '__all__'

class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = '__all__'

class BrotherSerializer(serializers.ModelSerializer):
    first_letter = serializers.ReadOnlyField()

    class Meta:
        model = Brother
        fields = '__all__'

class ObituarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Obituary
        fields = '__all__'

class MinistryCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MinistryCategory
        fields = '__all__'

class MinistrySerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Ministry
        fields = '__all__'

class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = '__all__'

class NewsListSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        exclude = ['content']

class ResourceSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Resource
        fields = '__all__'

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'

class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = '__all__'

class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = '__all__'

class HeroSlideSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSlide
        fields = '__all__'

class SiteSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSetting
        fields = '__all__'

class HistoryEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistoryEvent
        fields = '__all__'

class SiteConfigurationSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()
    favicon_url = serializers.SerializerMethodField()
    provincial_image_url = serializers.SerializerMethodField()

    class Meta:
        model = SiteConfiguration
        fields = '__all__'

    def get_logo_url(self, obj):
        request = self.context.get('request')
        if obj.logo and request:
            return request.build_absolute_uri(obj.logo.url)
        return None

    def get_favicon_url(self, obj):
        request = self.context.get('request')
        if obj.favicon and request:
            return request.build_absolute_uri(obj.favicon.url)
        return None

    def get_provincial_image_url(self, obj):
        request = self.context.get('request')
        if obj.provincial_image and request:
            return request.build_absolute_uri(obj.provincial_image.url)
        return None

class AboutPageConfigSerializer(serializers.ModelSerializer):
    image1_url = serializers.SerializerMethodField()
    image2_url = serializers.SerializerMethodField()

    class Meta:
        model = AboutPageConfig
        fields = '__all__'

    def get_image1_url(self, obj):
        request = self.context.get('request')
        if obj.image1 and request:
            return request.build_absolute_uri(obj.image1.url)
        return None

    def get_image2_url(self, obj):
        request = self.context.get('request')
        if obj.image2 and request:
            return request.build_absolute_uri(obj.image2.url)
        return None