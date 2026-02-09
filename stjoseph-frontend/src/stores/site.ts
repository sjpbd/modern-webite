import { defineStore } from 'pinia'
import { ref } from 'vue'
import { useApi } from '@/composables/useApi'
import type { SiteInfo } from '@/types'

export const useSiteStore = defineStore('site', () => {
    const { getSiteInfo } = useApi()
    const siteInfo = ref<SiteInfo | null>(null)
    const loading = ref(false)

    const fetchSiteInfo = async () => {
        if (siteInfo.value) return siteInfo.value
        loading.value = true
        try {
            const info = await getSiteInfo()
            siteInfo.value = info
            return info
        } catch (error) {
            console.error('Failed to fetch site info:', error)
            return null
        } finally {
            loading.value = false
        }
    }

    return {
        siteInfo,
        loading,
        fetchSiteInfo
    }
})
