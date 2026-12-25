<template>
  <section class="relative h-screen min-h-[600px] overflow-hidden">
    <!-- Decorative Gradient Background -->
    <div class="absolute inset-0 bg-gradient-royal">
      <div class="absolute inset-0 opacity-30 pointer-events-none">
        <div class="absolute top-1/4 left-1/4 w-96 h-96 rounded-full" style="background: radial-gradient(circle, rgba(30,58,138,0.8) 0%, transparent 70%);"></div>
        <div class="absolute bottom-1/4 right-1/4 w-64 h-64 rounded-full" style="background: radial-gradient(circle, rgba(212,175,55,0.7) 0%, transparent 70%);"></div>
      </div>
    </div>
    
    <!-- Decorative Pattern Overlay -->
    <div class="absolute inset-0 opacity-5" style="background-image: url('data:image/svg+xml,%3Csvg width=\'60\' height=\'60\' viewBox=\'0 0 60 60\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cg fill=\'none\' fill-rule=\'evenodd\'%3E%3Cg fill=\'%23d4af37\' fill-opacity=\'1\'%3E%3Cpath d=\'M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z\'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E');"></div>

    <!-- Background Media (Images / Uploaded Video / YouTube) -->
    <div class="absolute inset-0 z-0">
      <div
        v-for="(slide, index) in slides"
        :key="slide.id"
        class="absolute inset-0 overflow-hidden transition-opacity duration-700 ease-out"
        :class="getSlideLayerClass(index)"
      >
        <!-- Uploaded Video -->
        <video
          v-if="slide.media_type === 'video' && (slide.video_url || slide.video)"
          :ref="(el) => setVideoRef(el, index)"
          :src="slide.video_url || slide.video"
          :poster="slide.image_url || slide.image || undefined"
          :autoplay="index === currentSlide && !prefersReducedMotion"
          :muted="isMuted"
          loop
          playsinline
          :preload="index === currentSlide ? 'auto' : 'none'"
          class="w-full h-full object-cover"
        />

        <!-- YouTube Video (Full-Bleed Responsive Cover) -->
        <div
          v-else-if="slide.media_type === 'youtube' && getYoutubeId(slide)"
          class="relative w-full h-full overflow-hidden pointer-events-none"
        >
          <img
            v-if="slide.image_url || slide.image"
            :src="slide.image_url || slide.image"
            :alt="slide.title"
            class="absolute inset-0 w-full h-full object-cover"
          />
          <iframe
            v-if="currentSlide === index"
            :src="getYoutubeEmbedUrl(slide)"
            :title="slide.title"
            class="hero-youtube-iframe"
            frameborder="0"
            allow="autoplay; encrypted-media; picture-in-picture"
            allowfullscreen
          ></iframe>
        </div>

        <!-- Image Slide (Default) -->
        <img
          v-else-if="shouldLoadSlideImage(index) && (slide.image_url || slide.image) && !failedSlides[slide.id]"
          :src="slide.image_url || slide.image"
          :alt="slide.title"
          :fetchpriority="index === currentSlide ? 'high' : 'low'"
          loading="eager"
          decoding="async"
          @load="onSlideImageLoad(slide.id, index)"
          @error="failedSlides[slide.id] = true"
          class="w-full h-full object-cover transition-opacity duration-300"
          :class="loadedSlides[slide.id] ? 'opacity-100' : 'opacity-0'"
        />

        <div class="absolute inset-0 bg-gradient-to-t from-navy/80 via-navy/20 to-black/20 pointer-events-none"></div>
      </div>
    </div>

    <!-- Floating Decorations -->
    <div class="absolute inset-0 pointer-events-none overflow-hidden">
      <!-- Gold Cross Decorations -->
      <div class="absolute top-20 left-10 text-gold/20 text-6xl animate-float">✝</div>
      <div class="absolute bottom-32 right-20 text-gold/20 text-4xl animate-float" style="animation-delay: 1s;">✝</div>
      <div class="absolute top-1/3 right-1/4 text-gold/10 text-3xl animate-float" style="animation-delay: 2s;">✝</div>
      
      <!-- Floating Circles -->
      <div class="absolute top-1/4 left-1/3 w-4 h-4 rounded-full bg-gold/30 animate-float"></div>
      <div class="absolute bottom-1/4 right-1/3 w-3 h-3 rounded-full bg-gold/20 animate-float" style="animation-delay: 0.5s;"></div>
      <div class="absolute top-1/2 right-20 w-2 h-2 rounded-full bg-gold/40 animate-float" style="animation-delay: 1.5s;"></div>
    </div>

    <!-- Content (Bottom Middle) -->
    <div class="relative z-20 h-full flex items-end justify-center pb-16 md:pb-20 pointer-events-none">
      <div class="container-custom">
        <div class="max-w-5xl mx-auto text-center px-4">
          <Transition
            enter-active-class="transition-all duration-700 ease-out"
            enter-from-class="opacity-0 translate-y-6"
            enter-to-class="opacity-100 translate-y-0"
            mode="out-in"
          >
            <div :key="currentSlide">
              <!-- Gold Line Accent -->
              <div class="w-16 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full mb-4 mx-auto"></div>
              
              <h1 class="text-2xl sm:text-3xl md:text-4xl lg:text-5xl md:whitespace-nowrap font-accent font-bold text-white leading-tight drop-shadow-lg">
                {{ slides[currentSlide]?.title }}
              </h1>
            </div>
          </Transition>
        </div>
      </div>
    </div>

    <!-- Slide Indicators -->
    <div class="absolute bottom-8 left-1/2 -translate-x-1/2 z-20 flex gap-3">
      <button
        v-for="(_, index) in slides"
        :key="index"
        @click="goToSlide(index)"
        class="h-3 rounded-full transition-all duration-300"
        :class="currentSlide === index ? 'bg-gold w-10 shadow-gold' : 'bg-white/40 w-3 hover:bg-white/60'"
      />
    </div>

    <!-- Navigation Arrows -->
    <button
      @click="prevSlide"
      class="absolute left-4 md:left-8 top-1/2 -translate-y-1/2 z-20 w-14 h-14 rounded-full bg-white/10 backdrop-blur-sm flex items-center justify-center text-white hover:bg-gold transition-all duration-300 hover:scale-110 border border-white/20"
    >
      <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
      </svg>
    </button>
    <button
      @click="nextSlide"
      class="absolute right-4 md:right-8 top-1/2 -translate-y-1/2 z-20 w-14 h-14 rounded-full bg-white/10 backdrop-blur-sm flex items-center justify-center text-white hover:bg-gold transition-all duration-300 hover:scale-110 border border-white/20"
    >
      <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
      </svg>
    </button>

    <!-- Video Audio Toggle (when active slide is an uploaded video or YouTube) -->
    <button
      v-if="isCurrentVideoSlide"
      @click="toggleMute"
      type="button"
      class="absolute bottom-8 left-6 md:left-8 z-20 px-3.5 py-2 rounded-full bg-navy/60 backdrop-blur-sm text-white/90 hover:bg-gold hover:text-white transition-colors duration-200 border border-white/20 flex items-center gap-2 text-xs font-medium"
      :title="isMuted ? 'Unmute video' : 'Mute video'"
    >
      <svg v-if="isMuted" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2" />
      </svg>
      <svg v-else class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
      </svg>
      <span>{{ isMuted ? 'Unmute' : 'Mute' }}</span>
    </button>

    <!-- Scroll Indicator -->
    <div class="absolute bottom-8 right-8 hidden md:flex flex-col items-center gap-2 text-white/60">
      <span class="text-xs uppercase tracking-wider font-medium">Scroll</span>
      <div class="w-6 h-10 rounded-full border-2 border-white/30 flex justify-center pt-2">
        <div class="w-1.5 h-3 bg-gold rounded-full animate-bounce"></div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useApi } from '@/composables/useApi'
