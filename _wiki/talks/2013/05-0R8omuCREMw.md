# Ember.js for Large Scale Applications

- Speaker: [Oren Rubin](/wiki/speakers/oren-rubin.md)
- Event: [Reversim Summit 2013](/wiki/years/2013.md)
- Video: https://www.youtube.com/watch?v=0R8omuCREMw
- Transcript: [/transcripts/2013/05-0R8omuCREMw.md](/transcripts/2013/05-0R8omuCREMw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [JavaScript](/wiki/topics/javascript.md), [Software Engineering](/wiki/topics/software-engineering.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker provides a comprehensive introduction to Ember.js and its application in building large-scale web applications. The talk covers the core architectural components of the framework, including routers, controllers, views, and templates, while explaining how data binding simplifies UI updates. The main argument is that adhering to established MVC paradigms and leveraging the framework's built-in optimizations allows developers to construct scalable and performant applications efficiently. Ultimately, the audience learns how to structure client-side code, manage state, and handle DOM events effectively using Ember.js.

## Key points

- [0:06](https://www.youtube.com/watch?v=0R8omuCREMw&t=6s) The speaker introduces Ember.js as a client-side UI framework designed to manage modern web applications effectively.
- [2:08](https://www.youtube.com/watch?v=0R8omuCREMw&t=128s) The framework's roots in mobile development heavily influence its focus on CPU and memory optimization.
- [8:37](https://www.youtube.com/watch?v=0R8omuCREMw&t=517s) The speaker breaks down the core architecture, starting with the router that handles URL states and data loading.
- [10:37](https://www.youtube.com/watch?v=0R8omuCREMw&t=637s) Controllers manage session-specific state and business logic, while views handle UI interactions and translations back to logic.
- [16:59](https://www.youtube.com/watch?v=0R8omuCREMw&t=1019s) Using getters and setters allows the framework to track property changes automatically and update the UI accordingly.
- [24:33](https://www.youtube.com/watch?v=0R8omuCREMw&t=1473s) Computed properties cache calculated values and automatically recompute only when their dependent properties change.
- [30:45](https://www.youtube.com/watch?v=0R8omuCREMw&t=1845s) Handlebars templates support looping and conditional rendering to dynamically display data within the application.
- [51:55](https://www.youtube.com/watch?v=0R8omuCREMw&t=3115s) DOM events are easily managed through built-in action helpers and predefined event handlers on views.

## Takeaways

- Leverage data binding to maintain a single source of truth between the data model and the user interface.
- Use computed properties to optimize performance by caching values instead of recalculating them on every render.
- Separate business logic into controllers and presentation logic into views to maintain a clean application structure.

## Questions this talk answers

- How does Ember.js handle automatic UI updates without requiring a continuous dirty-checking loop?
- What is the distinct responsibility separation between controllers and views in Ember.js?
- How can computed properties improve performance when dealing with complex data arrays?

## Technologies

Ember.js, JavaScript, Handlebars, jQuery, HTML, CSS, Zepto

## Tags

data binding, ember.js, frontend architecture, javascript, mvc, performance optimization, web development
