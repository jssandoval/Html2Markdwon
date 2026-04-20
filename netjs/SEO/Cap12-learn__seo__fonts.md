# SEO: Optimizing Fonts | Next.js

> **URL original:** https://nextjs.org/learn/seo/fonts  
> **Modo:** json  
> **Idioma:** EN (original)

---

27

Chapter 27

# Optimizing Fonts

[82% of web pages for desktop](https://almanac.httparchive.org/en/2020/fonts) use web fonts. Custom fonts are important for the branding, design, and cross-browser/device consistency of your site. However, using a web font should not come at the cost of performance.

Next.js has built-in [Automatic Webfont Optimization](/docs/basic-features/font-optimization) that inlines font CSS at build time, eliminating an extra round trip to fetch font declarations. This results in improvements to First Contentful Paint (FCP) and Largest Contentful Paint (LCP).

For example, here is the before and after of Next.js optimizing your font.

Before optimizing, an extra network request is needed:

```
<link href="https://fonts.googleapis.com/css2?family=Inter" rel="stylesheet" />
```

After optimizing, Next.js inlines the font CSS for you:

```
<style data-href="https://fonts.googleapis.com/css2?family=Inter">
  @font-face{font-family:'Inter';font-style:normal; }
</style>
```

27

## You've Completed Chapter 27

Next Up

28: Optimizing Third-Party Scripts

[Start Chapter 28](/learn/seo/third-party-scripts)

Was this helpful?

supported.

Send