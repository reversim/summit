# Who Bumped My Car? Multimodal Agentic AI for Edge Case Mining in Massive Datasets

- Speaker: [Shira Navot](/wiki/speakers/shira-navot.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=Ltf7OH-01kA
- Transcript: [/transcripts/2025/17-Ltf7OH-01kA.md](/transcripts/2025/17-Ltf7OH-01kA.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Generative AI](/wiki/topics/generative-ai.md), [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how to handle edge cases in massive computer vision datasets by building a multimodal agentic AI system. When production models fail to detect subtle car damages like minor scratches, manual searching becomes unscalable. To solve this, the speaker's team developed an agentic workflow that translates text prompts into SQL queries, extracts specific car parts from high-resolution images, and uses multimodal LLMs combined with historical RAG data to mine rare failure cases. This automated approach reduces the time needed to gather edge case data from weeks to seconds, enabling effective fine-tuning and significantly improving production model performance.

## Key points

- [1:03](https://www.youtube.com/watch?v=Ltf7OH-01kA&t=63s) Low-confidence predictions and missed vehicle damages lead to systematic blindness when dealing with petabyte-scale image datasets.
- [2:12](https://www.youtube.com/watch?v=Ltf7OH-01kA&t=132s) The company operates vehicle scanning arches that process millions of cars monthly, capturing massive amounts of multi-modal historical data.
- [6:24](https://www.youtube.com/watch?v=Ltf7OH-01kA&t=384s) The speaker introduces an agentic system architecture orchestrated via MCP to autonomously mine rare edge cases from massive datasets.
- [7:27](https://www.youtube.com/watch?v=Ltf7OH-01kA&t=447s) The pipeline utilizes SQL generation, S3 image retrieval, part extraction, and multimodal LLMs, supplemented by a RAG mechanism using historical vehicle data.
- [11:36](https://www.youtube.com/watch?v=Ltf7OH-01kA&t=696s) An ensemble approach combining multiple expert models and confidence-based hierarchy ensures higher reliability despite the lack of fine-tuning on the LLM itself.
- [18:51](https://www.youtube.com/watch?v=Ltf7OH-01kA&t=1131s) Fine-tuning production detectors with the mined edge cases successfully reduced the false negative rate and increased recall significantly.
- [21:56](https://www.youtube.com/watch?v=Ltf7OH-01kA&t=1316s) Future iterations aim to shift the system from a reactive workflow triggered by customer complaints to a proactive agentic discovery loop.

## Takeaways

- Identify and target long-tail edge cases in your datasets, as they have a disproportionate impact on production performance.
- Leverage existing metadata and historical context using RAG-like patterns to boost the confidence and accuracy of vision models.
- Design agentic workflows that can autonomously orchestrate multiple specialized tools instead of relying on rigid, hardcoded pipelines.

## Questions this talk answers

- How can you efficiently mine edge cases from petabyte-scale image datasets without manual labeling?
- How do you integrate historical metadata and RAG into a vision-based agentic pipeline?
- What are the trade-offs between using heavy multimodal LLMs in real-time production versus dedicated smaller detectors?

## Technologies

SQL, S3, LLM

## Tags

agentic ai, computer vision, data mining, fine-tuning, machine learning, multimodal ai, rag
