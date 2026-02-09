<template>
  <div 
    v-if="type === 'card'"
    class="card-royal glass overflow-hidden h-full"
  >
    <div class="skeleton h-56 w-full"></div>
    <div class="p-6 space-y-4">
      <div class="skeleton h-4 w-1/4 rounded-full"></div>
      <div class="skeleton h-7 w-3/4 rounded-lg"></div>
      <div class="space-y-2">
        <div class="skeleton h-4 w-full rounded-md"></div>
        <div class="skeleton h-4 w-5/6 rounded-md"></div>
      </div>
      <div class="flex justify-between pt-6 border-t border-gold/10 mt-4">
        <div class="skeleton h-4 w-24 rounded-full"></div>
        <div class="skeleton h-4 w-8 rounded-full"></div>
      </div>
    </div>
  </div>

  <div 
    v-else-if="type === 'avatar'"
    class="flex items-center space-x-4"
  >
    <div class="skeleton h-16 w-16 rounded-full flex-shrink-0"></div>
    <div class="space-y-2 flex-1">
      <div class="skeleton h-4 w-1/3 rounded"></div>
      <div class="skeleton h-4 w-1/2 rounded"></div>
    </div>
  </div>

  <div 
    v-else
    class="space-y-4"
  >
    <div v-for="i in lines" :key="i" class="skeleton h-4 rounded" :style="{ width: getWidth(i) }"></div>
  </div>
</template>

<script setup lang="ts">
interface Props {
  type?: 'card' | 'avatar' | 'text'
  lines?: number
}

const props = withDefaults(defineProps<Props>(), {
  type: 'card',
  lines: 3
})

const getWidth = (index: number) => {
  if (index === props.lines) return '60%'
  if (index === 1) return '90%'
  return '100%'
}
</script>
