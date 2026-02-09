<template>
  <div ref="root" class="reveal-hidden">
    <slot></slot>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

gsap.registerPlugin(ScrollTrigger)

const props = defineProps({
  delay: {
    type: Number,
    default: 0
  },
  duration: {
    type: Number,
    default: 0.8
  },
  y: {
    type: Number,
    default: 30
  }
})

const root = ref<HTMLElement | null>(null)

onMounted(() => {
  if (root.value) {
    gsap.from(root.value, {
      scrollTrigger: {
        trigger: root.value,
        start: 'top 85%',
        toggleActions: 'play none none none'
      },
      y: props.y,
      opacity: 0,
      duration: props.duration,
      delay: props.delay,
      ease: 'power2.out'
    })
  }
})
</script>

<style scoped>
.reveal-hidden {
  opacity: 1; /* GSAP will handle the initial state if correctly configured, but setting it here for SSR safety */
}
</style>
