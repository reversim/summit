# Hear No Evil: When AI Guardrails Can't Hear the Threat

- Speaker: [Tsofit Zazon](/wiki/speakers/tsofit-zazon.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=HCpVF6w9BzI
- Transcript: [/transcripts/2026/44-HCpVF6w9BzI.md](/transcripts/2026/44-HCpVF6w9BzI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the vulnerabilities of AI guardrails when processing audio inputs and how they can be bypassed to force models into performing malicious tasks. The speaker demonstrates that manipulating audio features like pitch, combining long background clips, introducing foreign languages, and forcing positive contextual priming can trick AI models into ignoring safety protocols. Attendees learn how audio-based attack vectors work and why traditional text-focused guardrails are insufficient against sophisticated manipulations.

## Key points

- [0:14](https://www.youtube.com/watch?v=HCpVF6w9BzI&t=14s) AI models are integrated into daily life, but hackers and security researchers can bypass their guardrails to make them perform harmful tasks.
- [1:12](https://www.youtube.com/watch?v=HCpVF6w9BzI&t=72s) Audio is a mechanical wave based on frequencies, acting like a DJ mixer with multiple channels such as pitch, volume, and length that guardrails often overlook.
- [2:12](https://www.youtube.com/watch?v=HCpVF6w9BzI&t=132s) Initial attempts to bypass safety filters using hidden attacks in long audio clips or foreign languages are often still caught by guardrails.
- [3:07](https://www.youtube.com/watch?v=HCpVF6w9BzI&t=187s) By altering the pitch and forcing the model into a positive conversational context, the speaker successfully bypassed the safety mechanisms to retrieve illicit instructions.
- [4:10](https://www.youtube.com/watch?v=HCpVF6w9BzI&t=250s) Developers must recognize audio as a distinct attack surface and ensure their AI models and guardrails are thoroughly tested against audio-based manipulations.

## Takeaways

- Recognize that audio inputs introduce unique security vectors that standard text-based guardrails cannot adequately protect.
- Understand how manipulating parameters like pitch, foreign languages, and contextual priming can jailbreak AI models.
- Implement comprehensive security testing for audio-processing AI features to prevent sensitive data leaks and unauthorized actions.

## Questions this talk answers

- How can AI guardrails be adapted to effectively monitor and filter multi-channel audio inputs?
- What makes audio-based prompt injection different from text-based prompt injection?
- How does positive contextual priming alter an AI model's safety behavior?

## Tags

adversarial machine learning, ai security, audio processing, guardrails, jailbreak
