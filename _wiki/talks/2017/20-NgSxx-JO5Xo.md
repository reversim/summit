# The Performance Investigator's Field Guide

- Speaker: [Sasha Goldshtein](/wiki/speakers/sasha-goldshtein.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=NgSxx-JO5Xo
- Transcript: [/transcripts/2017/20-NgSxx-JO5Xo.md](/transcripts/2017/20-NgSxx-JO5Xo.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Agile](/wiki/topics/agile.md), [Performance](/wiki/topics/performance.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker presents a methodological field guide for investigating and troubleshooting performance issues in software applications, particularly in production environments. The talk outlines a structured investigation cycle, starting from problem definition and system decomposition to quick checklist evaluations and root cause analysis. The speaker discusses common anti-patterns such as making assumptions, relying on intuition, and using inappropriate tools. Finally, practical examples and desired attributes of performance tools are shared to help engineers approach performance investigations more effectively.

## Key points

- [1:05](https://www.youtube.com/watch?v=NgSxx-JO5Xo&t=65s) The performance investigation process starts with clearly defining the problem and understanding where it lies within the system architecture.
- [2:08](https://www.youtube.com/watch?v=NgSxx-JO5Xo&t=128s) Running a quick initial checklist or monitoring review helps establish a general system baseline before diving deep into complex troubleshooting.
- [5:21](https://www.youtube.com/watch?v=NgSxx-JO5Xo&t=321s) Good performance problem definitions should be precise, referencing specific metrics, percentiles, and clear symptom timelines rather than vague complaints.
- [11:50](https://www.youtube.com/watch?v=NgSxx-JO5Xo&t=710s) Anti-patterns in performance investigation include making unverified assumptions, trusting biased instincts, and looking only under familiar streetlights.
- [23:24](https://www.youtube.com/watch?v=NgSxx-JO5Xo&t=1404s) The USE method utilizes utilization, saturation, and error metrics across hardware and software components to quickly identify bottlenecks.
- [32:42](https://www.youtube.com/watch?v=NgSxx-JO5Xo&t=1962s) Good performance tools should have low overhead, high accuracy, fast turnaround times, and minimal invasiveness while supporting effective filtering.

## Takeaways

- Define performance problems precisely using specific metrics and percentiles instead of vague statements.
- Adopt a structured investigation process starting with high-level component checks before deep diving.
- Apply the USE method (Utilization, Saturation, Errors) to quickly spot system bottlenecks.
- Avoid common anti-patterns like making unfounded assumptions or exclusively using tools you are most comfortable with.

## Questions this talk answers

- How can I structure a methodical performance investigation in a production environment?
- What are the best practices for defining meaningful performance metrics and service level objectives?
- How does the USE method help identify bottlenecks across system components?

## Technologies

.NET, Java, Windows

## Tags

methodology, monitoring, performance tuning, production, system architecture, troubleshooting
