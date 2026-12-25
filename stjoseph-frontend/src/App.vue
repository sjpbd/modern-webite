<template>
  <div class="min-h-screen flex flex-col">
    <Navbar />
    <main class="flex-1">
      <router-view v-slot="{ Component }">
        <transition name="page-fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
    <Footer />
    
    <!-- Global Notifications -->
    <ToastContainer />

    <!-- Back to Top Button -->
    <transition name="fade">
      <button
        v-if="showBackToTop"
        @click="scrollToTop"
        class="fixed bottom-8 left-8 w-12 h-12 bg-navy text-gold rounded-full shadow-royal z-50 flex items-center justify-center hover:bg-gold hover:text-white transition-all duration-300"
        title="Back to Top"
      >
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 15l7-7 7 7" />
        </svg>
      </button>
    </transition>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { RouterView, useRoute } from 'vue-router'
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import ToastContainer from '@/components/ToastContainer.vue'
import { useSiteStore } from '@/stores/site'
import { useSEO } from '@/composables/useSEO'
import { storeToRefs } from 'pinia'

const siteStore = useSiteStore()
const { siteInfo } = storeToRefs(siteStore)
const showBackToTop = ref(false)
const route = useRoute()

// Pass reactive ref to useSEO
useSEO(siteInfo)

// Reset scroll on route change
watch(() => route.path, () => {
  window.scrollTo({ top: 0, behavior: 'auto' })
})

const handleScroll = () => {
  const shouldShow = window.scrollY > 500
  if (showBackToTop.value !== shouldShow) {
    showBackToTop.value = shouldShow
  }
}

const scrollToTop = () => {
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  window.scrollTo({ top: 0, behavior: prefersReducedMotion ? 'auto' : 'smooth' })
}

onMounted(() => {
  siteStore.fetchSiteInfo()
  window.addEventListener('scroll', handleScroll, { passive: true })
  handleScroll()
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>
