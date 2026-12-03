# LLMs Suck at Cyber Intel—Unless You Hack Them Right

- Speaker: [Inga Cherny](/wiki/speakers/inga-cherny.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=Bk4Z_bthGV0
- Transcript: [/transcripts/2025/51-Bk4Z_bthGV0.md](/transcripts/2025/51-Bk4Z_bthGV0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how to leverage social media as a real-time source for cyber threat intelligence by using Large Language Models to extract indicators of compromise. The speaker explains that crucial security breach details appear on social networks long before official advisories, but filtering the overwhelming noise is a significant challenge. By fine-tuning a small language model with curated examples, developers can efficiently and accurately extract malicious IP addresses, domains, and URLs while reducing both false positives and API costs. Ultimately, this approach allows organizations to identify and block active threats much faster than traditional vendor feeds.

## Key points

- [2:55](https://www.youtube.com/watch?v=Bk4Z_bthGV0&t=175s) Critical security breach information often appears on social media hours or days before official channels or security agencies acknowledge it.
- [16:30](https://www.youtube.com/watch?v=Bk4Z_bthGV0&t=990s) The goal of monitoring social streams is to extract Indicators of Compromise such as C2 server IP addresses and phishing domains.
- [22:15](https://www.youtube.com/watch?v=Bk4Z_bthGV0&t=1335s) Traditional vendor feeds are reliable but too slow, whereas scanning social media platforms manually creates too much noise to handle.
- [22:15](https://www.youtube.com/watch?v=Bk4Z_bthGV0&t=1335s) Out-of-the-box LLMs and basic prompt engineering fail to reliably extract structured indicators and often produce false positives.
- [19:05](https://www.youtube.com/watch?v=Bk4Z_bthGV0&t=1145s) Fine-tuning a smaller language model using a small dataset of custom examples successfully enforces strict output schemas and eliminates noise.
- [22:15](https://www.youtube.com/watch?v=Bk4Z_bthGV0&t=1335s) Fine-tuning improved extraction accuracy twofold while reducing operational costs eightfold compared to using larger vanilla models.
- [25:13](https://www.youtube.com/watch?v=Bk4Z_bthGV0&t=1513s) Early detection from social media allows security systems to block malicious infrastructure days before standard commercial threat feeds recognize it.

## Takeaways

- Use social media platforms as a proactive, real-time data source for discovering emerging security threats.
- Fine-tune smaller language models instead of relying solely on prompt engineering when strict output formatting and low false-positive rates are required.
- Combine automated threat extraction with reputation scoring to block malicious indicators before traditional vendors flag them.

## Questions this talk answers

- How can I use large language models to extract structured data from unstructured social media text?
- Why is fine-tuning preferred over prompt engineering for specific text extraction tasks?
- How do I prevent false positives when automating threat intelligence extraction from noisy data sources?

## Technologies

OpenAI, GPT-4, VirusTotal

## Tags

automation, cyber security, data extraction, fine-tuning, llm, threat intelligence
