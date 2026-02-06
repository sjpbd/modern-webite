<template>
  <nav
    :class="[
      'fixed top-0 left-0 right-0 z-50 transition-all duration-500',
      isScrolled || !isHomePage ? 'bg-white/95 backdrop-blur-md shadow-royal py-2' : 'bg-transparent py-4'
    ]"
  >
    <div class="container-custom">
      <div class="flex items-center justify-between">
        <!-- Logo -->
        <RouterLink to="/" class="flex items-center gap-3 group">
          <template v-if="siteInfo?.logo">
            <img 
              :src="siteInfo.logo" 
              :alt="siteInfo.site_name"
              class="w-12 h-12 object-contain transition-all duration-300 group-hover:scale-110"
            />
          </template>
          <div 
            v-else
            :class="[
              'w-12 h-12 rounded-full flex items-center justify-center text-white font-display font-bold text-xl transition-all duration-300 group-hover:scale-110',
              isScrolled ? 'bg-gradient-to-br from-royal-blue to-royal-blue-dark' : 'bg-gradient-to-br from-gold to-gold-dark'
            ]"
          >
            SJ
          </div>
          <div class="hidden sm:block">
            <h1 
              :class="[
                'font-display font-bold text-lg leading-tight transition-colors',
                isScrolled || !isHomePage ? 'text-navy' : 'text-white'
              ]"
            >
              {{ siteInfo?.site_name || 'St. Joseph Province' }}
            </h1>
            <p 
              :class="[
                'text-xs transition-colors',
                isScrolled || !isHomePage ? 'text-body/70' : 'text-white/80'
              ]"
            >
              {{ siteInfo?.site_tagline || 'Bangladesh' }}
            </p>
          </div>
        </RouterLink>

        <!-- Desktop Navigation -->
        <div class="hidden lg:flex items-center gap-1">
          <div
            v-for="item in navItems"
            :key="item.path"
            class="relative group"
          >
            <!-- Standard Link -->
            <RouterLink
              v-if="!item.children"
              :to="item.path"
              :class="[
                'px-4 py-2 text-sm font-medium transition-all duration-300 rounded-lg relative block',
                isScrolled || !isHomePage
                  ? 'text-navy hover:text-royal-blue hover:bg-royal-blue/5' 
                  : 'text-white/90 hover:text-white hover:bg-white/10'
              ]"
              :active-class="isScrolled || !isHomePage ? 'text-gold bg-gold/10' : 'text-gold bg-white/20'"
            >
              {{ item.name }}
            </RouterLink>

            <!-- Dropdown Trigger -->
            <button
              v-else
              :class="[
                'px-4 py-2 text-sm font-medium transition-all duration-300 rounded-lg relative flex items-center gap-1',
                isScrolled || !isHomePage
                  ? 'text-navy hover:text-royal-blue hover:bg-royal-blue/5' 
                  : 'text-white/90 hover:text-white hover:bg-white/10'
              ]"
            >
              {{ item.name }}
              <svg class="w-4 h-4 transition-transform duration-300 group-hover:rotate-180" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
              </svg>
            </button>

            <!-- Dropdown Menu -->
            <div
              v-if="item.children"
              class="absolute top-full left-0 w-56 pt-2 opacity-0 translate-y-2 pointer-events-none group-hover:opacity-100 group-hover:translate-y-0 group-hover:pointer-events-auto transition-all duration-300 ease-out z-50"
            >
              <div class="bg-white rounded-xl shadow-royal border border-gold/10 overflow-hidden py-2">
                <RouterLink
                  v-for="child in item.children"
                  :key="child.path"
                  :to="child.path"
                  class="block px-4 py-2.5 text-sm text-navy hover:bg-gold/10 hover:text-gold transition-colors"
                  active-class="bg-gold/5 text-gold font-medium"
                >
                  {{ child.name }}
                </RouterLink>
              </div>
            </div>
          </div>
        </div>

        <!-- CTA Button -->
        <div class="hidden lg:block">
          <RouterLink
            to="/contact"
            :class="[
              'inline-flex items-center justify-center px-6 py-2.5 rounded-lg font-medium transition-all duration-300 hover:-translate-y-0.5',
              isScrolled || !isHomePage
                ? 'bg-gradient-to-r from-gold to-gold-dark text-white shadow-gold hover:shadow-gold-lg' 
                : 'bg-white text-royal-blue hover:bg-gold hover:text-white'
            ]"
          >
            Contact Us
          </RouterLink>
        </div>

        <!-- Mobile Menu Button -->
        <button
          @click="isMenuOpen = !isMenuOpen"
                      :class="[
                      'lg:hidden p-2 rounded-lg transition-colors',
                      isScrolled || !isHomePage
                        ? 'text-navy hover:bg-royal-blue/10' 
                        : 'text-white hover:bg-white/10'
                    ]"        >
          <svg v-if="!isMenuOpen" class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
          </svg>
          <svg v-else class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>

      <!-- Mobile Menu -->
      <Transition
        enter-active-class="transition-all duration-300 ease-out"
        enter-from-class="opacity-0 -translate-y-4"
        enter-to-class="opacity-100 translate-y-0"
        leave-active-class="transition-all duration-200 ease-in"
        leave-from-class="opacity-100 translate-y-0"
        leave-to-class="opacity-0 -translate-y-4"
      >
        <div
          v-if="isMenuOpen"
          class="lg:hidden absolute top-full left-0 right-0 bg-white shadow-royal border-t border-gold/20 py-4"
        >
          <div class="container-custom flex flex-col gap-1">
            <template v-for="item in navItems" :key="item.path">
              <!-- Standard Link -->
              <RouterLink
                v-if="!item.children"
                :to="item.path"
                @click="isMenuOpen = false"
                class="px-4 py-3 rounded-lg text-navy hover:bg-gold/10 hover:text-gold transition-colors"
                active-class="bg-gold/10 text-gold font-medium"
              >
                {{ item.name }}
              </RouterLink>

              <!-- Dropdown Group -->
              <div v-else class="flex flex-col">
                <div class="px-4 py-3 font-medium text-navy/60 uppercase text-xs tracking-wider mt-2 mb-1">
                  {{ item.name }}
                </div>
                <RouterLink
                  v-for="child in item.children"
                  :key="child.path"
                  :to="child.path"
                  @click="isMenuOpen = false"
                  class="px-4 py-3 rounded-lg text-navy pl-8 hover:bg-gold/10 hover:text-gold transition-colors"
                  active-class="bg-gold/10 text-gold font-medium"
                >
                  {{ child.name }}
                </RouterLink>
              </div>
            </template>
            <RouterLink
              to="/contact"
              @click="isMenuOpen = false"
              class="mt-2 px-4 py-3 rounded-lg bg-gradient-to-r from-gold to-gold-dark text-white text-center font-medium"
            >
              Contact Us
            </RouterLink>
          </div>
        </div>
      </Transition>
    </div>
  </nav>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'

import { useApi } from '@/composables/useApi'
import type { SiteInfo } from '@/types'


const { getSiteInfo } = useApi()
const route = useRoute()
const isScrolled = ref(false)
const isMenuOpen = ref(false)
const siteInfo = ref<SiteInfo | null>(null)

const isHomePage = computed(() => route.path === '/')

const navItems = [
  { name: 'Home', path: '/' },
  { 
    name: 'About Us', 
    path: '/about', 
    children: [
      { name: 'About the Province', path: '/about' },
      { name: 'Message from Provincial', path: '/about/provincial-message' }
    ]
  },
  { name: 'Holy Men & Women', path: '/holy-ones' },
  { name: 'Ministries', path: '/ministries' },
  { name: 'Members', path: '/members' },
  { name: 'Obituaries', path: '/obituaries' },
  { name: 'Resources', path: '/resources' },
]

const handleScroll = () => {
  isScrolled.value = window.scrollY > 50
}

const fetchSiteInfo = async () => {
  siteInfo.value = await getSiteInfo()
}

onMounted(() => {
  window.addEventListener('scroll', handleScroll)
  handleScroll()
  fetchSiteInfo()
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>
