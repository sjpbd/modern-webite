"""
URL configuration for St. Joseph Province API
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'team', views.TeamMemberViewSet)
router.register(r'brothers', views.BrotherViewSet)
router.register(r'obituaries', views.ObituaryViewSet)
router.register(r'ministries', views.MinistryViewSet)
router.register(r'news', views.NewsViewSet)
router.register(r'resources', views.ResourceViewSet)
router.register(r'contact', views.ContactMessageViewSet)
router.register(r'faqs', views.FAQViewSet)
router.register(r'quotes', views.QuoteViewSet)
router.register(r'hero-slides', views.HeroSlideViewSet)
router.register(r'settings', views.SiteSettingViewSet)
router.register(r'history', views.HistoryEventViewSet)
router.register(r'holy-persons', views.HolyPersonViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('stats/', views.dashboard_stats, name='dashboard-stats'),
    path('site-info/', views.site_info, name='site-info'),
    path('about-page-config/', views.about_page_config, name='about-page-config'),
]
