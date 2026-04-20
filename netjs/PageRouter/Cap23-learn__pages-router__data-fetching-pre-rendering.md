# Pages Router: Pre-rendering | Next.js

> **URL original:** https://nextjs.org/learn/pages-router/data-fetching-pre-rendering  
> **Modo:** json  
> **Idioma:** EN (original)

---

22

Chapter 22

# Pre-rendering

Before we talk about [data fetching](/docs/basic-features/data-fetching), let’s talk about one of the most important concepts in Next.js: [**Pre-rendering**](/docs/basic-features/pages#pre-rendering).

By default, Next.js pre-renders every page. This means that Next.js *generates HTML for each page in advance*, instead of having it all done by client-side JavaScript. Pre-rendering can result in better performance and [SEO](https://en.wikipedia.org/wiki/Search_engine_optimization).

Each generated HTML is associated with minimal JavaScript code necessary for that page. When a page is loaded by the browser, its JavaScript code runs and makes the page fully interactive. (This process is called **hydration**.)

### Check That Pre-rendering Is Happening

You can check that pre-rendering is happening by taking the following steps:

1. Disable JavaScript in your browser. ([Here’s how in Chrome](https://developer.chrome.com/docs/devtools/javascript/disable/)).
2. [Try accessing this page](https://next-learn-starter.vercel.app/) (the final result of this tutorial).

You should see that your app is rendered without JavaScript. That’s because Next.js has pre-rendered the app into static HTML, allowing you to see the app UI without running JavaScript.

> **Note**: You can also try the above steps on `localhost`, but CSS won’t be loaded if you disable JavaScript.

If your app is a plain React.js app (without Next.js), there’s no [pre-rendering](/docs/basic-features/pages#pre-rendering), so you won’t be able to see the app if you disable JavaScript. For example:

- Enable JavaScript in your browser and [check out this page](https://create-react-template.vercel.app/). This is a plain React.js app built with [Create React App](https://create-react-app.dev/).
- Now, disable JavaScript and access [the same page](https://create-react-template.vercel.app/) again.
- You won’t see the app anymore — instead, it’ll say "You need to enable JavaScript to run this app." This is because the app is not pre-rendered into static HTML.

### Summary: Pre-rendering vs. No Pre-rendering

Here’s a quick graphical summary:

![Pre-rendering](imagenes/image_3955df8c.jpg)
![No pre-rendering](imagenes/image_f2214226.jpg)

Next, let’s talk about **two forms** of pre-rendering in Next.js.

22

## You've Completed Chapter 22

Next Up

23: Two Forms of Pre-rendering

[Start Chapter 23](/learn/pages-router/data-fetching-two-forms)

Was this helpful?

supported.

Send