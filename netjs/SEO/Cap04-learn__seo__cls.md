# SEO: Cumulative Layout Shift (CLS) | Next.js

> **URL original:** https://nextjs.org/learn/seo/cls  
> **Modo:** json  
> **Idioma:** EN (original)

---

20

Chapter 20

# Cumulative Layout Shift (CLS)

![Cumulative Layout Shift](imagenes/image_b02eb4ab.jpg)

The **Cumulative Layout Shift (CLS)** metric is a measure of your site’s overall layout stability. A site that unexpectedly shifts layout as the
page loads can lead to accidental user error and distraction.

Cumulative Layout Shift (CLS) occurs when elements have been shifted after initially being rendered by the DOM. Here, a button was rendered to the screen
after the text block, causing the block to shift downward. A combination of impact and distance is considered when calculating CLS.

![Cumulative Layout Shift Example](imagenes/image_cdda5fc9.jpg)

Elements that shift position when new elements render to screen affect CLS.

Each element’s individual layout shift score is only counted toward CLS if unexpected movement occurs. If a new element is added to the DOM or an
existing element changes size, it doesn’t count toward layout shift if the loaded elements maintain their position.

### Further Reading

- Google: [Cumulative Layout Shift Documentation](https://web.dev/cls/)
- Vercel: [Blog: Core Web Vitals - Cumulative Layout Shift](https://vercel.com/blog/core-web-vitals#cumulative-layout-shift)

20

## You've Completed Chapter 20

Next Up

21: SEO Impact

[Start Chapter 21](/learn/seo/seo-impact)

Was this helpful?

supported.

Send