# To err is human: Introduction to modern safety thinking

- Speaker: [Avishai Ish Shalom](/wiki/speakers/avishai-ish-shalom.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=vhYiL9xxwuE
- Transcript: [/transcripts/2017/42-vhYiL9xxwuE.md](/transcripts/2017/42-vhYiL9xxwuE.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Debugging](/wiki/topics/debugging.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the shift in safety thinking from traditional "Safety-I" paradigms, which focus on eliminating human error and root causes, to modern "Safety-II" approaches. The main argument is that human error is not the primary cause of system failures, but rather that humans are essential problem-solvers who help complex systems adapt and succeed. Audience members learn how to design better tools, improve context for operators, and align safety practices with everyday workflows instead of relying on fear and rigid procedures.

## Key points

- [1:18](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=78s) A major outage at Gitlab involved a database deletion mistake and failed backups, serving as a case study for analyzing system failures.
- [4:38](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=278s) Traditional safety thinking, known as Safety-I, focuses on reactive measures, single root causes, and eliminating human error through strict procedures.
- [9:17](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=557s) The falling domino model and different causes hypothesis falsely assume that system failures stem from actions fundamentally different from normal work.
- [13:26](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=806s) Human error is inevitable in complex systems because humans are variable and cannot keep up with high-speed machine automation.
- [21:51](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=1311s) Safety-II shifts the focus from preventing failures to maximizing successful operations, recognizing that humans are the solution rather than the problem.
- [28:12](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=1692s) Standard Network Operations Centers and monitoring dashboards often create poor ergonomic environments that overload operators with raw data instead of context.
- [33:47](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=2027s) Practical improvements like color-coded terminal prompts and contextual alert enrichments significantly reduce operator mistakes.
- [35:58](https://www.youtube.com/watch?v=vhYiL9xxwuE&t=2158s) Organizations should design systems tailored for human operators, analyze normal work routines, and abandon the search for a single root cause.

## Takeaways

- Design systems and tools that support human operators by providing clear context rather than restricting access or demanding impossible perfection.
- Analyze normal, successful work routines instead of only conducting post-mortems on the tiny fraction of operations that fail.
- Replace single root cause analysis with the understanding of contributing factors and complex system interactions.

## Questions this talk answers

- How can we transition our incident analysis practices from Safety-I blame culture to Safety-II systemic understanding?
- What are practical ways to improve terminal and dashboard interfaces to prevent accidental destructive commands in production?
- How do we balance production pressure with safety without hindering continuous deployment and delivery velocity?

## Technologies

PostgreSQL, S3, Linux, Nagios

## Tags

automation, devops, human error, incident management, post mortem, safety culture, system reliability
