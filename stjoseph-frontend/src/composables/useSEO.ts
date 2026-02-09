import { useHead } from '@unhead/vue'
import { computed, isRef } from 'vue'

interface SEOConfig {
    title?: string
    description?: string
    image?: string
    url?: string
    type?: 'website' | 'article'
    publishedTime?: string
    modifiedTime?: string
    author?: string
    tags?: string[]
    section?: string
    favicon?: string
}


export function useSEO(config: SEOConfig | any = {}) {
    const baseUrl = import.meta.env.VITE_APP_URL || 'https://stjosephprovince.org'
    const siteName = 'St. Joseph Province, Bangladesh'
    const defaultDescription = 'St. Joseph Province of the Congregation of Holy Cross in Bangladesh. Serving through education, rehabilitation, and formation since 1853. 130+ Brothers, 22 Schools & Colleges, dedicated to faith and service.'
    const defaultImage = `${baseUrl}/images/og-image.jpg`

    const getMimeType = (url?: string) => {
        if (!url) return 'image/x-icon'
        if (url.endsWith('.png')) return 'image/png'
        if (url.endsWith('.jpg') || url.endsWith('.jpeg')) return 'image/jpeg'
        if (url.endsWith('.svg')) return 'image/svg+xml'
        return 'image/x-icon'
    }

    useHead({
        title: computed(() => {
            const c = isRef(config) ? config.value : config
            if (!c) return siteName
            const t = c.title || siteName
            return t === siteName ? siteName : `${t} | ${siteName}`
        }),
        meta: [
            {
                name: 'description',
                content: computed(() => (isRef(config) ? config.value : config)?.description || defaultDescription)
            },
            {
                property: 'og:title',
                content: computed(() => {
                    const c = isRef(config) ? config.value : config
                    if (!c) return siteName
                    const t = c.title || siteName
                    return t === siteName ? siteName : `${t} | ${siteName}`
                })
            },
            {
                property: 'og:description',
                content: computed(() => (isRef(config) ? config.value : config)?.description || defaultDescription)
            },
            {
                property: 'og:image',
                content: computed(() => (isRef(config) ? config.value : config)?.image || defaultImage)
            },
            { property: 'og:type', content: computed(() => (isRef(config) ? config.value : config)?.type || 'website') },
            { property: 'og:url', content: computed(() => (isRef(config) ? config.value : config)?.url || baseUrl) },
            { name: 'theme-color', content: '#d1b000' },
        ],
        link: computed(() => {
            const c = isRef(config) ? config.value : config
            const links: any[] = [
                { rel: 'canonical', href: c?.url || baseUrl },
                { rel: 'manifest', href: '/site.webmanifest' }
            ]

            if (c?.favicon) {
                links.push({
                    rel: 'icon',
                    type: getMimeType(c.favicon),
                    href: c.favicon
                })
                links.push({
                    rel: 'apple-touch-icon',
                    sizes: '180x180',
                    href: c.favicon
                })
            }

            return links
        }),
    })
}

// Organization Structured Data
export function useOrganizationSchema() {
    const schema = {
        '@context': 'https://schema.org',
        '@type': 'ReligiousOrganization',
        name: 'St. Joseph Province, Bangladesh',
        alternateName: 'Holy Cross Brothers - St. Joseph Province',
        url: 'https://stjosephprovince.org',
        logo: 'https://stjosephprovince.org/images/logo.png',
        description: 'St. Joseph Province of the Congregation of Holy Cross in Bangladesh, serving through education, rehabilitation, and formation since 1853.',
        foundingDate: '1853',
        address: {
            '@type': 'PostalAddress',
            streetAddress: '97 Asad Avenue, Mohammadpur',
            addressLocality: 'Dhaka',
            postalCode: '1207',
            addressCountry: 'BD'
        },
        contactPoint: {
            '@type': 'ContactPoint',
            telephone: '+880-2-9119346',
            contactType: 'General Inquiries',
            email: 'info@stjosephprovince.org',
            availableLanguage: ['English', 'Bengali']
        },
        sameAs: [
            'https://www.facebook.com/stjosephprovince',
            'https://www.youtube.com/@stjosephprovince'
        ],
        founder: {
            '@type': 'Person',
            name: 'Blessed Basil Moreau',
            honorificPrefix: 'Blessed'
        }
    }

    useHead({
        script: [
            {
                type: 'application/ld+json',
                innerHTML: JSON.stringify(schema)
            }
        ]
    })
}

// Article Structured Data
export function useArticleSchema(article: {
    headline: string
    description: string
    image: string
    datePublished: string
    dateModified?: string
    author?: string
    url: string
}) {
    const schema = {
        '@context': 'https://schema.org',
        '@type': 'Article',
        headline: article.headline,
        description: article.description,
        image: article.image,
        datePublished: article.datePublished,
        dateModified: article.dateModified || article.datePublished,
        author: {
            '@type': 'Organization',
            name: article.author || 'St. Joseph Province, Bangladesh'
        },
        publisher: {
            '@type': 'Organization',
            name: 'St. Joseph Province, Bangladesh',
            logo: {
                '@type': 'ImageObject',
                url: 'https://stjosephprovince.org/images/logo.png'
            }
        },
        mainEntityOfPage: {
            '@type': 'WebPage',
            '@id': article.url
        }
    }

    useHead({
        script: [
            {
                type: 'application/ld+json',
                innerHTML: JSON.stringify(schema)
            }
        ]
    })
}

// Breadcrumb Structured Data
export function useBreadcrumbSchema(items: Array<{ name: string; url: string }>) {
    const schema = {
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        itemListElement: items.map((item, index) => ({
            '@type': 'ListItem',
            position: index + 1,
            name: item.name,
            item: item.url
        }))
    }

    useHead({
        script: [
            {
                type: 'application/ld+json',
                innerHTML: JSON.stringify(schema)
            }
        ]
    })
}
