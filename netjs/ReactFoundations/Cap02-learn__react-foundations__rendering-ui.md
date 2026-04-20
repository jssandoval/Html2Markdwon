# React Foundations: Rendering User Interfaces (UI) | Next.js

> **URL original:** https://nextjs.org/learn/react-foundations/rendering-ui  
> **Modo:** json  
> **Idioma:** EN (original)

---

2

Chapter 2

# Rendering User Interfaces (UI)

To understand how React works, we first need a basic understanding of how browsers interpret your code to create (or render) user interfaces (UI).

When a user visits a web page, the server returns an HTML file to the browser that may look like this:

![Two side-by-side diagrams, left showing the HTML code, and right showing the DOM tree.](imagenes/image_96e4e350.jpg)![Two side-by-side diagrams, left showing the HTML code, and right showing the DOM tree.](imagenes/image_f5a0503d.jpg)

The browser then reads the HTML and constructs the Document Object Model (DOM).

### What is the DOM?

The DOM is an object representation of the HTML elements. It acts as a bridge between your code and the user interface, and has a tree-like structure with parent and child relationships.

![Two side-by-side diagrams, left showing the DOM tree, and right showing the rendered UI.](imagenes/image_36d7152f.jpg)![Two side-by-side diagrams, left showing the DOM tree, and right showing the rendered UI.](imagenes/image_8022deb7.jpg)

You can use DOM methods and JavaScript, to listen to user events and [manipulate the DOM](https://developer.mozilla.org/docs/Learn/JavaScript/Client-side_web_APIs/Manipulating_documents) by selecting, adding, updating, and deleting specific elements in the user interface. DOM manipulation allows you to not only target specific elements, but also change their style and content.

In the next section you'll learn how to use JavaScript and DOM methods.

> **Additional Resources:**
>
> - [Introduction to the DOM](https://developer.mozilla.org/docs/Web/API/Document_Object_Model/Introduction)
> - [How to view the DOM in Google Chrome](https://developer.chrome.com/docs/devtools/dom/)
> - [How to view the DOM in Firefox](https://firefox-source-docs.mozilla.org/devtools-user/debugger/how_to/highlight_and_inspect_dom_nodes/index.html)

2

## You've Completed Chapter 2

You should now understand the fundamentals of how UI is rendered on the browser.

Next Up

3: Updating UI with Javascript

Learn how developers use JavaScript to manipulate the DOM and update the UI.

[Start Chapter 3](/learn/react-foundations/updating-ui-with-javascript)

Was this helpful?

supported.

Send