# Ask the Genie for More Wishes: When AI Can’t Keep Up with Real-Time Cyber Security

- Speaker: [Elai Eckhaus](/wiki/speakers/elai-eckhaus.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=YH8R9cs1aI0
- Transcript: [/transcripts/2026/34-YH8R9cs1aI0.md](/transcripts/2026/34-YH8R9cs1aI0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Security](/wiki/topics/security.md), [Architecture](/wiki/topics/architecture.md), [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the architectural challenges of building a real-time Data Loss Prevention (DLP) agent and why relying solely on large language models fails due to latency, cost, and unpredictability. The speaker proposes a novel design pattern where AI is used at build time to generate small, sandboxed Lua scripts that handle high-frequency security enforcement at runtime. The audience learns how to combine the intelligence of generative AI with the performance, determinism, and safety of traditional scripting languages. Additionally, the talk covers automated testing strategies using custom virtual machine labs and synthetic application replicas.

## Key points

- [1:13](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=73s) Data Loss Prevention software monitors and blocks sensitive company data from leaving an organization in real time.
- [3:09](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=189s) The security agent runs locally on employee laptops using the Rust programming language for high performance and low memory consumption.
- [9:17](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=557s) Directly querying a large language model for every security decision is too slow, expensive, unpredictable, and leaks private data.
- [12:06](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=726s) The proposed solution uses an AI at build time to generate lightweight Lua scripts that execute inside a sandboxed environment at runtime.
- [17:07](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=1027s) Runtime scripts are strictly limited by execution timeouts and memory caps to prevent system degradation.
- [21:01](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=1261s) This design pattern keeps runtime execution fast and deterministic while offloading complex edge cases to dynamically generated scripts.
- [23:02](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=1382s) A specialized virtual machine lab infrastructure runs automated end-to-end scenarios to test the generated scripts across multiple operating systems.
- [28:03](https://www.youtube.com/watch?v=YH8R9cs1aI0&t=1683s) When real applications cannot be provisioned in a lab, teams can record production logs and build mock replicas for testing.

## Takeaways

- Use AI at build time or deployment time rather than runtime when sub-millisecond response times are required.
- Isolate dynamically generated code inside secure sandboxes with strict resource limits for memory and CPU.
- Build automated testing labs with copy-on-write virtual machine clones to validate AI-generated logic efficiently.

## Questions this talk answers

- How can you implement real-time security enforcement without incurring the latency penalties of large language models?
- What is the best way to safely execute untrusted, AI-generated code inside a client-side desktop application?
- How can you automate testing for countless application edge cases when enterprise software cannot easily be spun up in a lab?

## Technologies

Rust, Lua, Docker, Windows, macOS, Microsoft 365, SharePoint, Gmail

## Tags

ai architecture, automated testing, design patterns, lua, rust, sandboxing, security
