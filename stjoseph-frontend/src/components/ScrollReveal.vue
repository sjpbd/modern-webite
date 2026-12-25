<template>
  <div
    ref="root"
    class="scroll-reveal"
    :class="{ 'is-visible': isVisible }"
    :style="{
      '--reveal-y': `${y}px`,
      '--reveal-duration': `${duration}s`,
      '--reveal-delay': `${delay}s`,
    }"
  >
    <slot></slot>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

defineProps({
  delay: {
    type: Number,
    default: 0
  },
  duration: {
    type: Number,
    default: 0.65
  },
  y: {
    type: Number,
    default: 24
  }
})

const root = ref<HTMLElement | null>(null)
const isVisible = ref(false)
let observer: IntersectionObserver | null = null

onMounted(() => {
  if (!root.value) return

  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
    isVisible.value = true
    return
  }

  observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          isVisible.value = true
          observer?.disconnect()
          observer = null
          break
        }
      }
    },
    { threshold: 0.1, rootMargin: '0px 0px -8% 0px' }
  )

  observer.observe(root.value)
})

onUnmounted(() => {
  observer?.disconnect()
  observer = null
})
</script>

<style scoped>
.scroll-reveal {
  opacity: 0;
  transform: translate3d(0, var(--reveal-y, 24px), 0);
  transition:
    opacity var(--reveal-duration, 0.65s) cubic-bezier(0.22, 1, 0.36, 1) var(--reveal-delay, 0s),
    transform var(--reveal-duration, 0.65s) cubic-bezier(0.22, 1, 0.36, 1) var(--reveal-delay, 0s);
}

.scroll-reveal.is-visible {
  opacity: 1;
  transform: translate3d(0, 0, 0);
}

@media (prefers-reduced-motion: reduce) {
  .scroll-reveal {
    opacity: 1;
    transform: none;
    transition: none;
  }
}
</style>
