<template>
  <footer class="below-fold-section relative pt-20 bg-navy text-white overflow-hidden">
    <!-- Background Pattern & Gradient -->
    <div class="absolute inset-0 pointer-events-none">
      <div class="absolute inset-0 bg-gradient-to-b from-navy via-navy to-royal-blue/20"></div>
      <div class="absolute top-0 left-0 w-full h-full opacity-5" 
           style="background-image: radial-gradient(circle at 2px 2px, rgba(212, 175, 55, 0.5) 1px, transparent 0); background-size: 32px 32px;">
      </div>
      <!-- Glow Effects -->
      <div class="absolute top-0 right-0 w-[500px] h-[500px] rounded-full -translate-y-1/2 translate-x-1/2" style="background: radial-gradient(circle, rgba(212,175,55,0.14) 0%, transparent 70%);"></div>
      <div class="absolute bottom-0 left-0 w-[400px] h-[400px] rounded-full translate-y-1/3 -translate-x-1/3" style="background: radial-gradient(circle, rgba(30,58,138,0.28) 0%, transparent 70%);"></div>
    </div>

    <div class="container-custom relative z-10">
      <!-- Newsletter / CTA Section -->
      <div class="bg-gradient-to-r from-royal-blue to-navy border border-white/10 rounded-2xl p-8 md:p-12 mb-16 relative overflow-hidden shadow-2xl">
        <div class="absolute top-0 right-0 w-64 h-64 rounded-full -translate-y-1/2 translate-x-1/2 pointer-events-none" style="background: radial-gradient(circle, rgba(212,175,55,0.16) 0%, transparent 70%);"></div>
        
        <div class="grid lg:grid-cols-2 gap-8 items-center relative z-10">
          <div>
            <h3 class="font-display font-bold text-2xl md:text-3xl text-white mb-2">
              Stay Connected with Us
            </h3>
            <p class="text-white/70 text-lg">
              Receive updates on our mission, ministries, and events directly to your inbox.
            </p>
          </div>
          <div class="relative">
            <form @submit.prevent="subscribeNewsletter" class="flex flex-col sm:flex-row gap-3">
              <input 
                v-model="email"
                type="email" 
                placeholder="Enter your email address" 
                class="flex-1 px-5 py-4 rounded-xl bg-white/5 border border-white/10 text-white placeholder-white/40 focus:outline-none focus:border-gold/50 focus:bg-white/10 transition-all"
                required
              />
              <button 
                type="submit" 
                class="px-8 py-4 bg-gradient-to-r from-gold to-gold-dark text-white font-bold rounded-xl shadow-lg shadow-gold/20 hover:shadow-gold/40 hover:-translate-y-0.5 transition-all duration-300 whitespace-nowrap"
              >
                Subscribe Now
              </button>
            </form>
            <p v-if="subscribeStatus" class="absolute -bottom-8 left-0 text-sm" :class="subscribeStatus.type === 'success' ? 'text-green-400' : 'text-red-400'">
              {{ subscribeStatus.message }}
            </p>
          </div>
        </div>
      </div>

      <!-- Main Footer Grid -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-12 lg:gap-8 mb-16">
        
        <!-- Brand Column (4 cols) -->
        <div class="lg:col-span-4">
          <div class="flex items-center gap-4 mb-6">
            <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-gold/20 to-gold/5 border border-gold/20 flex items-center justify-center p-3">
               <img 
                v-if="siteInfo?.logo" 
                :src="siteInfo.logo" 
                :alt="siteInfo.site_name"
                class="w-full h-full object-contain"
              />
              <span v-else class="font-display font-bold text-2xl text-gold">SJ</span>
            </div>
            <div>
              <h2 class="font-display font-bold text-xl text-white leading-tight">
                {{ siteInfo?.site_name || 'St. Joseph Province' }}
              </h2>
              <p class="text-gold text-sm tracking-wide uppercase mt-1">
                {{ siteInfo?.site_tagline || 'Congregation of Holy Cross' }}
              </p>
            </div>
          </div>
          
          <p class="text-white/60 leading-relaxed mb-8 pr-6">
            {{ siteInfo?.footer_text || 'A community of faith, service, and education following the vision of Blessed Basil Moreau since 1853. We are dedicated to educating hearts and minds and serving the poor.' }}
          </p>

          <!-- Social Links -->
          <div class="flex gap-3">
            <a v-for="social in socialLinks" :key="social.name" :href="social.url" target="_blank" 
               class="w-10 h-10 rounded-lg bg-white/5 border border-white/10 flex items-center justify-center text-white/70 hover:bg-gold hover:text-white hover:border-gold transition-all duration-300 group">
              <component :is="social.icon" class="w-5 h-5 transition-transform group-hover:scale-110" />
            </a>
          </div>
        </div>

        <!-- Quick Links (2 cols) -->
        <div class="lg:col-span-2">
          <h4 class="font-display font-bold text-lg text-white mb-6 flex items-center gap-2">
            Quick Links
            <span class="w-8 h-0.5 bg-gold rounded-full"></span>
          </h4>
          <ul class="space-y-3">
            <li v-for="link in quickLinks" :key="link.path">
              <RouterLink :to="link.path" class="text-white/60 hover:text-gold hover:pl-2 transition-all duration-300 flex items-center gap-2">
                <span class="w-1 h-1 bg-gold rounded-full opacity-0 hover:opacity-100 transition-opacity"></span>
                {{ link.name }}
              </RouterLink>
            </li>
          </ul>
        </div>

        <!-- Ministries (3 cols) -->
        <div class="lg:col-span-3">
          <h4 class="font-display font-bold text-lg text-white mb-6 flex items-center gap-2">
            Our Ministries
            <span class="w-8 h-0.5 bg-gold rounded-full"></span>
          </h4>
          <ul class="space-y-3">
            <li v-for="ministry in ministries" :key="ministry" class="flex items-start gap-3 text-white/60">
               <svg class="w-5 h-5 text-gold/50 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
               <span>{{ ministry }}</span>
            </li>
          </ul>
        </div>

        <!-- Contact (3 cols) -->
        <div class="lg:col-span-3">
          <h4 class="font-display font-bold text-lg text-white mb-6 flex items-center gap-2">
            Contact Us
            <span class="w-8 h-0.5 bg-gold rounded-full"></span>
          </h4>
          <ul class="space-y-4">
            <li class="flex items-start gap-4 group">
              <div class="w-10 h-10 rounded-lg bg-white/5 flex items-center justify-center flex-shrink-0 group-hover:bg-gold/20 transition-colors">
                <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
              </div>
              <span class="text-white/60 text-sm leading-relaxed whitespace-pre-line">{{ siteInfo?.address }}</span>
            </li>
            <li class="flex items-center gap-4 group">
              <div class="w-10 h-10 rounded-lg bg-white/5 flex items-center justify-center flex-shrink-0 group-hover:bg-gold/20 transition-colors">
                <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"></path></svg>
              </div>
              <a :href="'tel:' + (siteInfo?.phone || '')" class="text-white/60 hover:text-white transition-colors">{{ siteInfo?.phone }}</a>
            </li>
            <li class="flex items-center gap-4 group">
              <div class="w-10 h-10 rounded-lg bg-white/5 flex items-center justify-center flex-shrink-0 group-hover:bg-gold/20 transition-colors">
                <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>
              </div>
              <a :href="'mailto:' + (siteInfo?.email || '')" class="text-white/60 hover:text-white transition-colors">{{ siteInfo?.email }}</a>
            </li>
          </ul>
        </div>
      </div>

      <!-- Bottom Bar -->
      <div class="pt-8 border-t border-white/10 flex flex-col md:flex-row justify-between items-center gap-4 pb-12">
        <p class="text-white/40 text-sm">
          &copy; {{ currentYear }} <span class="text-white/60">{{ siteInfo?.site_name || 'St. Joseph Province' }}</span>. All rights reserved.
        </p>
        <div class="flex gap-6 text-sm text-white/40">
           <RouterLink to="/privacy-policy" class="hover:text-gold transition-colors">Privacy Policy</RouterLink>
           <RouterLink to="/terms-of-service" class="hover:text-gold transition-colors">Terms of Service</RouterLink>
        </div>
      </div>
    </div>
  </footer>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import type { SiteInfo } from '@/types'

