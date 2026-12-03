# Building Bit: Lessons Learned In The Trenches

- Speaker: [Gilad Shoham](/wiki/speakers/gilad-shoham.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=ZhDUEHww3t4
- Transcript: [/transcripts/2018/27-ZhDUEHww3t4.md](/transcripts/2018/27-ZhDUEHww3t4.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Open Source](/wiki/topics/open-source.md), [Frontend](/wiki/topics/frontend.md), [Software Engineering](/wiki/topics/software-engineering.md), [Developer Experience](/wiki/topics/developer-experience.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces an open-source development tool designed to help developers share and manage software components across different projects. The talk explains how the tool operates through a command-line interface and a web platform to isolate components, manage versions, and enable live component discovery. Additionally, the speaker shares insights and lessons learned from the challenges of combining an open-source strategy with a commercial business model. The audience learns about the trade-offs in feature development, ecosystem compatibility, and community management when building open-source products inside a startup.

## Key points

- [0:11](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=11s) The speaker introduces the open-source project and explains that the first part of the talk covers the tool itself, while the second part discusses the tension between open source and commercial business goals.
- [1:17](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=77s) The tool is presented as a platform for sharing components like UI elements, utility functions, or queries easily between projects, functioning similarly to a virtual monorepo.
- [2:30](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=150s) The command-line interface provides component isolation, packaging everything a component needs—such as tests, dependencies, and configurations—so it can be modified in a consuming project without complex setup.
- [3:38](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=218s) The architecture relies on a distributed system with scopes or collections to synchronize code and manage version dependencies between different projects.
- [4:50](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=290s) The web platform enables team collaboration, access control, and a rich component discovery experience with live previews and documentation.
- [8:05](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=485s) Developing a commercial product alongside an open-source core creates challenges regarding where to draw the line for commercial features versus community-driven capabilities.
- [9:05](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=545s) Maintaining open-source software requires active participation in the broader ecosystem, including contributing pull requests back to other projects and managing public versus internal issue trackers.
- [11:11](https://www.youtube.com/watch?v=ZhDUEHww3t4&t=671s) The speaker concludes that building open-source software is highly rewarding, attracts strong talent, and ultimately helps build a valuable community of contributors.

## Takeaways

- Design open-source developer tools to provide complete component isolation with all necessary dependencies and tests included.
- Carefully balance commercial features with open-source core functionality to avoid alienating the community.
- Engage with the wider software ecosystem by contributing pull requests and maintaining high code quality standards since developers will inspect your source code.

## Questions this talk answers

- How can you share small UI or utility components across different projects without setting up complex monorepos?
- What are the main architectural and business challenges when monetizing an open-source developer tool?
- How do you manage the trade-off between prioritizing feature requests from the community versus internal commercial goals?

## Technologies

Git, GitHub, JavaScript, Node.js, React, Babel, Bootstrap, Lodash, GraphQL, npm, Discord

## Tags

code sharing, components, dependency management, developer tools, open source, startup
