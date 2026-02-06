<template>
  <div>
    <!-- Hero Section -->
    <HeroSection />
    
    <!-- About Section -->
    <AboutSection />

    <!-- Ministries Section -->
    <MinistriesSection />
    
    <!-- Stats Section -->
    <StatsSection />
    
    <!-- News Section -->
    <NewsSection />
    
    <!-- Quotes Section -->
    <QuotesSection />
    
    <!-- FAQ Section -->
    <FAQSection />
    
    <!-- CTA Section -->
    <CTASection />
  </div>
</template>

<script setup lang="ts">
import HeroSection from '@/components/home/HeroSection.vue'
import AboutSection from '@/components/home/AboutSection.vue'
import MinistriesSection from '@/components/home/MinistriesSection.vue'
import StatsSection from '@/components/home/StatsSection.vue'
import NewsSection from '@/components/home/NewsSection.vue'
import QuotesSection from '@/components/home/QuotesSection.vue'
import FAQSection from '@/components/home/FAQSection.vue'
import CTASection from '@/components/home/CTASection.vue'
import { useSEO, useOrganizationSchema } from '@/composables/useSEO'

// SEO Configuration for Homepage
useSEO({
  title: 'St. Joseph Province, Bangladesh',
  description: 'St. Joseph Province of the Congregation of Holy Cross in Bangladesh. Serving through education, rehabilitation, and formation since 1853. 130+ Brothers, 22 Schools & Colleges, dedicated to faith and service.',
  url: 'https://stjosephprovince.org',
  type: 'website'
})

// Add Organization Structured Data
useOrganizationSchema()
</script>
