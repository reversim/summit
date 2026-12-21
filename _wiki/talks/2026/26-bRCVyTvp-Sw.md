# Context Diet

- Speaker: [Guy Wiener](/wiki/speakers/guy-wiener.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=bRCVyTvp-Sw
- Transcript: [/transcripts/2026/26-bRCVyTvp-Sw.md](/transcripts/2026/26-bRCVyTvp-Sw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Data Science](/wiki/topics/data-science.md), [Testing](/wiki/topics/testing.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the myth that large context windows in language models eliminate the need to worry about input size, demonstrating through experiments that model performance actually degrades when flooded with too much data. The talk categorizes common language model tasks into mapping, summarization, and clustering, explaining the specific failure modes for each as context grows. To combat performance degradation and hallucinations, the speaker presents practical mitigation techniques including diverse sampling, canonical evaluation sets, consistency metrics, and divide-and-conquer workflows. Ultimately, developers learn how to implement a context diet to keep large language model outputs accurate and reliable even when handling hundreds or thousands of items.

## Key points

- [1:13](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=73s) The effective context window of a language model is smaller than its maximum advertised limit, and filling it with diverse items causes performance to degrade.
- [3:08](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=188s) Building an academic search engine feature that generates dynamic filters from hundreds of papers revealed that models start hallucinating and producing useless categories as input size scales up.
- [7:19](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=439s) Language model workflows can be categorized into three design patterns: mapping (straightforward extraction per item), summarization (compressing all values into one output), and clustering (grouping and organizing items intelligently).
- [10:29](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=629s) To evaluate summarization tasks without manual review, developers can generate a canonical set using a larger model repeatedly and compare production outputs against it using search metrics.
- [12:22](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=742s) For complex clustering tasks, consistency can be measured using the Adjusted Rand Index to check if the model consistently groups the same items together across runs.
- [16:04](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=964s) Diverse sampling based on distance metrics in an embedding space helps capture the breadth of the dataset while reducing token usage to a fraction of the full input.
- [21:53](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=1313s) Complex global tasks can be handled by a divide-and-conquer strategy, breaking large inputs into manageable chunks, processing them separately, and merging the results.
- [25:44](https://www.youtube.com/watch?v=bRCVyTvp-Sw&t=1544s) Testing assumptions and running automated evaluations on large language models is essential rather than blindly trusting maximum context limits.

## Takeaways

- Do not assume a large context window means a model can effectively process massive amounts of unstructured data without quality loss.
- Use diverse sampling instead of random sampling to reduce input size while retaining representative coverage of your dataset.
- Measure model consistency using metrics like Adjusted Rand Index to detect when cognitive load causes output degradation in clustering tasks.

## Questions this talk answers

- How can I evaluate language model performance on complex tasks when there is no single correct ground truth answer?
- What strategies can I use to prevent a language model from hallucinating when processing hundreds of search results or documents?
- How does input size affect the consistency and accuracy of categorization tasks in large language models?

## Technologies

Scikit Learn

## Tags

clustering, context window, data science, evaluation, llm, prompt engineering, search engine
