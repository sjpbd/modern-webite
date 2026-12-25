<script setup lang="ts">
import { ref, onUnmounted } from 'vue'

const props = defineProps<{
  intensity?: number
  scale?: number
}>()

const cardRef = ref<HTMLElement | null>(null)
const mouseX = ref(0)
const mouseY = ref(0)
const isHovering = ref(false)
let rafId: number | null = null

const intensity = props.intensity || 15
const scale = props.scale || 1.05

const handleMouseMove = (e: MouseEvent) => {
  if (!cardRef.value || rafId !== null) return

  const clientX = e.clientX
  const clientY = e.clientY

  rafId = requestAnimationFrame(() => {
    rafId = null
    if (!cardRef.value) return
    const rect = cardRef.value.getBoundingClientRect()
    const centerX = rect.left + rect.width / 2
    const centerY = rect.top + rect.height / 2

    mouseX.value = (clientX - centerX) / (rect.width / 2)
    mouseY.value = (clientY - centerY) / (rect.height / 2)
  })
}

const handleMouseEnter = () => {
  isHovering.value = true
}

const handleMouseLeave = () => {
  if (rafId !== null) {
    cancelAnimationFrame(rafId)
    rafId = null
  }
  isHovering.value = false
  mouseX.value = 0
  mouseY.value = 0
}

onUnmounted(() => {
  if (rafId !== null) {
    cancelAnimationFrame(rafId)
  }
})
</script>

<template>
  <div
    ref="cardRef"
    class="tilt-card-container"
    @mousemove="handleMouseMove"
    @mouseenter="handleMouseEnter"
    @mouseleave="handleMouseLeave"
    :style="{
      perspective: '1000px'
    }"
  >
    <div
      class="tilt-card-inner"
      :class="{ 'is-hovering': isHovering }"
      :style="{
        transform: isHovering 
          ? `rotateY(${mouseX * intensity}deg) rotateX(${-mouseY * intensity}deg) scale(${scale})`
          : 'rotateY(0deg) rotateX(0deg) scale(1)',
        transition: isHovering ? 'transform 0.1s ease-out' : 'transform 0.5s cubic-bezier(0.23, 1, 0.32, 1)'
      }"
    >
      <slot />
    </div>
  </div>
</template>

<style scoped>
.tilt-card-container {
  width: 100%;
  height: 100%;
}

.tilt-card-inner {
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
}

.tilt-card-inner.is-hovering {
  will-change: transform;
}
</style>
