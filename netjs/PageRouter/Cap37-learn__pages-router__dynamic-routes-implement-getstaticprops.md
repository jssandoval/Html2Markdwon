# Pages Router: Implement getStaticProps | Next.js

> **URL original:** https://nextjs.org/learn/pages-router/dynamic-routes-implement-getstaticprops  
> **Modo:** json  
> **Idioma:** EN (original)

---

32

Chapter 32

# Implement getStaticProps

We need to fetch necessary data to render the post with the given `id`.

To do so, open `lib/posts.js` again and add the following `getPostData` function at the bottom. It will return the post data based on `id`:

```
export function getPostData(id) {
  const fullPath = path.join(postsDirectory, `${id}.md`);
  const fileContents = fs.readFileSync(fullPath, 'utf8');

  // Use gray-matter to parse the post metadata section
  const matterResult = matter(fileContents);

  // Combine the data with the id
  return {
    id,
    ...matterResult.data,
  };
}
```

Then, open `pages/posts/[id].js` and replace this line:

```
import { getAllPostIds } from '../../lib/posts';
```

with the following code:

```
import { getAllPostIds, getPostData } from '../../lib/posts';

export async function getStaticProps({ params }) {
  const postData = getPostData(params.id);
  return {
    props: {
      postData,
    },
  };
}
```

The post page is now using the `getPostData` function in `getStaticProps` to get the post data and return it as props.

Now, let's update the `Post` component to use `postData`. In `pages/posts/[id].js` replace the exported `Post` component with the following code:

```
export default function Post({ postData }) {
  return (
    <Layout>
      {postData.title}
      <br />
      {postData.id}
      <br />
      {postData.date}
    </Layout>
  );
}
```

That’s it! Try visiting these pages:

- <http://localhost:3000/posts/ssg-ssr>
- <http://localhost:3000/posts/pre-rendering>

You should be able to see the blog data for each page:

![Blog Data](imagenes/image_d7e24dc2.jpg)

Great! We’ve successfully generated [dynamic routes](/docs/routing/dynamic-routes).

### Something Wrong?

If you come across an error, make sure your files have the correct code:

- `pages/posts/[id].js` should [look like this](https://github.com/vercel/next-learn/blob/main/basics/dynamic-routes-step-1/pages/posts/%5Bid%5D.js).
- `lib/posts.js` should [look like this](https://github.com/vercel/next-learn/blob/main/basics/dynamic-routes-step-1/lib/posts.js).
- (If it’s still not working) The remaining code should [look like this](https://github.com/vercel/next-learn/tree/main/basics/dynamic-routes-step-1).

If you’re still stuck, feel free to ask the community on [GitHub Discussions](https://github.com/vercel/next.js/discussions). It’d be helpful if you could push your code to GitHub and link to it so others can take a look.

### Summary

Again, here’s the graphical summary of what we’ve done:

![How to Statically Generate Pages with Dynamic Routes](imagenes/image_7f1ce55f.jpg)

We still haven’t displayed the blog **markdown content**. Let’s do this next.

32

## You've Completed Chapter 32

Next Up

33: Render Markdown

[Start Chapter 33](/learn/pages-router/dynamic-routes-render-markdown)

Was this helpful?

supported.

Send