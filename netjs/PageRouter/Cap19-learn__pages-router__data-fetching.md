# Pages Router: Pre-rendering and Data Fetching | Next.js

> **URL original:** https://nextjs.org/learn/pages-router/data-fetching  
> **Modo:** json  
> **Idioma:** EN (original)

---

20

Chapter 20

# Pre-rendering and Data Fetching

We’d like to create a blog (here’s [the desired result](https://next-learn-starter.vercel.app/)), but so far we’ve added no blog content.
In this lesson, we’ll learn how to fetch external blog data into our app. We’ll store the blog content in the file system, but it’ll work if the content is stored elsewhere (e.g. database or [Headless CMS](https://en.wikipedia.org/wiki/Headless_content_management_system)).

### What You’ll Learn in This Lesson

In this lesson, you’ll learn about:

- Next.js’ [pre-rendering](/docs/basic-features/pages#pre-rendering) feature.
- The two forms of pre-rendering: [Static Generation](/docs/basic-features/pages#static-generation-recommended) and [Server-side Rendering](/docs/basic-features/pages#server-side-rendering).
- Static Generation [with data](/docs/basic-features/pages#static-generation-with-data), and [without data](/docs/basic-features/pages#static-generation-without-data).
- [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) and how to use it to import external blog data into the index page.
- Some useful information on [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation).

20

## You've Completed Chapter 20

Next Up

21: Set up

[Start Chapter 21](/learn/pages-router/data-fetching-setup)

Was this helpful?

supported.

Send