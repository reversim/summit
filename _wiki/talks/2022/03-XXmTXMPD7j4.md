# SourceCodeAI - NOT yet another NLP

- Speaker: [Ori Abramovsky](/wiki/speakers/ori-abramovsky.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=XXmTXMPD7j4
- Transcript: [/transcripts/2022/03-XXmTXMPD7j4.md](/transcripts/2022/03-XXmTXMPD7j4.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Software Engineering](/wiki/topics/software-engineering.md), [Algorithms](/wiki/topics/algorithms.md), [Security](/wiki/topics/security.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the unique challenges and applications of using machine learning for source code analysis, often referred to as source code AI. The speaker explains why source code AI is fundamentally different from standard natural language processing due to complexities like multi-language support, sparse context, and program state. To overcome these hurdles, the speaker recommends a proactive, multi-step pipeline that combines custom preprocessing such as lexers and abstract syntax trees with standard modeling techniques. Ultimately, developers learn how to break down complex code analysis problems into manageable layers to build efficient AI tools.

## Key points

- [1:16](https://www.youtube.com/watch?v=XXmTXMPD7j4&t=76s) Source code AI applies machine learning models to source code for applications like defect detection and code summarization.
- [5:29](https://www.youtube.com/watch?v=XXmTXMPD7j4&t=329s) Multi-language support is a major challenge because projects often use numerous programming languages with vastly different syntax and semantics.
- [8:33](https://www.youtube.com/watch?v=XXmTXMPD7j4&t=513s) Context sparsity in object-oriented and large codebases makes it difficult to gather all relevant pieces of code needed for accurate predictions.
- [10:35](https://www.youtube.com/watch?v=XXmTXMPD7j4&t=635s) Program state and execution flow heavily influence code behavior, adding another layer of complexity compared to traditional NLP tasks.
- [13:59](https://www.youtube.com/watch?v=XXmTXMPD7j4&t=839s) Lexers and tokenizers can be used to extract semantic tokens and make models more language-agnostic.
- [15:11](https://www.youtube.com/watch?v=XXmTXMPD7j4&t=911s) Abstract syntax trees provide a structural, graphical representation of code that simplifies context gathering and logical analysis.
- [19:32](https://www.youtube.com/watch?v=XXmTXMPD7j4&t=1172s) Complex code security problems can be simplified by reversing the approach, starting from individual tokens and examining their surrounding context.

## Takeaways

- Treat source code AI differently from standard NLP by accounting for multi-language syntax and program state.
- Invest in robust preprocessing steps like lexers and abstract syntax trees to handle complex code structures before passing data to models.
- Simplify difficult detection tasks by breaking them down layer by layer, starting with token-level heuristics.

## Questions this talk answers

- Why can we not simply apply standard NLP models and datasets directly to source code analysis?
- How can abstract syntax trees help machine learning models better understand programming logic?
- What is the best strategy for handling multi-language support when building a code analysis tool?

## Technologies

Python, JavaScript, Java, C#, Go, Groovy, GitHub Copilot, CodeBert, T-ter

## Tags

ast, machine learning, nlp, parsers, security, source code ai
