# Who Wants to Be an AI Practitioner? The Million-Token Gameshow

- Speaker: [Rotem Pinchover](/wiki/speakers/rotem-pinchover.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=mmAnZl2ObUY
- Transcript: [/transcripts/2026/23-mmAnZl2ObUY.md](/transcripts/2026/23-mmAnZl2ObUY.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Debugging](/wiki/topics/debugging.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker hosts an interactive gameshow about real-world artificial intelligence product failures and successes, contrasting rapid prototyping with production-grade reliability. Through multiple case studies, the speaker explores common pitfalls such as missing server-side validation, lacking guardrails, and improper testing in the wild. The audience learns to critically evaluate AI implementations and appreciate that failures are a natural, educational part of the current technology revolution.

## Key points

- [0:15](https://www.youtube.com/watch?v=mmAnZl2ObUY&t=15s) The speaker introduces an interactive gameshow format to evaluate whether real-world AI projects are successful deployments or massive failures.
- [1:10](https://www.youtube.com/watch?v=mmAnZl2ObUY&t=70s) The first case study reveals that building a payment flow on the client side using AI tools left security vulnerabilities exploited by attackers.
- [2:06](https://www.youtube.com/watch?v=mmAnZl2ObUY&t=126s) The second case study highlights a municipal AI chatbot that hallucinated incorrect advice because it lacked proper guardrails.
- [3:02](https://www.youtube.com/watch?v=mmAnZl2ObUY&t=182s) The third case study shows how an automated voice agent in fast-food drive-thrus failed in the real world by accepting absurd orders.
- [3:57](https://www.youtube.com/watch?v=mmAnZl2ObUY&t=237s) The fourth case study demonstrates a successful code migration project using AI backed by a massive, robust test suite.
- [4:53](https://www.youtube.com/watch?v=mmAnZl2ObUY&t=293s) The speaker concludes that despite the unpredictability of the AI revolution, making mistakes and facing product failures is an essential part of learning and growth.

## Takeaways

- Always handle payment processing and sensitive business logic on the server side rather than relying solely on AI-generated client-side code.
- Implement strict guardrails when deploying chatbots to prevent them from generating illegal or misleading advice.
- Rely on comprehensive automated test suites before deploying AI code generation or large codebase migrations to production.
- Treat AI product failures as valuable learning experiences in a fast-evolving technological landscape.

## Questions this talk answers

- How can developers safely use AI code assistants without introducing critical security vulnerabilities?
- What kind of guardrails and testing frameworks are needed before deploying autonomous AI agents to production?
- Why do seemingly promising AI proof-of-concepts fail when exposed to real-world environments?

## Technologies

Claude, Node.js, Go

## Tags

artificial intelligence, best practices, code generation, failure analysis, production, software engineering
