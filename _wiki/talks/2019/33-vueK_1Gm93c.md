# Nothing Good Ever Happens After 2am

- Speaker: [Daniel Korn](/wiki/speakers/daniel-korn.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=vueK_1Gm93c
- Transcript: [/transcripts/2019/33-vueK_1Gm93c.md](/transcripts/2019/33-vueK_1Gm93c.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [DevOps](/wiki/topics/devops.md), [Engineering Culture](/wiki/topics/engineering-culture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a chaotic real-life story of a protracted production incident that stretched deep into the night due to complex permission and deployment issues. Throughout the ordeal, the team made several procedural missteps, such as bypassing the incident manager, performing risky manual database fixes while sleep-deprived, and making unverified commitments to stakeholders. The audience learns valuable lessons about incident response discipline, knowing when to call it a night, and sticking to established protocols. Ultimately, the experience led to improved team ownership and a refined post-mortem process.

## Key points

- [5:27](https://www.youtube.com/watch?v=vueK_1Gm93c&t=327s) A complex deployment involving a new access control service led to customer tickets regarding environment editing issues on Monday afternoon.
- [6:28](https://www.youtube.com/watch?v=vueK_1Gm93c&t=388s) The team and support bypassed standard escalation procedures, creating Slack channels and managing status pages outside of their designated roles.
- [8:44](https://www.youtube.com/watch?v=vueK_1Gm93c&t=524s) The team decided to push a code fix rather than a rollback, successfully closing the incident and leaving the office by 8:10 PM.
- [9:51](https://www.youtube.com/watch?v=vueK_1Gm93c&t=591s) Past midnight, a similar UI permission bug surfaced, which was mistakenly treated as a critical outage rather than a standard bug.
- [12:06](https://www.youtube.com/watch?v=vueK_1Gm93c&t=726s) Exhausted and lacking an incident manager, the speaker made the poor decision to manually edit permissions directly in the production database.
- [13:11](https://www.youtube.com/watch?v=vueK_1Gm93c&t=791s) Pressured by customer success regarding a sensitive client, the speaker made a hasty commitment to fix the issue the following day after a sleepless night.
- [14:28](https://www.youtube.com/watch?v=vueK_1Gm93c&t=868s) The team conducted thorough post-mortems with customer success and product management to update procedures and clarify responsibilities.

## Takeaways

- Stick strictly to established incident response plans and avoid making up new processes under pressure.
- Always consider performing a rollback or revert first before attempting complex production fixes.
- Recognize when you are too exhausted to continue and choose to stop for the night rather than risking manual database changes.
- Never make concrete commitments to action items during a high-stress incident without consulting others.

## Questions this talk answers

- When should a development team choose a rollback over deploying a hotfix during an incident?
- How can organizations prevent support and engineering teams from overstepping their defined incident management roles?
- What are the best practices for handling critical production bugs late at night without compromising safety?

## Technologies

PagerDuty, Status Page, Slack, Grafana

## Tags

deployment, engineering culture, incident response, on call, post mortem, production debugging