import type { HeroSlide } from '@/types'

const { getHeroSlides } = useApi()

const HERO_CACHE_KEY = 'sjp_hero_slides_v1'
const readCachedSlides = (): HeroSlide[] => {
  try {
    const raw = localStorage.getItem(HERO_CACHE_KEY)
    if (!raw) return []
    const parsed = JSON.parse(raw)
    return Array.isArray(parsed) ? parsed : []
  } catch {
    return []
  }
}

const initialSlides = readCachedSlides()
const slides = ref<HeroSlide[]>(initialSlides)
const loadingSlides = ref(initialSlides.length === 0)
const currentSlide = ref(0)
const prevSlideIndex = ref<number | null>(null)
const loadedSlides = ref<Record<number, boolean>>({})
const failedSlides = ref<Record<number, boolean>>({})
const preloadRest = ref(false)

const shouldLoadSlideImage = (index: number) => {
  if (preloadRest.value) return true
  const total = slides.value.length
  if (total === 0) return false
  const next = (currentSlide.value + 1) % total
  return index === currentSlide.value || index === next
}

const onSlideImageLoad = (slideId: number, index: number) => {
  loadedSlides.value[slideId] = true
  if (index === 0) {
    preloadRest.value = true
  }
}

const getSlideLayerClass = (index: number) => {
  if (index === currentSlide.value) return 'opacity-100 z-10'
  if (index === prevSlideIndex.value) return 'opacity-100 z-0 pointer-events-none'
  return 'opacity-0 z-0 pointer-events-none'
}
const isMuted = ref(true)
const prefersReducedMotion = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches
const videoRefs = ref<Record<number, HTMLVideoElement | null>>({})
let autoPlayInterval: ReturnType<typeof setInterval> | null = null

