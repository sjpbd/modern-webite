"""
Views for St. Joseph Province API
"""

from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Count, Q
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from django.core.cache import cache

from .models import (
    TeamMember, Brother, Obituary, Ministry, News,
    Resource, ContactMessage, FAQ, Quote, HeroSlide,
    SiteSetting, HistoryEvent, SiteConfiguration, MinistryCategory,
    HolyPerson, AboutPageConfig
)
from .serializers import (
    TeamMemberSerializer, BrotherSerializer, ObituarySerializer,
    MinistrySerializer, NewsSerializer, NewsListSerializer,
    ResourceSerializer, ContactMessageSerializer, FAQSerializer,
    QuoteSerializer, HeroSlideSerializer, SiteSettingSerializer,
    HistoryEventSerializer, SiteConfigurationSerializer,
    HolyPersonSerializer, AboutPageConfigSerializer
)


class HolyPersonViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HolyPerson.objects.filter(is_active=True)
    serializer_class = HolyPersonSerializer
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'biography', 'short_description']

    @action(detail=False, methods=['get'])
    def by_title(self, request):
        """Get holy persons grouped by title (status)"""
        result = {}
        for code, label in HolyPerson.STATUS_CHOICES:
            persons = HolyPerson.objects.filter(title=code, is_active=True).order_by('order', 'name')
            if persons.exists():
                result[code] = {
                    'label': label,
                    'items': HolyPersonSerializer(persons, many=True).data
                }
        return Response(result)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class TeamMemberViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TeamMember.objects.filter(is_active=True)
    serializer_class = TeamMemberSerializer


class BrotherViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Brother.objects.filter(is_active=True)
    serializer_class = BrotherSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'current_ministry', 'location']

    @action(detail=False, methods=['get'])
    def by_letter(self, request):
        """Get brothers grouped by first letter"""
        brothers = Brother.objects.filter(is_active=True).order_by('order', 'name')
        letters = {}
        for brother in brothers:
            letter = brother.first_letter
            if letter not in letters:
                letters[letter] = []
            letters[letter].append(BrotherSerializer(brother).data)
        return Response(letters)

    @action(detail=False, methods=['get'])
    def letters(self, request):
        """Get list of available first letters"""
        letters = Brother.objects.filter(is_active=True).values_list('name', flat=True)
        unique_letters = sorted(set([name[0].upper() for name in letters if name]))
        return Response(unique_letters)


class ObituaryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Obituary.objects.all()
    serializer_class = ObituarySerializer
    pagination_class = StandardResultsSetPagination


class MinistryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Ministry.objects.filter(is_active=True).select_related('category')
    serializer_class = MinistrySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description', 'location']
    lookup_field = 'slug'
    
    def get_queryset(self):
        # Use select_related to reduce database queries
        queryset = Ministry.objects.filter(is_active=True).select_related('category')
        category = self.request.query_params.get('category', None)
        district = self.request.query_params.get('district', None)
        if category:
            queryset = queryset.filter(category=category)
        if district:
            queryset = queryset.filter(district=district)
        return queryset

    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Get ministries grouped by category"""
        categories = MinistryCategory.objects.filter(is_active=True).order_by('order').prefetch_related('ministry_set')
        result = {}
        for category in categories:
            ministries = category.ministry_set.filter(is_active=True)
            if ministries.exists():
                result[category.name] = MinistrySerializer(ministries, many=True).data
        return Response(result)

    @action(detail=False, methods=['get'])
    def categories(self, request):
        """Get list of ministry categories"""
        categories = MinistryCategory.objects.filter(is_active=True).order_by('order')
        return Response([{'key': c.id, 'label': c.name} for c in categories])


class NewsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = News.objects.filter(is_published=True)
    serializer_class = NewsSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'excerpt', 'content']
    lookup_field = 'slug'

    def get_serializer_class(self):
        if self.action == 'list':
            return NewsListSerializer
        return NewsSerializer

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured news"""
        news = News.objects.filter(is_published=True, is_featured=True).order_by('-published_date')[:5]
        serializer = NewsListSerializer(news, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def latest(self, request):
        """Get latest news"""
        count = int(request.query_params.get('count', 6))
        news = News.objects.filter(is_published=True).order_by('-published_date')[:count]
        serializer = NewsListSerializer(news, many=True)
        return Response(serializer.data)


class ResourceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Resource.objects.filter(is_published=True)
    serializer_class = ResourceSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'description']
    
    def get_queryset(self):
        queryset = Resource.objects.filter(is_published=True)
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category=category)
        return queryset

    @action(detail=True, methods=['post'])
    def download(self, request, pk=None):
        """Increment download count"""
        resource = self.get_object()
        resource.download_count += 1
        resource.save()
        return Response({'download_count': resource.download_count})

    @action(detail=False, methods=['get'])
    def categories(self, request):
        """Get list of resource categories"""
        return Response([{'key': k, 'label': v} for k, v in Resource.CATEGORY_CHOICES])


