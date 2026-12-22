# TrialFinder: From Personal Loss to a Search Engine for Hope

- Speaker: [Daniel Korn](/wiki/speakers/daniel-korn.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=VSs2o6zAGYs
- Transcript: [/transcripts/2026/32-VSs2o6zAGYs.md](/transcripts/2026/32-VSs2o6zAGYs.md)
- Language: Hebrew · Type: talk · Level: general
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [Machine Learning](/wiki/topics/machine-learning.md), [Security](/wiki/topics/security.md), [Product Management](/wiki/topics/product-management.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares how personal loss led to the creation of a free search engine designed to help patients find clinical trials easily. Facing a complex medical landscape and lack of awareness, the speaker built a tool that leverages modern technology to parse medical summaries and match patients with relevant trials. The talk highlights the power of modern developers acting as product builders to solve real-world problems and bring hope to patients. The audience learns how to design privacy-first applications utilizing AI and simple search interfaces for high-impact social causes.

## Key points

- [1:10](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=70s) The speaker shares a personal story about their father's lung cancer diagnosis, which introduced them to the world of clinical trials.
- [5:49](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=349s) Faced with multiple requests for help from friends and acquaintances, the speaker decided to build a tool called TrialFinder during late-night coding sessions.
- [9:30](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=570s) The core principles of TrialFinder were established: it must be self-serve, permanently free for patients, and adhere strictly to privacy-by-design principles.
- [11:30](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=690s) The architecture relies primarily on official medical databases like clinicaltrials.gov, combined with a simple free-text search and smart filtering.
- [13:24](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=804s) To bypass complex medical jargon, users can upload medical documents, which are scrubbed locally in the browser for personally identifiable information before being sent to an AI model.
- [18:11](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=1091s) The platform generates tailored summaries and actionable checklists that help patients prepare for conversations with their doctors or contact research teams directly.
- [20:04](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=1204s) After launching an early, imperfect version of the site, traffic surged rapidly, resulting in thousands of searches and direct inquiries to clinical research teams.
- [25:07](https://www.youtube.com/watch?v=VSs2o6zAGYs&t=1507s) Future goals include shifting from a reactive search model to a proactive system integrated with hospitals and health organizations to bring trials directly to patients.

## Takeaways

- Build and release products early even if they are not fully polished, as perfectionism can delay valuable impact.
- Prioritize strict data privacy and local preprocessing when handling sensitive user data like medical records.
- Leverage modern AI language models to translate complex technical or medical jargon into simple, actionable language for non-experts.

## Questions this talk answers

- How can you build an application that processes sensitive medical data while maintaining strict user privacy?
- How do you design a simple search and matching system over unstructured external databases?
- What is the best way to leverage AI models like large language models to simplify complex domain-specific jargon for end users?

## Technologies

Claude, Gemini

## Tags

ai applications, healthtech, privacy by design, product management, social impact, software engineering
