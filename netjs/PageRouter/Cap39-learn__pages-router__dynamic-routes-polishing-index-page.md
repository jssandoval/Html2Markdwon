# Pages Router: Polishing the Index Page | Next.js

> **URL original:** https://nextjs.org/learn/pages-router/dynamic-routes-polishing-index-page  
> **Modo:** json  
> **Idioma:** EN (original)

---

35

Chapter 35

# Polishing the Index Page

Next, let’s update our index page (`pages/index.js`). We need to add links to each post page using the [`Link`](/docs/api-reference/next/link) component.

Open `pages/index.js` and add the following imports at the top of the file for [`Link`](/docs/api-reference/next/link) and `Date`:

```
import Link from 'next/link';
import Date from '../components/date';
```

Then, near the bottom of the `Home` component in the same file, replace the `li` tag with the following:

```
<li className={utilStyles.listItem} key={id}>
  <Link href={`/posts/${id}`}>{title}</Link>
  <br />
  <small className={utilStyles.lightText}>
    <Date dateString={date} />
  </small>
</li>
```

If you go to <http://localhost:3000>, the page now has links to each article:

![Links](imagenes/image_c3199c9d.jpg)
> If something is not working, make sure your code [looks like this](https://github.com/vercel/next-learn/blob/main/basics/api-routes-starter/pages/posts/%5Bid%5D.js).

That’s it! Before we wrap up this lesson, let’s talk about some tips for [dynamic routes](/docs/routing/dynamic-routes) on the next page.

35

## You've Completed Chapter 35

Next Up

36: Dynamic Routes Details

[Start Chapter 36](/learn/pages-router/dynamic-routes-dynamic-routes-details)

Was this helpful?

supported.

Send