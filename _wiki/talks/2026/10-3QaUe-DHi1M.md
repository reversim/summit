# Would You Let an LLM Close a Highway? Evaluating GenAI Road Closures at Waze

- Speaker: [Lital Goldhaber Hana](/wiki/speakers/lital-goldhaber-hana.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=3QaUe-DHi1M
- Transcript: [/transcripts/2026/10-3QaUe-DHi1M.md](/transcripts/2026/10-3QaUe-DHi1M.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [Machine Learning](/wiki/topics/machine-learning.md), [Data Engineering](/wiki/topics/data-engineering.md), [Testing](/wiki/topics/testing.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the challenges and solutions of using Generative AI to automatically extract road closure and traffic event data from partner feeds at Waze. Because map inaccuracies directly damage user trust, the speaker emphasizes the critical importance of rigorous evaluation when the cost of model failure is extremely high. The presentation details a three-layered evaluation architecture comprising a static golden set, production monitoring with LLM-as-a-judge metrics, and meta-evaluation to ensure system reliability. Ultimately, this robust infrastructure reduced onboarding time for new traffic data formats from days to minutes while preventing prompt overfitting.

## Key points

- [1:15](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=75s) The speaker introduces Waze's challenge of keeping maps updated in real time and the initiative to process external partner event data using Generative AI.
- [3:12](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=192s) The project targets the DATEX European standard format, which is flexible and contains critical traffic details in free-text fields that traditional coding cannot easily handle.
- [5:15](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=315s) Due to the high cost of errors, such as mistakenly closing a major highway, the primary focus is placed on building a comprehensive evaluation architecture.
- [6:10](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=370s) The evaluation suite utilizes a carefully curated static golden set of domain expert examples as a continuous integration check before any model changes.
- [9:04](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=544s) Production evaluation samples live traffic data daily, applying deterministic code-based checks alongside non-deterministic LLM-as-a-judge metrics.
- [15:56](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=956s) Meta-evaluation and human reviews are introduced to validate the judges themselves, preventing them from becoming rubber stamps and avoiding evaluation blind spots.
- [18:49](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=1129s) When underlying foundation models are deprecated, prompts and models experience coupling issues, proving that a prompt optimized for one model will not necessarily perform well on another.
- [22:44](https://www.youtube.com/watch?v=3QaUe-DHi1M&t=1364s) A hybrid model optimization approach combining static development data with dynamic production data helps iterate quickly while avoiding overfitting.

## Takeaways

- Do not fall in love with your prompt because models and business rules will inevitably change over time.
- Invest in a robust evaluation infrastructure as your true stable asset rather than treating the prompt as static code.
- Combine deterministic code checks with LLM-as-a-judge metrics and periodic human reviews to safely scale AI applications.

## Questions this talk answers

- How can you reliably evaluate LLM outputs when the cost of a hallucination or extraction error is exceptionally high?
- What is the best way to monitor model performance and detect data drift in production without relying solely on manual labeling?
- How do you prevent overfitting when iteratively optimizing prompts for generative AI data pipelines?

## Technologies

LLM

## Tags

data extraction, generative ai, llm evaluation, map services, production monitoring, prompt engineering
