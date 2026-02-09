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
import Lenis from 'lenis'

const siteStore = useSiteStore()
const { siteInfo } = storeToRefs(siteStore)
const showBackToTop = ref(false)
const route = useRoute()
let lenis: Lenis | null = null

// Pass reactive ref to useSEO
useSEO(siteInfo)

// Reset scroll on route change
watch(() => route.path, () => {
  if (lenis) {
    lenis.scrollTo(0, { immediate: true })
  } else {
    window.scrollTo(0, 0)
  }
})

const handleScroll = () => {
  showBackToTop.value = window.scrollY > 500
}

const scrollToTop = () => {
  if (lenis) {
    lenis.scrollTo(0, { lerp: 0.1 })
  } else {
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }
}

onMounted(() => {
  siteStore.fetchSiteInfo()
  window.addEventListener('scroll', handleScroll)

  // Initialize Lenis
  lenis = new Lenis({
    duration: 1.2,
    easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
    orientation: 'vertical',
    gestureOrientation: 'vertical',
    smoothWheel: true,
    wheelMultiplier: 1,
    touchMultiplier: 2,
    infinite: false,
  })

  function raf(time: number) {
    lenis?.raf(time)
    requestAnimationFrame(raf)
  }

  requestAnimationFrame(raf)
})

onUnmounted(() => {
  lenis?.destroy()
  window.removeEventListener('scroll', handleScroll)
})
</script>
