# SEO: SEO Impact | Next.js

> **URL original:** https://nextjs.org/learn/seo/seo-impact  
> **Modo:** json  
> **Idioma:** EN (original)

---

21

Chapter 21

# SEO Impact

The main objective of Google's search engine is to give users the best results
possible while taking localization and misspellings into account. In every
case, Google cares about giving users a fast and smooth result with great
website experience. [Web page speed](https://developers.google.com/web/updates/2018/07/search-ads-speed) on mobile devices has been a ranking factor since 2018. However, it's not
been clear what specific performance metrics the Google Search algorithm uses as
part of ranking until now.

This changed in June 2021, when Google provided [a set of specific metrics and ranges](https://developers.google.com/search/blog/2021/04/more-details-page-experience) to analyze and optimize your performance.

![Search experience signals details for the June 2021 Google algorithm update.](imagenes/image_76f7311b.jpg)

### Lighthouse (v6) Weights for Vitals

The three metrics are not necessarily valued equally. In [Lighthouse](https://developers.google.com/web/tools/lighthouse), different weights are assigned to each of the Core Web Vitals:

- **Largest Contentful Paint**: 25%
- **Total Blocking Time**: 25%
- **First Contentful Paint**: 15%
- **Speed Index**: 15%
- **Time to Interactive**: 15%
- **Cumulative Layout Shift**: 5%

This is similar to [First Input Delay](/learn/seo/fid).

**Note:** The Google ranking impact will be the same for all pages in the good range for all Core Web Vitals, regardless of their individual Core Web Vitals scores.

### UX Impact

Most conversations around Core Web Vitals are primarily focused on SEO.

While it's true that Core Web Vitals are an initiative designed to measure and push the improvement of page experience and search ranking, it's the users who ultimately benefit from these changes.

Core Web Vitals help to strive for the best page experience. According to a [study performed by Amazon in 2012](https://www.fastcompany.com/1825005/how-one-second-could-cost-amazon-16-billion-sales), one additional second of load time could potentially cost the company 1.6 billion USD. Studies like this showcase the importance of a great page experience and a fast website, both of which Core Web Vitals help to achieve.

### Further Reading

- Chromium: [The Science Behind Web Vitals](https://blog.chromium.org/2020/05/the-science-behind-web-vitals.html)

21

## You've Completed Chapter 21

Next Up

22: Improving your Core Web Vitals

[Start Chapter 22](/learn/seo/improve)

Was this helpful?

supported.

Send