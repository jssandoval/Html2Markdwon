# Pages Router: API Routes Details | Next.js

> **URL original:** https://nextjs.org/learn/pages-router/api-routes-api-routes-details  
> **Modo:** json  
> **Idioma:** EN (original)

---

40

Chapter 40

# API Routes Details

Here is some essential information you should know about [API Routes](/docs/api-routes/introduction).

### Do Not Fetch an API Route from `getStaticProps` or `getStaticPaths`

You should **not** fetch an API Route from [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) or [`getStaticPaths`](/docs/basic-features/data-fetching#getstaticpaths-static-generation). Instead, write your server-side code directly in [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) or [`getStaticPaths`](/docs/basic-features/data-fetching#getstaticpaths-static-generation) (or call a helper function).

Here’s why: [`getStaticProps`](/docs/basic-features/data-fetching#getstaticprops-static-generation) and [`getStaticPaths`](/docs/basic-features/data-fetching#getstaticpaths-static-generation) run only on the server-side and will never run on the client-side. Moreover, these functions will not be included in the JS bundle for the browser. That means you can write code such as direct database queries without sending them to browsers. Read the [Writing Server-Side code](/docs/basic-features/data-fetching/get-static-props#write-server-side-code-directly) documentation to learn more.

### A Good Use Case: Handling Form Input

A good use case for API Routes is handling form input. For example, you can create a form on your page and have it send a `POST` request to your API Route. You can then write code to directly save it to your database. The API Route code will not be part of your client bundle, so you can safely write server-side code.

```
export default function handler(req, res) {
  const email = req.body.email;
  // Then save email to your database, etc...
}
```

### Preview Mode

[Static Generation](/docs/basic-features/pages#static-generation-recommended) is useful when your pages fetch data from a headless CMS. However, it’s not ideal when you’re writing a draft on your headless CMS and want to **preview** the draft immediately on your page. You’d want Next.js to render these pages at **request time** instead of build time and fetch the draft content instead of the published content. You’d want Next.js to bypass Static Generation only for this specific case.

Next.js has a feature called **Preview Mode** to solve the problem above, and it utilizes [API Routes](/docs/pages/building-your-application/routing/api-routes). To learn more about it take a look at our [Preview Mode](/docs/pages/guides/preview-mode) documentation.

### Dynamic API Routes

API Routes can be dynamic, just like regular pages. Take a look at our [API Routes](/docs/pages/building-your-application/routing/api-routes) documentation to learn more.

### That’s It!

In the next and final basic lesson, we’ll talk about how to deploy your Next.js app to production.

40

## You've Completed Chapter 40

Next Up

41: Deploying Your Next.js App

[Start Chapter 41](/learn/pages-router/deploying-nextjs-app)

Was this helpful?

supported.

Send