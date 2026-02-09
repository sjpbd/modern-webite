<template>
  <div class="fixed bottom-4 right-4 z-[100] flex flex-col gap-2 max-w-md w-full sm:w-auto">
    <TransitionGroup
      enter-active-class="transition duration-300 ease-out"
      enter-from-class="transform translate-y-4 opacity-0 scale-95"
      enter-to-class="transform translate-y-0 opacity-100 scale-100"
      leave-active-class="transition duration-200 ease-in"
      leave-from-class="transform translate-y-0 opacity-100 scale-100"
      leave-to-class="transform translate-y-2 opacity-0 scale-95"
    >
      <div
        v-for="toast in toasts"
        :key="toast.id"
        :class="[
          'px-6 py-4 rounded-xl shadow-gold shadow-2xl flex items-center gap-4 backdrop-blur-md border border-white/20',
          getStatusClass(toast.type)
        ]"
      >
        <!-- Icon -->
        <div :class="['w-10 h-10 rounded-full flex items-center justify-center shrink-0', getIconBgClass(toast.type)]">
          <svg v-if="toast.type === 'success'" class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
          </svg>
          <svg v-else-if="toast.type === 'error'" class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
          <svg v-else class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>

        <div class="flex-1">
          <p class="text-white font-medium leading-tight">
            {{ toast.message }}
          </p>
        </div>

        <button 
          @click="toastStore.removeToast(toast.id)"
          class="text-white/60 hover:text-white transition-colors"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>
    </TransitionGroup>
  </div>
</template>

<script setup lang="ts">
import { useToastStore, type ToastType } from '@/stores/toast'
import { storeToRefs } from 'pinia'

const toastStore = useToastStore()
const { toasts } = storeToRefs(toastStore)

const getStatusClass = (type: ToastType) => {
  switch (type) {
    case 'success': return 'bg-emerald-600/90'
    case 'error': return 'bg-rose-600/90'
    case 'warning': return 'bg-amber-500/90'
    default: return 'bg-navy/90'
  }
}

const getIconBgClass = (type: ToastType) => {
  switch (type) {
    case 'success': return 'bg-emerald-500'
    case 'error': return 'bg-rose-500'
    case 'warning': return 'bg-amber-400'
    default: return 'bg-royal-blue'
  }
}
</script>