// Icons components (using simple SVGs instead of component imports for simplicity if not set up)
// In a real app we might import from @heroicons/vue

const { getSiteInfo } = useApi()
const siteInfo = ref<SiteInfo | null>(null)
const currentYear = computed(() => new Date().getFullYear())

const email = ref('')
const subscribeStatus = ref<{type: 'success' | 'error', message: string} | null>(null)

const subscribeNewsletter = () => {
  // Simulate API call
  subscribeStatus.value = { type: 'success', message: 'Thank you for subscribing!' }
  email.value = ''
  setTimeout(() => subscribeStatus.value = null, 3000)
}

const quickLinks = [
  { name: 'About Us', path: '/about' },
  { name: 'Our History', path: '/about' },
  { name: 'Leadership', path: '/about' },
  { name: 'News & Events', path: '/news' },
  { name: 'Obituaries', path: '/obituaries' },
  { name: 'Contact', path: '/contact' },
]

const ministries = [
  'Education & Formation',
  'Pastoral Ministry',
  'Justice & Peace',
  'Health Care Mission',
  'Social Development'
]

const socialLinks = computed(() => [
  { 
    name: 'Facebook', 
    url: siteInfo.value?.facebook_url || '#', 
    icon: { render: () => h('svg', { fill: 'currentColor', viewBox: '0 0 24 24' }, [h('path', { d: 'M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z' })]) }
  },
  { 
    name: 'YouTube', 
    url: siteInfo.value?.youtube_url || '#', 
    icon: { render: () => h('svg', { fill: 'currentColor', viewBox: '0 0 24 24' }, [h('path', { d: 'M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z' })]) }
  }
])

// Helper for dynamic icon rendering without external lib
import { h } from 'vue'

onMounted(async () => {
  siteInfo.value = await getSiteInfo()
})
</script>
