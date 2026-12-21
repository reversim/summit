# Server-Side Apps: The Real Alternative to React

- Speaker: [Gil Tayar](/wiki/speakers/gil-tayar.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=Nf4cE_Zns3o
- Transcript: [/transcripts/2026/06-Nf4cE_Zns3o.md](/transcripts/2026/06-Nf4cE_Zns3o.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [Architecture](/wiki/topics/architecture.md), [JavaScript](/wiki/topics/javascript.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker challenges the industry-wide consensus that modern web applications must be built as client-side applications using frameworks like React. Drawing on personal experience with massive frontend codebases and bundle-size issues, the speaker argues that server-side applications paired with modern HTML and tools like HTMX offer a superior alternative. The audience learns how server-side rendering, browser-native features, and minimal JavaScript can dramatically simplify builds, eliminate complex state management, and improve performance.

## Key points

- [1:13](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=73s) The speaker shares a decade-long background of promoting React and client-side testing before experiencing the maintenance challenges of massive client-side applications firsthand.
- [2:09](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=129s) Large client-side applications suffer from monstrous bundle sizes and slow testing times, requiring constant optimization like lazy loading and code chunking.
- [5:00](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=300s) Server-side applications run almost all logic on the server, generating HTML directly and responding to user actions by returning updated HTML snippets instead of JSON.
- [7:47](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=467s) A classic ToDo application can be built entirely on the server using Node.js without downloading megabytes of JavaScript to the browser.
- [9:54](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=594s) URL query parameters and standard links handle UI filtering naturally on the server, eliminating the need for client-side routing libraries.
- [13:47](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=827s) Libraries like HTMX enable partial updates and high interactivity similar to React without requiring complex client-side state management.
- [23:32](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=1412s) Server-side apps scale better with AI-generated feature explosion because new features do not increase the client bundle size or degrade Lighthouse performance scores.
- [25:23](https://www.youtube.com/watch?v=Nf4cE_Zns3o&t=1523s) Developing server-side apps removes complex build configurations and transpilation steps while allowing developers to choose backend languages beyond JavaScript.

## Takeaways

- Consider server-side applications as a viable, simpler alternative to heavy client-side frameworks for most standard web applications.
- Leverage powerful modern browser features like native dialog tags and view transitions instead of relying on JavaScript libraries.
- Use tools like HTMX to achieve smooth, partial-page updates without maintaining a complex client-side state.

## Questions this talk answers

- How can I build highly interactive web applications without managing a complex client-side state?
- What are the performance and maintenance benefits of shifting UI rendering logic from the browser to the server?
- How do tools like HTMX enable partial page updates using standard HTML attributes?

## Technologies

React, Vue, Angular, Qwik, Svelte, Node.js, HTMX, TypeScript, Rust, Bootstrap

## Tags

architecture, frontend, javascript, performance, server-side rendering, web development