class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    http_method_names = ['post']  # Only allow POST

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Send email notification
        try:
            send_mail(
                subject=f"Contact Form: {serializer.validated_data['subject']}",
                message=f"From: {serializer.validated_data['name']} <{serializer.validated_data['email']}>\n\n"
                        f"Phone: {serializer.validated_data.get('phone', 'N/A')}\n\n"
                        f"Message:\n{serializer.validated_data['message']}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.ADMIN_EMAIL],
                fail_silently=True,
            )
        except Exception:
            pass  # Don't fail if email fails
        
        headers = self.get_success_headers(serializer.data)
        return Response(
            {'message': 'Thank you for your message. We will get back to you soon.'},
            status=status.HTTP_201_CREATED,
            headers=headers
        )


class FAQViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FAQ.objects.filter(is_active=True)
    serializer_class = FAQSerializer


class QuoteViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Quote.objects.filter(is_active=True)
    serializer_class = QuoteSerializer


class HeroSlideViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HeroSlide.objects.filter(is_active=True)
    serializer_class = HeroSlideSerializer


class SiteSettingViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SiteSetting.objects.all()
    serializer_class = SiteSettingSerializer
    lookup_field = 'key'


class SiteConfigurationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SiteConfiguration.objects.all()
    serializer_class = SiteConfigurationSerializer

    def list(self, request, *args, **kwargs):
        # We only want to return the first (and supposedly only) record
        config = SiteConfiguration.objects.first()
        if config:
            serializer = self.get_serializer(config)
            return Response(serializer.data)
        return Response({})


class HistoryEventViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HistoryEvent.objects.filter(is_active=True)
    serializer_class = HistoryEventSerializer


@api_view(['GET'])
def dashboard_stats(request):
    """Get dashboard statistics"""
    stats = {
        'brothers_count': Brother.objects.filter(is_active=True).count(),
        'ministries_count': Ministry.objects.filter(is_active=True).count(),
        'schools_count': Ministry.objects.filter(category__slug='education', is_active=True).count(),
        'years_of_service': 25,  # Since 1998
    }
    return Response(stats)



@api_view(['GET'])
@cache_page(60 * 60)  # Cache for 1 hour
def site_info(request):
    """Get general site information"""
    config = SiteConfiguration.objects.first()
    if config:
        serializer = SiteConfigurationSerializer(config, context={'request': request})
        return Response(serializer.data)
        
    # Fallback if no configuration exists
    info = {
        'site_name': 'St. Joseph Province, Bangladesh',
        'site_tagline': 'A community of faith, service, and education',
        'address': '97 Asad Avenue, Mohammadpur, Dhaka-1207, Bangladesh',
        'phone': '+880-2-XXXX-XXXX',
        'email': 'info@stjosephprovince.org',
        'facebook_url': 'https://facebook.com/stjosephprovince',
        'youtube_url': 'https://youtube.com/stjosephprovince',
    }
    return Response(info)


@api_view(['GET'])
def about_page_config(request):
    """Get About Us page configuration"""
    config = AboutPageConfig.objects.first()
    if config:
        serializer = AboutPageConfigSerializer(config, context={'request': request})
        return Response(serializer.data)
    
    # Fallback default values
    return Response({
        'mission_title': 'Our Mission',
        'mission_text': 'To be a community of faith, service, and education...',
        'vision_title': 'Our Vision',
        'vision_text': 'To be a beacon of hope and transformation...',
        'values_title': 'Our Values',
        'values_text': 'Faith, Excellence, Service, Community, and Justice...',
        'image1_url': None,
        'image2_url': None
    })
