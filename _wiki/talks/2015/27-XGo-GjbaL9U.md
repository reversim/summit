# Isomorphic Javascript - The Next Big Thing in Web Development

- Speaker: [Elad Levy](/wiki/speakers/elad-levy.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=XGo-GjbaL9U
- Transcript: [/transcripts/2015/27-XGo-GjbaL9U.md](/transcripts/2015/27-XGo-GjbaL9U.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [JavaScript](/wiki/topics/javascript.md), [Architecture](/wiki/topics/architecture.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares the journey of adopting isomorphic JavaScript applications to solve performance and SEO challenges in web development. Initially building a single-page application that suffered from slow initial load times and poor search engine indexing, the team transitioned through partial server-side rendering to a fully isomorphic architecture. The audience learns about the trade-offs, architecture patterns, and practical lessons involved in running the same JavaScript code on both the client and server.

## Key points

- [1:20](https://www.youtube.com/watch?v=XGo-GjbaL9U&t=80s) The speaker reviews the evolution of web development from simple 1990s server-rendered web pages to modern client-side single-page applications.
- [3:28](https://www.youtube.com/watch?v=XGo-GjbaL9U&t=208s) Single-page applications offer fast in-app navigation and shift all rendering logic to the client, but suffer from slow initial load times and lack of SEO.
- [9:35](https://www.youtube.com/watch?v=XGo-GjbaL9U&t=575s) To fix SEO and social sharing limitations, the team experimented with Node.js for server-side rendering, which introduced code duplication and maintenance challenges.
- [13:53](https://www.youtube.com/watch?v=XGo-GjbaL9U&t=833s) Discovering isomorphic architecture allowed the team to execute the same application logic on both the client and the server.
- [17:07](https://www.youtube.com/watch?v=XGo-GjbaL9U&t=1027s) Achieving isomorphism requires abstracting environment-specific behaviors like routing and view rendering so they work identically on Node.js and in the browser.
- [24:41](https://www.youtube.com/watch?v=XGo-GjbaL9U&t=1481s) Running isomorphic apps introduces environment-specific gotchas such as managing memory leaks on the server and preventing state leakage between requests.

## Takeaways

- Adopt isomorphic rendering to combine the fast initial page loads and SEO benefits of server-side rendering with the smooth navigation of single-page applications.
- Use abstractions for views and routing to safely share core business logic between the browser and Node.js.
- Be cautious of state leakage and memory leaks on the server when executing shared code across multiple requests.

## Questions this talk answers

- What are the main drawbacks of traditional single-page applications regarding SEO and initial load times?
- How does isomorphic JavaScript bridge the gap between server-side rendering and client-side interactivity?
- What architectural patterns and abstractions are required to run the same UI components on both Node.js and the browser?

## Technologies

JavaScript, Node.js, Backbone.js, Handlebars, jQuery, Express, React, Ember.js, Meteor

## Tags

architecture, isomorphic javascript, seo, server side rendering, single page apps, web performance
