# Deeper Than Abstractions (Let’s Dive into Source Code!!)

- Speaker: [Netta Bondy](/wiki/speakers/netta-bondy.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=UXhsOoma4ss
- Transcript: [/transcripts/2018/14-UXhsOoma4ss.md](/transcripts/2018/14-UXhsOoma4ss.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [Software Engineering](/wiki/topics/software-engineering.md), [Functional Programming](/wiki/topics/functional-programming.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the inner workings of popular frontend frameworks by diving directly into their source code to understand abstractions like React's lifecycle methods and Angular's event emitters. The talk contrasts React's custom-built fiber reconciliation architecture with Angular's heavy reliance on reactive programming principles via RxJS. Ultimately, the speaker encourages developers to overcome intimidation and explore source code to build accurate mental models of their tools.

## Key points

- [1:13](https://www.youtube.com/watch?v=UXhsOoma4ss&t=73s) The speaker explains the motivation for reading source code: not just to learn cool tricks, but to truly understand what development tools do behind the scenes.
- [3:25](https://www.youtube.com/watch?v=UXhsOoma4ss&t=205s) React lifecycle methods allow developers to define what happens during component updates, while React's internal fiber algorithm decides precisely when changes happen.
- [6:44](https://www.youtube.com/watch?v=UXhsOoma4ss&t=404s) Calling setState in a parent component triggers a complex chain of internal functions starting with enqueueSetState, which maps components to fiber nodes.
- [11:29](https://www.youtube.com/watch?v=UXhsOoma4ss&t=689s) React builds a parallel 'work-in-progress' tree using nested loops to process state updates asynchronously before committing changes to the DOM.
- [17:03](https://www.youtube.com/watch?v=UXhsOoma4ss&t=1023s) Framework source code can initially look intimidating and complex because framework authors must handle heavy imperative logic so developers can enjoy clean declarative APIs.
- [18:06](https://www.youtube.com/watch?v=UXhsOoma4ss&t=1086s) Unlike React which implements much of its own internal stack, Angular delegates significant behavior to RxJS, making its internal codebase deeply reactive.
- [21:26](https://www.youtube.com/watch?v=UXhsOoma4ss&t=1286s) Angular's EventEmitter is essentially a thin syntactic wrapper around an RxJS Subject, utilizing component output decorators to automatically handle subscriptions.

## Takeaways

- Overcome the initial intimidation of reading open-source codebases to build a more accurate mental model of your tools.
- Recognize that clean declarative APIs in modern frameworks often rely on complex imperative code underneath.
- Explore source code repositories directly on GitHub to find definitive answers to complex architectural questions.

## Questions this talk answers

- What actually happens under the hood when setState is called in React?
- How do Angular components communicate with their parents using EventEmitters and RxJS?
- Why do framework source codes often appear complex and imperative despite offering declarative APIs?

## Technologies

React, Angular, RxJS, JavaScript, TypeScript, Git

## Tags

angular, framework internals, frontend, react, rx.js, source code
