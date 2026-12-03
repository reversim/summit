# Master the Art of the AST (and Take Control of Your JS!)

- Speaker: [Yonatan Mevorach](/wiki/speakers/yonatan-mevorach.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=4TeRRxxAhUI
- Transcript: [/transcripts/2018/18-4TeRRxxAhUI.md](/transcripts/2018/18-4TeRRxxAhUI.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Technical Debt](/wiki/topics/technical-debt.md), [Software Engineering](/wiki/topics/software-engineering.md), [Developer Experience](/wiki/topics/developer-experience.md), [Productivity](/wiki/topics/productivity.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the concept of Abstract Syntax Trees (ASTs) and how understanding them empowers JavaScript developers to take control of their tools. By looking at how parsers, linters, transpilers, and codemods work under the hood, developers can write custom rules and automate large-scale refactoring. The talk demonstrates practical applications using popular ecosystem tools to extend functionality and solve complex code maintenance problems. Ultimately, learning about ASTs transforms frustrating tool limitations into opportunities for custom extensions.

## Key points

- [1:11](https://www.youtube.com/watch?v=4TeRRxxAhUI&t=71s) Learning the concept of Abstract Syntax Trees in JavaScript empowers developers to solve tool limitations and extend their development environment.
- [3:27](https://www.youtube.com/watch?v=4TeRRxxAhUI&t=207s) An AST represents source code as a tree data structure, a standard first step in the compilation process for many programming languages.
- [6:46](https://www.youtube.com/watch?v=4TeRRxxAhUI&t=406s) Online playgrounds like AST Explorer allow developers to visualize code structure interactively without memorizing node types.
- [7:58](https://www.youtube.com/watch?v=4TeRRxxAhUI&t=478s) Code traversal patterns allow tools to walk the AST and automatically visit specific node types without manual tree navigation.
- [10:04](https://www.youtube.com/watch?v=4TeRRxxAhUI&t=604s) Developers can extend linters by writing custom rules that target specific AST node types to catch unwanted coding patterns.
- [14:33](https://www.youtube.com/watch?v=4TeRRxxAhUI&t=873s) Transpilers like Babel use plugin architectures built on ASTs to transform modern syntax into backward-compatible code.
- [16:56](https://www.youtube.com/watch?v=4TeRRxxAhUI&t=1016s) Codemod tools enable automated, large-scale code refactoring across massive codebases by manipulating AST nodes directly.

## Takeaways

- Use online AST explorer tools to inspect and understand the tree structure of any JavaScript snippet on the fly.
- Leverage visitor patterns in existing ecosystem tools to write custom linter rules and automate repetitive refactoring tasks.
- Exercise caution when applying automated codemods to ensure semantic meaning and scope behavior are preserved correctly.

## Questions this talk answers

- How can I write a custom ESLint rule to enforce specific coding conventions?
- What is the difference between parsing, traversing, and generating code using an AST?
- How do codemod tools safely refactor large JavaScript codebases without breaking semantics?

## Technologies

JavaScript, ESLint, Babel, JS Code Shift

## Tags

ast, code quality, developer tools, javascript, refactoring, static analysis
