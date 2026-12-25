<template>
  <nav
    :class="[
      'fixed top-0 left-0 right-0 z-50 transition-[background-color,padding,box-shadow] duration-300',
      isScrolled || !isHomePage ? 'glass-nav py-2' : 'bg-transparent py-4'
    ]"
  >
    <div class="container-custom">
      <div class="flex items-center justify-between gap-3 xl:gap-6">
        <!-- Logo -->
        <RouterLink to="/" class="flex items-center gap-2.5 xl:gap-3 group shrink-0">
          <template v-if="siteInfo?.logo">
            <img 
              :src="siteInfo.logo" 
              :alt="siteInfo.site_name"
              class="w-10 h-10 xl:w-12 xl:h-12 object-contain shrink-0 transition-transform duration-300 group-hover:scale-110"
            />
          </template>
          <div 
            v-else
            :class="[
              'w-10 h-10 xl:w-12 xl:h-12 rounded-full shrink-0 flex items-center justify-center text-white font-display font-bold text-lg xl:text-xl transition-transform duration-300 group-hover:scale-110',
              isScrolled ? 'bg-gradient-to-br from-royal-blue to-royal-blue-dark' : 'bg-gradient-to-br from-gold to-gold-dark'
            ]"
          >
            SJ
          </div>
          <div class="min-w-0">
            <h1 
              :class="[
                'font-display font-bold text-base xl:text-lg leading-tight whitespace-nowrap transition-colors',
                isScrolled || !isHomePage ? 'text-navy' : 'text-white'
              ]"
            >
              {{ siteInfo?.site_name || 'St. Joseph Province' }}
            </h1>
            <p 
              :class="[
                'text-xs whitespace-nowrap max-w-[190px] xl:max-w-[260px] truncate transition-colors',
                isScrolled || !isHomePage ? 'text-body/70' : 'text-white/80'
              ]"
            >
              {{ siteInfo?.site_tagline || 'Bangladesh' }}
            </p>
          </div>
        </RouterLink>

        <!-- Desktop Navigation -->
        <div class="hidden lg:flex items-center gap-0.5 xl:gap-1 shrink-0">
          <div
            v-for="item in navItems"
            :key="item.path"
            class="relative"
            @mouseenter="item.children && (openDropdown = item.name)"
            @mouseleave="item.children && (openDropdown = null)"
          >
            <!-- Standard Link -->
            <RouterLink
              v-if="!item.children"
              :to="item.path"
              :class="[
                'px-2.5 xl:px-3.5 py-2 text-[13px] xl:text-sm font-medium whitespace-nowrap transition-colors duration-200 rounded-lg relative block',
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
              type="button"
              @click="toggleDesktopDropdown(item.name)"
              :aria-expanded="openDropdown === item.name"
              :class="[
                'px-2.5 xl:px-3.5 py-2 text-[13px] xl:text-sm font-medium whitespace-nowrap transition-colors duration-200 rounded-lg relative flex items-center gap-1',
                isScrolled || !isHomePage
                  ? 'text-navy hover:text-royal-blue hover:bg-royal-blue/5' 
                  : 'text-white/90 hover:text-white hover:bg-white/10'
              ]"
            >
              {{ item.name }}
              <svg
                class="w-4 h-4 shrink-0 transition-transform duration-200"
                :class="{ 'rotate-180': openDropdown === item.name }"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
              </svg>
            </button>

            <!-- Dropdown Menu -->
            <div
              v-if="item.children"
              v-show="openDropdown === item.name"
              class="absolute top-full left-0 w-56 pt-2 z-50"
            >
              <div class="bg-white rounded-xl shadow-royal border border-gold/15 overflow-hidden py-2">
                <RouterLink
                  v-for="child in item.children"
                  :key="child.path"
                  :to="child.path"
                  @click="openDropdown = null"
                  class="block px-4 py-2.5 text-sm text-navy hover:bg-gold/10 hover:text-gold-dark transition-colors"
                  active-class="bg-gold/10 text-gold-dark font-medium"
                >
                  {{ child.name }}
                </RouterLink>
              </div>
            </div>
          </div>
        </div>

        <!-- CTA Button -->
        <div class="hidden lg:block shrink-0">
          <RouterLink
            to="/contact"
            :class="[
              'inline-flex items-center justify-center px-4 xl:px-6 py-2.5 rounded-lg text-[13px] xl:text-sm font-medium whitespace-nowrap transition-[transform,background-color,color,box-shadow] duration-300 hover:-translate-y-0.5',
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
            'lg:hidden relative z-[110] p-2 rounded-lg transition-all duration-300',
            isMenuOpen 
              ? 'text-navy bg-white hover:bg-white/80' 
              : (isScrolled || !isHomePage ? 'text-navy hover:bg-royal-blue/10' : 'text-white hover:bg-white/10')
          ]"
          aria-label="Toggle Menu"
        >
          <div class="w-6 h-5 relative flex flex-col justify-between items-center">
            <span 
              :class="[
                'w-full h-0.5 rounded-full transition-all duration-300 origin-left bg-navy',
                isMenuOpen ? 'rotate-45 translate-x-1' : '',
                !isMenuOpen && !(isScrolled || !isHomePage) ? 'bg-white' : ''
              ]"
            ></span>
            <span 
              :class="[
                'w-full h-0.5 rounded-full transition-all duration-300 bg-navy',
                isMenuOpen ? 'opacity-0 scale-0' : 'opacity-100',
                !isMenuOpen && !(isScrolled || !isHomePage) ? 'bg-white' : ''
              ]"
            ></span>
            <span 
              :class="[
                'w-full h-0.5 rounded-full transition-all duration-300 origin-left bg-navy',
                isMenuOpen ? '-rotate-45 translate-x-1' : '',
                !isMenuOpen && !(isScrolled || !isHomePage) ? 'bg-white' : ''
              ]"
            ></span>
          </div>
        </button>
      </div>
    </div>

    <!-- Mobile Menu Overlay (Teleported to body for reliable visibility) -->
    <Teleport to="body">
      <Transition
        enter-active-class="transition-all duration-500 ease-in-out"
        enter-from-class="opacity-0 translate-x-full"
        enter-to-class="opacity-100 translate-x-0"
        leave-active-class="transition-all duration-400 ease-in-out"
        leave-from-class="opacity-100 translate-x-0"
        leave-to-class="opacity-0 translate-x-full"
      >
        <div
          v-if="isMenuOpen"
          class="lg:hidden fixed inset-0 z-[100] overflow-hidden"
        >
          <!-- Fixed Backdrop -->
          <div class="fixed inset-0 bg-white -z-10"></div>
          <div class="fixed inset-0 bg-gradient-to-br from-gold/10 via-transparent to-royal-blue/10 -z-10"></div>
          
          <!-- Close Button - Fixed at top right -->
          <button
            @click="isMenuOpen = false"
            class="fixed top-6 right-6 z-[120] w-12 h-12 rounded-full bg-navy text-white hover:bg-gold transition-all duration-300 shadow-lg hover:shadow-xl hover:scale-110 flex items-center justify-center group"
            aria-label="Close Menu"
          >
            <svg class="w-6 h-6 transition-transform group-hover:rotate-90" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
          
          <!-- Scrollable Content Layer -->
          <div class="absolute inset-0 overflow-y-auto pt-24 pb-12 px-6">
            <div class="flex flex-col gap-1 max-w-lg mx-auto">
              <template v-for="(item, index) in navItems" :key="item.path">
                <!-- Standard Link -->
                <div 
                  v-if="!item.children"
                  class="overflow-hidden"
                >
                  <RouterLink
                    :to="item.path"
                    @click="isMenuOpen = false"
                    class="block px-4 py-4 text-2xl font-display font-bold text-navy border-b border-gray-100/50 hover:text-gold transition-colors flex items-center justify-between group"
                    :class="`animate-slide-in-right animate-delay-${index * 100}`"
                    active-class="text-gold"
                  >
                    {{ item.name }}
                    <svg class="w-6 h-6 opacity-0 -translate-x-4 group-hover:opacity-100 group-hover:translate-x-0 transition-all text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
                    </svg>
                  </RouterLink>
                </div>

                <!-- Collapsible Group -->
                <div 
                  v-else 
                  class="flex flex-col"
                  :class="`animate-slide-in-right animate-delay-${index * 100}`"
                >
                  <button
                    @click="toggleMobileSubmenu(item.name)"
                    class="flex items-center justify-between px-4 py-4 text-2xl font-display font-bold text-navy border-b border-gray-100/50"
                  >
                    {{ item.name }}
                    <svg 
                      :class="['w-6 h-6 transition-transform duration-300', activeSubmenu === item.name ? 'rotate-180' : '']"
                      fill="none" stroke="currentColor" viewBox="0 0 24 24"
                    >
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
                    </svg>
                  </button>
                  
                  <Transition
                    enter-active-class="transition-all duration-300 ease-out"
                    enter-from-class="max-h-0 opacity-0"
                    enter-to-class="max-h-96 opacity-100"
                    leave-active-class="transition-all duration-200 ease-in"
                    leave-from-class="max-h-96 opacity-100"
                    leave-to-class="max-h-0 opacity-0"
                  >
                    <div v-show="activeSubmenu === item.name" class="overflow-hidden bg-gray-50/50 rounded-xl mt-2 mx-2">
                      <RouterLink
                        v-for="child in item.children"
                        :key="child.path"
                        :to="child.path"
                        @click="isMenuOpen = false"
                        class="block px-6 py-4 text-lg font-medium text-navy/70 border-b border-white/50 last:border-0 hover:text-gold"
                        active-class="text-gold bg-gold/5"
                      >
                        {{ child.name }}
                      </RouterLink>
                    </div>
                  </Transition>
                </div>
              </template>

              <!-- Mobile CTA -->
              <div class="mt-8 px-4" :class="`animate-slide-in-bottom animate-delay-${navItems.length * 100}`">
                <RouterLink
                  to="/contact"
                  @click="isMenuOpen = false"
                  class="flex items-center justify-center w-full py-5 rounded-2xl bg-gradient-to-r from-navy to-royal-blue text-white font-display font-bold text-xl shadow-royal"
                >
                  Contact Us
                  <svg class="w-6 h-6 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
                  </svg>
                </RouterLink>
              </div>

              <!-- Mobile Socials -->
              <div class="mt-12 flex justify-center gap-6" :class="`animate-fade-in animate-delay-${(navItems.length + 1) * 100}`">
                <a v-for="social in socialLinks" :key="social.name" :href="social.url" target="_blank" class="w-12 h-12 rounded-full border border-navy/10 flex items-center justify-center text-navy/40 hover:text-gold hover:border-gold transition-colors">
                  <component :is="social.icon" class="w-6 h-6" />
                </a>
              </div>
            </div>
          </div>
        </div>
      </Transition>
    </Teleport>
  </nav>
