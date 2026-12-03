# The (ir)rational Incident Response: How Psychological Biases Affects Incident...

- Speaker: [Boris Cherkasky](/wiki/speakers/boris-cherkasky.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=mrYfZVsjXFs
- Transcript: [/transcripts/2021/26-mrYfZVsjXFs.md](/transcripts/2021/26-mrYfZVsjXFs.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores how psychological biases influence software engineers during production incident response. Through personal anecdotes, the speaker explains concepts like the curse of knowledge, simulation bias, and confirmation bias during high-pressure troubleshooting. The talk demonstrates how these cognitive traps lead engineers to misinterpret data, chase false leads, and struggle with debugging. Ultimately, the audience learns strategies to design better alerts, simplify dashboards, and structure team collaboration to mitigate these psychological pitfalls.

## Key points

- [11:39](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=699s) The curse of knowledge causes experts to assume everyone shares their deep understanding, making it difficult to write clear runbooks or train others.
- [12:39](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=759s) To combat the curse of knowledge, systems and monitoring should be designed for the average engineer rather than just the experts.
- [13:43](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=823s) A major production incident involving microservices and a central database configuration triggered the speaker's encounter with severe cognitive biases.
- [15:55](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=955s) Simulation bias occurs when decision-making is distorted by what an engineer can easily imagine, leading the speaker to mistakenly fixate on a broken database store.
- [16:57](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=1017s) Having a wide blast radius between alerts and the actual root cause increases the time spent imagining incorrect theories.
- [19:07](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=1147s) Confirmation bias causes engineers to search for data that reinforces their existing hypothesis while ignoring conflicting evidence, such as misinterpreting minor CPU metric fluctuations.
- [20:08](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=1208s) Presenting simple data with static scales, clear colors, and minimal dimensions helps prevent misinterpretation during stress.
- [21:11](https://www.youtube.com/watch?v=mrYfZVsjXFs&t=1271s) Production troubleshooting must be a team effort where engineers present concrete data to colleagues to validate their hypotheses.

## Takeaways

- Design alerts and monitoring for the average engineer on the team to reduce onboarding friction and confusion.
- Keep monitoring dashboards simple with static scales and minimal dimensions to prevent misinterpreting data under stress.
- Never troubleshoot complex production incidents alone; always validate hypotheses and data with colleagues.

## Questions this talk answers

- How can we design alerts to minimize simulation bias and quickly point engineers to the root cause?
- What strategies can prevent confirmation bias when analyzing metrics during a high-pressure production outage?
- How do we write effective runbooks and monitoring for engineers who are not domain experts?

## Technologies

CloudWatch

## Tags

debugging, engineering culture, incident response, monitoring, observability, production, psychology
