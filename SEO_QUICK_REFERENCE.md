# SEO Quick Reference Card

## 🚀 Quick Start - Adding SEO to a New Page

### Step 1: Import the composable
```typescript
import { useSEO, useBreadcrumbSchema } from '@/composables/useSEO'
```

### Step 2: Add SEO configuration
```typescript
useSEO({
  title: 'Your Page Title',
  description: 'Your page description (150-160 characters)',
  url: 'https://stjosephprovince.org/your-page',
  type: 'website' // or 'article' for news/blog
})
```

### Step 3: Add breadcrumbs (optional but recommended)
```typescript
useBreadcrumbSchema([
  { name: 'Home', url: 'https://stjosephprovince.org/' },
  { name: 'Your Page', url: 'https://stjosephprovince.org/your-page' }
])
```

---

## 📝 SEO Best Practices Cheat Sheet

### Title Tags
- ✅ Keep under 60 characters
- ✅ Include primary keyword
- ✅ Make it compelling
- ✅ Format: "Page Title | St. Joseph Province, Bangladesh"

### Meta Descriptions
- ✅ 150-160 characters
- ✅ Include call-to-action
- ✅ Use active voice
- ✅ Include target keywords naturally

### Images
- ✅ Use descriptive file names (holy-cross-brothers.jpg)
- ✅ Add alt text for all images
- ✅ Optimize file sizes (use WebP if possible)
- ✅ Use responsive images

---

## 🎯 Target Keywords

### Primary (Use in titles and H1)
- Holy Cross Brothers
- St. Joseph Province Bangladesh
- Catholic education Bangladesh

### Secondary (Use in content)
- Christian schools Dhaka
- Religious formation
- Catholic social service

---

## 📊 SEO Monitoring Tools

### Essential Tools (Free)
1. **Google Search Console** - https://search.google.com/search-console
   - Submit sitemap
   - Monitor indexing
   - Track search performance

2. **Google Rich Results Test** - https://search.google.com/test/rich-results
   - Validate structured data
   - Preview search appearance

3. **Facebook Sharing Debugger** - https://developers.facebook.com/tools/debug/
   - Test Open Graph tags
   - Clear Facebook cache

4. **PageSpeed Insights** - https://pagespeed.web.dev/
   - Monitor performance
   - Check Core Web Vitals

---

## ✅ Monthly SEO Checklist

### Content
- [ ] Publish 2-4 new articles/news
- [ ] Update old content
- [ ] Add new images with alt text
- [ ] Check for broken links

### Technical
- [ ] Check Google Search Console for errors
- [ ] Monitor page speed
- [ ] Update sitemap if new pages added
- [ ] Check mobile usability

### Analytics
- [ ] Review traffic trends
- [ ] Check top performing pages
- [ ] Analyze keyword rankings
- [ ] Monitor bounce rate

---

## 🆘 Common Issues & Fixes

### Issue: Page not showing in Google
**Fix**: Submit URL in Google Search Console → URL Inspection → Request Indexing

### Issue: Social media preview not updating
**Fix**: Use Facebook Debugger to clear cache

### Issue: Structured data errors
**Fix**: Use Rich Results Test to identify and fix errors

### Issue: Slow page speed
**Fix**: Optimize images, enable caching, minimize CSS/JS

---

## 📞 Quick Links

- **Sitemap**: https://stjosephprovince.org/sitemap.xml
- **Robots.txt**: https://stjosephprovince.org/robots.txt
- **SEO Guide**: `/stjoseph-frontend/SEO_GUIDE.md`
- **Full Report**: `/SEO_OPTIMIZATION_REPORT.md`

---

## 🎓 Learning Resources

- **Google SEO Starter Guide**: https://developers.google.com/search/docs/beginner/seo-starter-guide
- **Schema.org Documentation**: https://schema.org/
- **Web.dev SEO**: https://web.dev/learn/seo/

---

**Last Updated**: February 6, 2026
