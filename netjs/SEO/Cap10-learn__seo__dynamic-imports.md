# SEO: Dynamic Imports | Next.js

> **URL original:** https://nextjs.org/learn/seo/dynamic-imports  
> **Modo:** json  
> **Idioma:** EN (original)

---

25

Chapter 25

# Dynamic Imports

In this lesson, we will reduce the amount of JavaScript loaded during initial page load from third-party libraries.

Next.js supports ES2020 [dynamic `import()`](/docs/app/guides/lazy-loading) for JavaScript. With it, you can import JavaScript modules dynamically and work with them. They also work with server-side rendering (SSR).

Think of dynamic imports as another way to split your code into manageable chunks.

Open the `pages/index.js` file and remove these two imports at the beginning of the file as we are going to dynamically import them further down the file.

```
import Fuse from 'fuse.js';
import { now } from 'lodash-es';
```

For now we also want to remove:

```
const fuse = new Fuse(countries, {
  keys: ['name'],
  threshold: 0.3,
});
```

Now that we have removed this code, let's set up the search input to use the dynamically imported libraries.

We can replace the input with the following code:

```
<input
  type="text"
  placeholder="Country search..."
  className={styles.input}
  onChange={async (e) => {
    const { value } = e.currentTarget;
    // Dynamically load libraries
    const Fuse = (await import('fuse.js')).default;
    const { now } = await import('lodash-es');

    const fuse = new Fuse(countries, {
      keys: ['name'],
      threshold: 0.3,
    });

    const searchResult = fuse.search(value).map((result) => result.item);

    const updatedResults = searchResult.length ? searchResult : countries;
    setResults(updatedResults);

    // Fake analytics hit
    console.info({
      searchedAt: now(),
    });
  }}
/>
```

By using Dynamic Imports, this fixes the "Remove unused JavaScript" issue on page load. This also improves our Time to Interactive (TTI), which helps improve [First Input Delay (FID)](/learn/seo/fid).

Let's run another Lighthouse Report in Chrome DevTools to view our progress.

### Further Reading

- Next.js: [Dynamic Imports Documentation](/docs/app/guides/lazy-loading#loading-external-libraries)

25

## You've Completed Chapter 25

Next Up

26: Dynamic Imports for Components

[Start Chapter 26](/learn/seo/dynamic-import-components)

Was this helpful?

supported.

Send