</template>

<script setup lang="ts">
import { ref, computed, watch, h } from 'vue'
import { useRoute } from 'vue-router'
import { useWindowScroll, useScrollLock } from '@vueuse/core'
import { useSiteStore } from '@/stores/site'
import { storeToRefs } from 'pinia'

const route = useRoute()
const siteStore = useSiteStore()
const { siteInfo } = storeToRefs(siteStore)
const { y } = useWindowScroll()

const isScrolled = computed(() => y.value > 50)
const isMenuOpen = ref(false)
const activeSubmenu = ref<string | null>(null)
const openDropdown = ref<string | null>(null)

const toggleDesktopDropdown = (name: string) => {
  openDropdown.value = openDropdown.value === name ? null : name
}

watch(() => route.fullPath, () => {
  openDropdown.value = null
  isMenuOpen.value = false
})

// Lock body scroll when menu is open
const isLocked = useScrollLock(document.documentElement)
watch(isMenuOpen, (val) => {
  isLocked.value = val
})

const isHomePage = computed(() => route.path === '/')

const toggleMobileSubmenu = (name: string) => {
  if (activeSubmenu.value === name) {
    activeSubmenu.value = null
  } else {
    activeSubmenu.value = name
  }
}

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
  { name: 'News', path: '/news' },
  { name: 'Resources', path: '/resources' },
]
</script>
