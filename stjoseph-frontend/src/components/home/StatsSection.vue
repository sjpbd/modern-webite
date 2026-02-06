<template>
  <section class="py-20 bg-gradient-to-r from-royal-blue via-royal-blue-dark to-royal-blue relative overflow-hidden">
    <!-- Background Pattern -->
    <div class="absolute inset-0 opacity-10">
      <div class="absolute top-0 left-0 w-full h-full" style="background-image: radial-gradient(circle at 2px 2px, white 1px, transparent 0); background-size: 40px 40px;"></div>
    </div>
    
    <!-- Decorative Elements -->
    <div class="absolute top-0 left-0 w-64 h-64 bg-gold/10 rounded-full -translate-x-1/2 -translate-y-1/2 blur-3xl"></div>
    <div class="absolute bottom-0 right-0 w-48 h-48 bg-gold/10 rounded-full translate-x-1/3 translate-y-1/3 blur-3xl"></div>
    
    <!-- Gold Divider Top -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>

    <div class="container-custom relative z-10">
      <div class="grid grid-cols-2 lg:grid-cols-4 gap-8 lg:gap-12">
        <div
          v-for="(stat, index) in stats"
          :key="stat.label"
          class="text-center group"
          :class="`animate-fade-in animate-delay-${(index + 1) * 100}`"
        >
          <!-- Icon Circle -->
          <div class="w-16 h-16 mx-auto mb-4 rounded-full bg-gold/20 flex items-center justify-center group-hover:bg-gold/30 transition-all duration-300 group-hover:scale-110">
            <svg class="w-8 h-8 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path v-if="index === 0" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
              <path v-else-if="index === 1" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
              <path v-else-if="index === 2" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" />
              <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          
          <!-- Counter -->
          <div class="text-4xl md:text-5xl lg:text-6xl font-accent font-bold text-white mb-2 drop-shadow-lg">
            <span ref="countRefs">{{ animatedValues[index] }}</span>{{ stat.suffix }}
          </div>
          
          <!-- Label -->
          <p class="text-gold/80 text-sm md:text-base font-medium">{{ stat.label }}</p>
          
          <!-- Gold Divider -->
          <div class="mt-4 w-12 h-0.5 bg-gradient-to-r from-transparent via-gold to-transparent mx-auto"></div>
        </div>
      </div>
    </div>
    
    <!-- Gold Divider Bottom -->
    <div class="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'

const { getStats } = useApi()

const stats = ref([
  { value: 130, suffix: '+', label: 'Holy Cross Brothers' },
  { value: 22, suffix: '', label: 'Schools & Colleges' },
  { value: 10, suffix: '', label: 'Hostels' },
  { value: 25, suffix: '+', label: 'Years of Province' },
])

const animatedValues = ref([0, 0, 0, 0])

const animateValue = (index: number, target: number, duration: number = 2000) => {
  const start = 0
  const increment = target / (duration / 16)
  let current = start
  
  const timer = setInterval(() => {
    current += increment
    if (current >= target) {
      animatedValues.value[index] = target
      clearInterval(timer)
    } else {
      animatedValues.value[index] = Math.floor(current)
    }
  }, 16)
}

onMounted(async () => {
  const fetchedStats = await getStats()
  if (fetchedStats.brothers_count > 0) {
    stats.value = [
      { value: fetchedStats.brothers_count, suffix: '+', label: 'Holy Cross Brothers' },
      { value: fetchedStats.schools_count, suffix: '', label: 'Schools & Colleges' },
      { value: 10, suffix: '', label: 'Hostels' },
      { value: fetchedStats.years_of_service, suffix: '+', label: 'Years of Province' },
    ]
  }
  
  // Animate counters
  stats.value.forEach((stat, index) => {
    setTimeout(() => {
      animateValue(index, stat.value)
    }, index * 200)
  })
})
</script>
