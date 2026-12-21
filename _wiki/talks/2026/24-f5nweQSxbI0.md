# How to Navigate T-Rex-Sized Codebases

- Speaker: [Omri Bar-Zik](/wiki/speakers/omri-bar-zik.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=f5nweQSxbI0
- Transcript: [/transcripts/2026/24-f5nweQSxbI0.md](/transcripts/2026/24-f5nweQSxbI0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Developer Experience](/wiki/topics/developer-experience.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Frontend](/wiki/topics/frontend.md), [Software Engineering](/wiki/topics/software-engineering.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores techniques for navigating massive codebases efficiently using AI coding agents, using the Chromium codebase and the Chrome dinosaur game as a case study. The main argument is that while AI agents are powerful at exploring unfamiliar code, they can quickly burn through tokens and fail without proper tooling and guidance. The audience learns how to integrate tools like ripgrep, code indexing systems, Language Server Protocols, and specialized multi-agent validation loops to optimize token consumption and task accuracy.

## Key points

- [3:02](https://www.youtube.com/watch?v=f5nweQSxbI0&t=182s) Developers frequently need to dive into unfamiliar codebases, whether working across company infrastructure, debugging third-party libraries, or revisiting legacy code.
- [4:57](https://www.youtube.com/watch?v=f5nweQSxbI0&t=297s) Chromium serves as an extreme example of a massive codebase, containing 185 million lines of code and requiring substantial disk space and compilation time.
- [6:51](https://www.youtube.com/watch?v=f5nweQSxbI0&t=411s) The speaker sets three challenges for the AI agent: adding a hat to the dinosaur game, embedding the game inside Chrome DevTools, and enabling the browser to play the game autonomously.
- [8:48](https://www.youtube.com/watch?v=f5nweQSxbI0&t=528s) Using standard grep for code search in large projects is inefficient, but integrating specialized search tools like ripgrep and fuzzy search utilities significantly reduces token consumption.
- [14:36](https://www.youtube.com/watch?v=f5nweQSxbI0&t=876s) As human review becomes a bottleneck for multiple AI agents, introducing automated validation steps and AI judges helps scale code evaluation effectively.
- [16:34](https://www.youtube.com/watch?v=f5nweQSxbI0&t=994s) Pre-indexing a large project with semantic mapping tools gives the AI agent a holistic understanding of the codebase and further reduces token usage.
- [17:41](https://www.youtube.com/watch?v=f5nweQSxbI0&t=1061s) Exposing a decision model as a JavaScript API through browser modules allows complex integrations like letting the browser play the dinosaur game in real time.
- [22:40](https://www.youtube.com/watch?v=f5nweQSxbI0&t=1360s) Leveraging Language Server Protocol servers helps AI agents query code definitions and relationships across multiple programming languages efficiently.

## Takeaways

- Equip AI coding agents with optimized search utilities like ripgrep and fuzzy search to drastically cut down token consumption.
- Pre-index large codebases using semantic mapping tools to give agents a better holistic understanding of the project structure.
- Implement automated validation loops and AI-based judges to scale code reviews when working with multiple AI agents.
- Utilize Language Server Protocol integration to help agents accurately query code definitions, references, and documentation.

## Questions this talk answers

- How can I prevent AI coding agents from exhausting my token limits when exploring large codebases?
- What tools can I use to give an AI agent a semantic map of a massive project before it starts coding?
- How do I set up automated validation and judging loops for AI-generated code tasks?

## Technologies

TypeScript, React, Storybook, Rust, C++, JavaScript

## Tags

ai coding assistants, chromium, codebase navigation, developer tools, refactoring, token optimization
