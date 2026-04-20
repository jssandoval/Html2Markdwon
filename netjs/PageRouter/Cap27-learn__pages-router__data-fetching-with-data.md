# Pages Router: Static Generation with and without Data | Next.js

> **URL original:** https://nextjs.org/learn/pages-router/data-fetching-with-data  
> **Modo:** json  
> **Idioma:** EN (original)

---

24

Chapter 24

# Static Generation with and without Data

[Static Generation](/docs/pages/building-your-application/rendering/static-site-generation) can be done with and without data.

So far, all the pages we’ve created do not require fetching external data. Those pages will automatically be statically generated when the app is built for production.

![Static Generation without Data](imagenes/image_e9f46840.jpg)

However, for some pages, you might not be able to render the HTML without first fetching some external data. Maybe you need to access the file system, fetch external API, or query your database at build time. Next.js supports this case — [Static Generation **with data**](https://nextjs.org/docs/basic-features/pages#static-generation-with-data) — out of the box.

![Static Generation with Data](imagenes/image_a0664b13.jpg)

### Static Generation with Data using `getStaticProps`

How does it work? Well, in Next.js, when you export a page component, you can also export an `async` function called [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation). If you do this, then:

- [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) runs at build time in production, and…
- Inside the function, you can fetch external data and send it as props to the page.

```
export default function Home(props) { ... }

export async function getStaticProps() {
  // Get external data from the file system, API, DB, etc.
  const data = ...

  // The value of the `props` key will be
  //  passed to the `Home` component
  return {
    props: ...
  }
}
```

Essentially, [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) allows you to tell Next.js: *"Hey, this page has some data dependencies — so when you pre-render this page at build time, make sure to resolve them first!"*

> **Note**: In development mode, [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) runs on each request instead.

### Let’s Use `getStaticProps`

It’s easier to learn by doing, so starting from the next page, we’ll use [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) to implement our blog.

24

## You've Completed Chapter 24

Next Up

25: Implement getStaticProps

[Start Chapter 25](/learn/pages-router/data-fetching-implement-getstaticprops)

Was this helpful?

supported.

Send