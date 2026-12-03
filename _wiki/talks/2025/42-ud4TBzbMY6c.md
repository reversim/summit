# How We Handed the Keys to Marketing - Building a Self-Serve Marketing Stack

- Speaker: [Yonatan Bergman](/wiki/speakers/yonatan-bergman.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=ud4TBzbMY6c
- Transcript: [/transcripts/2025/42-ud4TBzbMY6c.md](/transcripts/2025/42-ud4TBzbMY6c.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [DevOps](/wiki/topics/devops.md), [Developer Experience](/wiki/topics/developer-experience.md), [JavaScript](/wiki/topics/javascript.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how their engineering team built a self-serve marketing stack to stop acting as babysitters for the company's marketing website. By combining a static framework, a headless CMS, and a visual editor, they empowered the marketing team to independently create and edit pages without sacrificing brand standards or performance. The talk highlights architectural decisions, scaffolding tools, and visual regression testing that keep developers out of the loop for routine content changes. Ultimately, this approach freed up engineering time while giving marketing full creative control.

## Key points

- [2:07](https://www.youtube.com/watch?v=ud4TBzbMY6c&t=127s) The engineering team took responsibility for the marketing website to ensure high performance and strict brand standards.
- [5:12](https://www.youtube.com/watch?v=ud4TBzbMY6c&t=312s) The website is built using Next.js and deployed on Vercel, leveraging static compilation for optimal speed.
- [7:18](https://www.youtube.com/watch?v=ud4TBzbMY6c&t=438s) A headless CMS is introduced to manage content models and allow editors to handle the content lifecycle.
- [9:32](https://www.youtube.com/watch?v=ud4TBzbMY6c&t=572s) Pages are modeled as an array of modular blocks, with each block containing customizable properties and components.
- [11:48](https://www.youtube.com/watch?v=ud4TBzbMY6c&t=708s) A visual editor allows the marketing team to click on elements in the live page and edit content directly.
- [17:13](https://www.youtube.com/watch?v=ud4TBzbMY6c&t=1033s) A scaffolding tool automates the boilerplate generation of new website blocks for engineers.
- [21:22](https://www.youtube.com/watch?v=ud4TBzbMY6c&t=1282s) Storybook and Chromatic are integrated into the CI pipeline to catch visual regressions automatically.

## Takeaways

- Separate content management from code by using a headless CMS combined with a visual editor.
- Model your website pages as a collection of reusable, modular blocks rather than monolithic templates.
- Use automated scaffolding tools like Plop to reduce repetitive boilerplate when creating new components.
- Implement visual regression testing in your CI pipeline to prevent UI breaks when components change.

## Questions this talk answers

- How can you give non-technical marketing teams the ability to edit a production website without risking code stability?
- What is the best architectural approach for structuring pages in a headless CMS using modular blocks?
- How do you automate visual regression testing and component scaffolding in a modern frontend stack?

## Technologies

Next.js, Vercel, React, GitHub, Storybook

## Tags

automation, cms, developer experience, frontend, next.js, visual regression testing
