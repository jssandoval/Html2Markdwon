# SEO: Custom Reporting | Next.js

> **URL original:** https://nextjs.org/learn/seo/custom-reporting  
> **Modo:** json  
> **Idioma:** EN (original)

---

31

Chapter 31

# Custom Reporting

It is also possible to use the built-in relayer Next.js Speed Insights uses and send the data to your own service or push them to Google Analytics.

Let's look at how we might add that now. We can add it to the demo app we have been optimizing.

We will use a `console.log` to look at the metrics in real time.

To do this we can leverage the `reportWebVitals` function provided by Next.js

**Note:** This is NOT necessary if you’ve just finished the previous
lessons.

```
npx create-next-app@latest nextjs-lighthouse --use-npm --example "https://github.com/vercel/next-learn/tree/main/seo"
```

Open `pages/\_app.js` and export the following function:

```
export function reportWebVitals(metric) {
  console.log(metric);
}
```

Then build and start your application:

```
npm run build && npm run start
```

If you open up Chrome, you will see the metrics inside the DevTools console. You will also notice that **FID** will only trigger once you
interact with the page.

### Further Reading

- Next.js: [Analytics](/docs/app/guides/analytics)

31

## You've Completed Chapter 31

Next Up

32: Other Tools

[Start Chapter 32](/learn/seo/other-tools)

Was this helpful?

supported.

Send