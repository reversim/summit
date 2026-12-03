# Can Your UX Be So Bad You Get Sued? Ask Domino's USA!

- Speaker: [Eynav Dagan](/wiki/speakers/eynav-dagan.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=Cz_0Dfg2KvA
- Transcript: [/transcripts/2019/38-Cz_0Dfg2KvA.md](/transcripts/2019/38-Cz_0Dfg2KvA.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [UX Design](/wiki/topics/ux-design.md), [Frontend](/wiki/topics/frontend.md), [Testing](/wiki/topics/testing.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the critical importance of web accessibility and how digital products often fail users with disabilities. The speaker demonstrates how screen readers and accessibility APIs interact with the DOM to render web pages for visually impaired users. Through practical examples covering headings, buttons, modals, and carousels, the audience learns how improper semantic markup breaks assistive technologies. Finally, the speaker emphasizes that web accessibility is not merely a technical fix, but a holistic product requirement that must be integrated early into design and development workflows.

## Key points

- [1:12](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=72s) The speaker introduces web accessibility and explains the scale of users who rely on assistive technologies.
- [2:22](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=142s) A screen reader is demonstrated to show how visually impaired users navigate websites sequentially through audio output.
- [4:28](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=268s) The underlying accessibility API and the accessibility tree are explained as the mechanism powering screen readers.
- [9:47](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=587s) The speaker illustrates how incorrect heading hierarchy and missing semantic tags disrupt screen reader navigation.
- [14:57](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=897s) Native HTML elements are compared to ARIA attributes, highlighting why native semantics provide free browser features like keyboard focus.
- [16:57](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=1017s) Focus management during dynamic interactions like opening and closing modals is shown to be essential for user orientation.
- [19:07](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=1147s) The dangers of misuse with dynamic live regions and carousels are demonstrated when they hijack user focus.
- [23:43](https://www.youtube.com/watch?v=Cz_0Dfg2KvA&t=1423s) Automated static analysis testing tools are reviewed, noting they only catch about thirty percent of accessibility issues.

## Takeaways

- Prioritize native HTML semantic tags over ARIA roles whenever possible to get built-in keyboard navigation and browser support for free.
- Ensure proper focus management when building dynamic components like modals so assistive technology users do not lose their place.
- Treat web accessibility as a product and design requirement rather than a post-development technical patch to save time and prevent rework.

## Questions this talk answers

- How do screen readers interact with web pages behind the scenes?
- When should I use ARIA attributes instead of native HTML tags?
- Why do automated accessibility testing tools miss most user experience issues?

## Technologies

HTML, Chrome, Lighthouse

## Tags

accessibility, aria, frontend development, html semantics, screen readers, testing, ux
