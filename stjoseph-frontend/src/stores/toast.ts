import { defineStore } from 'pinia'
import { ref } from 'vue'

export type ToastType = 'success' | 'error' | 'info' | 'warning'

interface Toast {
    id: number
    message: string
    type: ToastType
    duration?: number
}

export const useToastStore = defineStore('toast', () => {
    const toasts = ref<Toast[]>([])
    let nextId = 0

    const addToast = (message: string, type: ToastType = 'info', duration: number = 5000) => {
        const id = nextId++
        toasts.value.push({ id, message, type, duration })

        if (duration > 0) {
            setTimeout(() => {
                removeToast(id)
            }, duration)
        }
    }

    const removeToast = (id: number) => {
        const index = toasts.value.findIndex(t => t.id === id)
        if (index !== -1) {
            toasts.value.splice(index, 1)
        }
    }

    const success = (msg: string) => addToast(msg, 'success')
    const error = (msg: string) => addToast(msg, 'error')
    const info = (msg: string) => addToast(msg, 'info')
    const warning = (msg: string) => addToast(msg, 'warning')

    return {
        toasts,
        addToast,
        removeToast,
        success,
        error,
        info,
        warning
    }
})
