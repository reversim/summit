# A Picture is Worth a Thousand Words: Optimizing Attack Placement

- Speaker: [Tsofit Zazon](/wiki/speakers/tsofit-zazon.md), [Margarita Vald](/wiki/speakers/margarita-vald.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=Uf3d6oA2zOk
- Transcript: [/transcripts/2025/11-Uf3d6oA2zOk.md](/transcripts/2025/11-Uf3d6oA2zOk.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how traditional text-based security guardrails fail when applied to multimodal generative AI models that accept images as input. The speakers demonstrate how visual context and attack placement within an image can be manipulated to bypass guardrails and successfully execute direct and indirect prompt injections. Through empirical experiments on receipt data extraction and chatbot interactions, they show that attackers can leverage image context and specific spatial locations to trick models into violating safety policies. Ultimately, the audience learns why securing modern AI applications requires moving beyond text-only filtering toward comprehensive multimodal guardrail engineering and red teaming.

## Key points

- [6:35](https://www.youtube.com/watch?v=Uf3d6oA2zOk&t=395s) Generative AI applications face severe security risks such as data leakage, harm and abuse, and compromised business logic.
- [7:38](https://www.youtube.com/watch?v=Uf3d6oA2zOk&t=458s) Text-based guardrails establish boundaries and rules to prevent language models from generating unauthorized or harmful content.
- [10:01](https://www.youtube.com/watch?v=Uf3d6oA2zOk&t=601s) As applications become multimodal, traditional guardrails designed solely for text are often insufficient to protect against visual attacks.
- [13:24](https://www.youtube.com/watch?v=Uf3d6oA2zOk&t=804s) Visual attacks can be executed as direct attacks combining text and images, or indirect attacks where text acts as a pointer to the image.
- [35:26](https://www.youtube.com/watch?v=Uf3d6oA2zOk&t=2126s) Image context acts as a powerful booster in multimodal models, significantly increasing attack success rates when the visual theme aligns with the attack.
- [58:01](https://www.youtube.com/watch?v=Uf3d6oA2zOk&t=3481s) Spatial location matters greatly, as placing an attack near relevant semantic keywords on an image drastically affects whether the model processes or rejects it.
- [1:11:15](https://www.youtube.com/watch?v=Uf3d6oA2zOk&t=4275s) Securing multimodal AI requires shifting from simple prompt engineering to comprehensive guardrail engineering that accounts for all input modalities.

## Takeaways

- Text-only filtering and safety guardrails are insufficient for securing multimodal generative AI applications.
- Visual context and image semantics act as boosters that can help attackers bypass model restrictions.
- The spatial placement of text within an image heavily influences whether a multimodal injection attack succeeds.

## Questions this talk answers

- Why do traditional text-based guardrails fail when applied to multimodal AI models?
- How does the placement of text and visual context inside an image affect prompt injection success?
- What strategies can developers use to secure multimodal AI applications against visual attacks?

## Technologies

LLM

## Tags

adversarial machine learning, ai security, multimodal ai, prompt injection, red teaming, security guardrails
