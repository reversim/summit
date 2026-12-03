# Losing your Components' Head

- Speaker: [Gil Fink](/wiki/speakers/gil-fink.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=V2W_D2s_0bw
- Transcript: [/transcripts/2024/19-V2W_D2s_0bw.md](/transcripts/2024/19-V2W_D2s_0bw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [UX Design](/wiki/topics/ux-design.md), [Architecture](/wiki/topics/architecture.md), [Technical Debt](/wiki/topics/technical-debt.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the challenge of frequent UI redesigns in frontend development and how they lead to wasted effort. To solve this, the speaker advocates for applying the separation of concerns principle by building unstyled, headless components. The audience learns how to decouple component behavior from presentation using React context and composition. Ultimately, this approach makes applications much more adaptable to future design changes and brand updates.

## Key points

- [1:02](https://www.youtube.com/watch?v=V2W_D2s_0bw&t=62s) Developers often spend significant time building polished UI components like dropdowns that end up needing a complete rewrite due to rebranding.
- [8:26](https://www.youtube.com/watch?v=V2W_D2s_0bw&t=506s) The core solution to the problem of frequent UI rewrites is applying separation of concerns, a principle sometimes neglected in frontend development.
- [19:42](https://www.youtube.com/watch?v=V2W_D2s_0bw&t=1182s) The speaker uses a tabs component example to analyze the underlying behaviors and sub-components needed before writing any code.
- [19:42](https://www.youtube.com/watch?v=V2W_D2s_0bw&t=1182s) By using React context, all component behavior and state management can be extracted away from the visual representation.
- [19:42](https://www.youtube.com/watch?v=V2W_D2s_0bw&t=1182s) Once behavior is decoupled, applying a completely new design or layout variation becomes a matter of swapping styles rather than rewriting logic.
- [19:42](https://www.youtube.com/watch?v=V2W_D2s_0bw&t=1182s) Developers do not necessarily need to build headless component libraries from scratch, as robust open-source options already exist.

## Takeaways

- Separate component logic and behavior from visual styling using the headless component pattern.
- Utilize React context and composition to manage component state cleanly across sub-components.
- Adopt existing headless component libraries or patterns to easily handle future UI redesigns and rebranding.

## Questions this talk answers

- How can I prevent throwing away my UI code every time a redesign happens?
- What is a headless component and how do I implement one in React?
- When should I build my own unstyled component library versus using an existing one?

## Technologies

React, Backbone.js, Qwik

## Tags

architecture, components, design systems, frontend, react, refactoring, ui design
