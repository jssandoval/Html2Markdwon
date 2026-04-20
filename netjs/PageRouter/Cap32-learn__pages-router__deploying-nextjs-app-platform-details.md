# Pages Router: Next.js and Vercel | Next.js

> **URL original:** https://nextjs.org/learn/pages-router/deploying-nextjs-app-platform-details  
> **Modo:** json  
> **Idioma:** EN (original)

---

45

Chapter 45

# Next.js and Vercel

[Vercel](https://vercel.com) is made by the creators of Next.js and has first-class
support for Next.js. When you deploy your Next.js app to Vercel, the
following happens by default:

- Pages that use [Static Generation](/docs/basic-features/pages#static-generation-recommended) and assets (JS, CSS, images, fonts, etc) will automatically be served from the [Vercel CDN](https://vercel.com), which is blazingly fast.
- Pages that use [Server-Side Rendering](/docs/basic-features/pages#server-side-rendering) and [API routes](/docs/api-routes/introduction) will automatically become isolated [Serverless Functions](https://vercel.com/docs/serverless-functions/introduction). This allows page rendering and API requests to scale infinitely.

Vercel has many more features, such as:

- **Custom Domains:** Once deployed on Vercel, you can assign a custom domain to your Next.js app. Take a look at [our documentation](https://vercel.com/docs/concepts/projects/custom-domains) here.
- **Environment Variables:** You can also set environment variables on Vercel. Take a look at [our documentation](https://vercel.com/docs/build-step#environment-variables) here. You can then [use those environment variables](/docs/basic-features/environment-variables#loading-environment-variables) in your Next.js app.
- **Automatic HTTPS:** HTTPS is enabled by default (including custom domains) and doesn't require extra configuration. We auto-renew SSL certificates.

You can learn more about the platform in the [Vercel documentation](https://vercel.com/docs).

### Preview Deployment for Every Push

> The steps below are **optional** — you can try it or just read it through.

After deploying to Vercel, try doing the following if you can:

- Create a new **branch** on your app.
- Make some changes and push to GitHub.
- Create a new **pull request** ([GitHub help page](https://help.github.com/en/github/collaborating-with-issues-and-pull-requests/creating-a-pull-request)).

You should see a comment by the `vercel` bot on the pull request page.

![Preview Deployment URL](imagenes/image_4233d34a.jpg)

Try clicking on the **Preview** URL inside this comment. You should see the changes you just made.

When you have a pull request open, Vercel automatically creates a **preview deployment** for that branch on every push. The preview URL will always point to the latest preview deployment.

You can share this preview URL with your collaborators and get immediate feedback.

If your preview deployment looks good, **merge it to `main`**. When you do this, Vercel automatically creates a production deployment.

### Develop, Preview, Ship

We’ve just gone through the workflow we call **DPS**: **D**evelop, **P**review, and **S**hip.

- **Develop**: We’ve written code in Next.js and used the Next.js development server running to take advantage of its hot reloading feature.
- **Preview**: We’ve pushed changes to a branch on GitHub, and Vercel created a preview deployment that’s available via a URL. We can share this preview URL with others for feedback. In addition to doing *code reviews*, you can do *deployment previews*.
- **Ship**: We’ve merged the pull request to `main` to ship to production.

We strongly recommend using this workflow when developing Next.js apps — it will help you iterate on your app faster.

45

## You've Completed Chapter 45

Next Up

46: Other Hosting Options

[Start Chapter 46](/learn/pages-router/deploying-nextjs-app-other-hosting-options)

Was this helpful?

supported.

Send