# Beyond Doctor GPT: Fine-Tuning Open-Source LLMs for Real-World Clinical Data Research

- Speaker: [Talia Tron](/wiki/speakers/talia-tron.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=DyS09rcCGls
- Transcript: [/transcripts/2025/14-DyS09rcCGls.md](/transcripts/2025/14-DyS09rcCGls.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md), [Data Science](/wiki/topics/data-science.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the process of fine-tuning open-source large language models for real-world clinical data research when mainstream services cannot be used due to privacy constraints. Because most medical data is locked in unstructured clinical notes containing abbreviations and mixed languages, a specialized approach is required. The speaker explains how they broke down the task into smaller sub-tasks, utilized knowledge distillation, applied LoRA for efficient training, and optimized the model with quantization to run on CPU-only hospital environments. The audience learns a practical, multi-step pipeline combining traditional NLP and tailored LLMs to extract high-precision data for epidemiological research.

## Key points

- [2:22](https://www.youtube.com/watch?v=DyS09rcCGls&t=142s) The speaker introduces the company's platform that connects hospital health data with pharmaceutical researchers for epidemiological studies, highlighting that the vast majority of medical data resides in unstructured text.
- [5:47](https://www.youtube.com/watch?v=DyS09rcCGls&t=347s) Public generative models cannot be used for clinical research due to strict patient data privacy requirements, domain gaps in Hebrew medical terminology, and the lack of internet and GPU resources in hospital environments.
- [6:51](https://www.youtube.com/watch?v=DyS09rcCGls&t=411s) Fine-tuning open-source models becomes viable when there is a large proprietary dataset, regulatory approval, and domain experts available to guide the data annotation and evaluation process.
- [7:59](https://www.youtube.com/watch?v=DyS09rcCGls&t=479s) The complex medical text extraction task was decomposed into smaller, binary sub-tasks, separating entity extraction from contextual follow-up questions.
- [12:42](https://www.youtube.com/watch?v=DyS09rcCGls&t=762s) The team selected a compact 8-billion parameter base model and performed continuous pre-training on domain-specific medical data along with tokenizer adaptation for better clinical token recognition.
- [13:49](https://www.youtube.com/watch?v=DyS09rcCGls&t=829s) Knowledge distillation was used, leveraging a larger teacher model and clinical experts to generate high-quality instruction tuning datasets for specific sub-tasks.
- [14:52](https://www.youtube.com/watch?v=DyS09rcCGls&t=892s) LoRA (Low-Rank Adaptation) was implemented to train lightweight adapters on top of the frozen base model, allowing multiple task-specific experts to be created efficiently.
- [16:12](https://www.youtube.com/watch?v=DyS09rcCGls&t=972s) Model quantization reduced weight precision from 32-bit to 8-bit, drastically shrinking the model size and enabling local deployment inside hospitals on standard CPU hardware.

## Takeaways

- Decompose complex text-extraction tasks into smaller, manageable sub-questions to make fine-tuning and evaluation much simpler.
- Combine traditional pattern matching or structured database filters with LLMs in a hybrid pipeline to maximize data coverage.
- Use parameter-efficient fine-tuning methods like LoRA and model quantization to successfully run specialized models on resource-constrained hardware.

## Questions this talk answers

- How can you adapt an open-source language model for medical text extraction when hospital environments lack GPUs and internet access?
- What is the strategy for breaking down complex clinical queries into smaller sub-tasks for a fine-tuned LLM pipeline?
- How does knowledge distillation help in generating training datasets for specialized domain models using larger teacher models?

## Technologies

Llama, Python

## Tags

healthcare data, llm fine-tuning, lora, model quantization, nlp, open source
