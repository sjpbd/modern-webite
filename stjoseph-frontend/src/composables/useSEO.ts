import { useHead } from '@unhead/vue'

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
}

export function useSEO(config: SEOConfig = {}) {
    const baseUrl = import.meta.env.VITE_APP_URL || 'https://stjosephprovince.org'
    const siteName = 'St. Joseph Province, Bangladesh'
    const defaultDescription = 'St. Joseph Province of the Congregation of Holy Cross in Bangladesh. Serving through education, rehabilitation, and formation since 1853. 130+ Brothers, 22 Schools & Colleges, dedicated to faith and service.'
    const defaultImage = `${baseUrl}/images/og-image.jpg`

    const {
        title = siteName,
        description = defaultDescription,
        image = defaultImage,
        url = baseUrl,
        type = 'website',
        publishedTime,
        modifiedTime,
        author,
        tags,
        section
    } = config

    const fullTitle = title === siteName ? siteName : `${title} | ${siteName}`

    useHead({
        title: fullTitle,
        meta: [
            // Primary Meta Tags
            { name: 'title', content: fullTitle },
            { name: 'description', content: description },
            { name: 'keywords', content: 'Holy Cross Brothers, St. Joseph Province, Bangladesh, Catholic Education, Religious Congregation, Blessed Basil Moreau, Christian Formation, Social Service, Rehabilitation, Dhaka' },
            { name: 'author', content: author || 'St. Joseph Province, Bangladesh' },
            { name: 'robots', content: 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1' },
            { name: 'language', content: 'English' },
            { name: 'revisit-after', content: '7 days' },
            { name: 'theme-color', content: '#d1b000' },

            // Open Graph / Facebook
            { property: 'og:type', content: type },
            { property: 'og:url', content: url },
            { property: 'og:title', content: fullTitle },
            { property: 'og:description', content: description },
            { property: 'og:image', content: image },
            { property: 'og:image:width', content: '1200' },
            { property: 'og:image:height', content: '630' },
            { property: 'og:site_name', content: siteName },
            { property: 'og:locale', content: 'en_US' },

            // Twitter Card
            { name: 'twitter:card', content: 'summary_large_image' },
            { name: 'twitter:url', content: url },
            { name: 'twitter:title', content: fullTitle },
            { name: 'twitter:description', content: description },
            { name: 'twitter:image', content: image },

            // Article specific meta tags
            ...(type === 'article' && publishedTime ? [{ property: 'article:published_time', content: publishedTime }] : []),
            ...(type === 'article' && modifiedTime ? [{ property: 'article:modified_time', content: modifiedTime }] : []),
            ...(type === 'article' && author ? [{ property: 'article:author', content: author }] : []),
            ...(type === 'article' && section ? [{ property: 'article:section', content: section }] : []),
            ...(type === 'article' && tags ? tags.map(tag => ({ property: 'article:tag', content: tag })) : []),
        ],
        link: [
            { rel: 'canonical', href: url },
            { rel: 'icon', type: 'image/x-icon', href: '/favicon.ico' },
            { rel: 'apple-touch-icon', sizes: '180x180', href: '/apple-touch-icon.png' },
            { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32x32.png' },
            { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/favicon-16x16.png' },
            { rel: 'manifest', href: '/site.webmanifest' },
        ],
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
