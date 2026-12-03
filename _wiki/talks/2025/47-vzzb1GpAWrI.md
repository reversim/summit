# Protecting your LLM Based Service from Fraud & Abuse - the Base44 Story

- Speaker: [Oren Karmi](/wiki/speakers/oren-karmi.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=vzzb1GpAWrI
- Transcript: [/transcripts/2025/47-vzzb1GpAWrI.md](/transcripts/2025/47-vzzb1GpAWrI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Architecture](/wiki/topics/architecture.md), [Python](/wiki/topics/python.md), [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the challenges of managing fraud, abuse, and trust and safety for a service that provides backend infrastructure and web application generation via natural language. The speaker shares practical strategies from industry experience on how to prioritize detection mechanisms, leverage social logins for security, and handle content moderation using large language models. The main argument is that platform builders must proactively detect and mitigate malicious activity to protect their reputation and prevent infrastructure providers from shutting down their accounts. The audience learns actionable patterns for starting small with risk management, using abuse mailboxes, and implementing AI-driven content moderation.

## Key points

- [7:07](https://www.youtube.com/watch?v=vzzb1GpAWrI&t=427s) Building a comprehensive risk system from scratch is difficult, so companies must figure out where to start by understanding their specific risk surface.
- [19:42](https://www.youtube.com/watch?v=vzzb1GpAWrI&t=1182s) The speaker advises focusing first on detection capabilities rather than immediate blocking, allowing teams to measure abuse and properly prioritize future defenses.
- [31:40](https://www.youtube.com/watch?v=vzzb1GpAWrI&t=1900s) Using social login providers like Google and Apple as the primary authentication gateway significantly lowers the risk of scalable automated attacks.
- [37:35](https://www.youtube.com/watch?v=vzzb1GpAWrI&t=2255s) Separating critical assets and domains, such as email sending domains, protects the main brand and core domain from being blacklisted due to user-generated spam.
- [37:35](https://www.youtube.com/watch?v=vzzb1GpAWrI&t=2255s) Content moderation can be effectively supercharged using large language models and specialized safety models to understand context and cross-language abuse.
- [37:35](https://www.youtube.com/watch?v=vzzb1GpAWrI&t=2255s) Platform builders must worry about infrastructure providers shutting down their accounts if the volume of malicious user activity passing through their service becomes too high.

## Takeaways

- Set up simple detection mechanisms early, such as dedicated abuse mailboxes and search console security alerts.
- Isolate sensitive operational assets, like email delivery domains, to prevent user spam from damaging your primary brand.
- Leverage large language models or specialized safety classifiers to automate content moderation and scale context-aware review processes.

## Questions this talk answers

- How can early-stage startups implement effective fraud and abuse detection with minimal resources?
- What are the best strategies for using large language models in content moderation pipelines?
- How can you protect your main company domain and infrastructure accounts from being banned due to malicious end-user behavior?

## Technologies

GPT, Llama, SendGrid, Supabase

## Tags

abuse prevention, backend services, content moderation, fraud detection, llm security, risk management, trust and safety