const setVideoRef = (el: unknown, index: number) => {
  videoRefs.value[index] = el instanceof HTMLVideoElement ? el : null
}

const getYoutubeId = (slide: HeroSlide): string | null => {
  if (slide.youtube_embed_id) return slide.youtube_embed_id
  if (!slide.youtube_url) return null
  const match = slide.youtube_url.match(
    /(?:youtube\.com\/(?:watch\?v=|embed\/|shorts\/)|youtu\.be\/)([A-Za-z0-9_-]{11})/
  )
  return match ? match[1] : null
}

const getYoutubeEmbedUrl = (slide: HeroSlide): string => {
  const id = getYoutubeId(slide)
  if (!id) return ''
  const params = new URLSearchParams({
    autoplay: prefersReducedMotion ? '0' : '1',
    mute: isMuted.value ? '1' : '0',
    loop: '1',
    playlist: id,
    controls: '0',
    rel: '0',
    modestbranding: '1',
    playsinline: '1',
    showinfo: '0',
  })
  return `https://www.youtube.com/embed/${id}?${params.toString()}`
}

const isCurrentVideoSlide = computed(() => {
  const slide = slides.value[currentSlide.value]
  return slide?.media_type === 'video' || slide?.media_type === 'youtube'
})

const toggleMute = () => {
  isMuted.value = !isMuted.value
  const activeVideo = videoRefs.value[currentSlide.value]
  if (activeVideo) {
    activeVideo.muted = isMuted.value
  }
}

watch(currentSlide, (activeIdx, oldIdx) => {
  prevSlideIndex.value = oldIdx
  Object.entries(videoRefs.value).forEach(([idx, videoEl]) => {
    if (!videoEl) return
    if (Number(idx) === activeIdx && !prefersReducedMotion) {
      videoEl.play().catch(() => {})
    } else {
      videoEl.pause()
    }
  })
})

const nextSlide = () => {
  currentSlide.value = (currentSlide.value + 1) % slides.value.length
}

const prevSlide = () => {
  currentSlide.value = (currentSlide.value - 1 + slides.value.length) % slides.value.length
}

const goToSlide = (index: number) => {
  currentSlide.value = index
  resetAutoPlay()
}

const resetAutoPlay = () => {
  if (autoPlayInterval) {
    clearInterval(autoPlayInterval)
  }
  autoPlayInterval = setInterval(nextSlide, 6000)
}

onMounted(async () => {
  if (slides.value.length > 0) {
    resetAutoPlay()
  }

  try {
    const fetchedSlides = await getHeroSlides()
    if (fetchedSlides.length > 0) {
      slides.value = fetchedSlides
      try {
        localStorage.setItem(HERO_CACHE_KEY, JSON.stringify(fetchedSlides))
      } catch {
        // Ignore storage quota errors
      }
    } else if (slides.value.length === 0) {
      slides.value = [
        {
          id: 1,
          title: 'Welcome to St. Joseph Province',
          subtitle: 'A community of faith, service, and education',
          image: 'https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1920',
          button_text: 'Explore Our Mission',
          button_link: '/about',
        },
      ]
    }
  } finally {
    loadingSlides.value = false
  }
  resetAutoPlay()
})

onUnmounted(() => {
  if (autoPlayInterval) {
    clearInterval(autoPlayInterval)
  }
})
</script>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 1s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.hero-youtube-iframe {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 100vw;
  height: 56.25vw;
  min-height: 100vh;
  min-width: 177.78vh;
  transform: translate(-50%, -50%);
  pointer-events: none;
}
</style>
