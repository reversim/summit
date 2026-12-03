# The Hall of Shame

- Speaker: 
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=wC_GIP_C4fc
- Transcript: [/transcripts/2017/60-wC_GIP_C4fc.md](/transcripts/2017/60-wC_GIP_C4fc.md)
- Language: Hebrew and English · Type: session · Level: general
- Topics: [DevOps](/wiki/topics/devops.md), [Debugging](/wiki/topics/debugging.md), [Scalability](/wiki/topics/scalability.md), [Cloud Computing](/wiki/topics/cloud.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This session features brave engineers sharing humorous and painful production failures in a lighthearted format. The speakers recount mishaps ranging from rogue cron jobs and infinite loops to database disasters and preview link blunders. The audience learns valuable lessons about software reliability, edge cases, and the importance of thorough testing.

## Key points

- [4:05](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=245s) The speaker shares a story about setting up a cron job that accidentally wiped data to stop log spam during an on-call shift.
- [8:26](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=506s) Another speaker recounts accidentally bringing down millions of user websites during a hiring assignment by triggering a recursive script.
- [12:40](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=760s) A developer discusses fighting for months to implement a CI tool before a colleague quietly replaced it with a better working solution.
- [17:03](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=1023s) A speaker describes injecting alerts and redirects into a food-ordering platform chat interface, unintentionally breaking the site.
- [22:21](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=1341s) An optimization consultant explains how adding caching to a function ignored global state dependencies, taking down emergency telecom services.
- [27:55](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=1675s) A speaker details accidentally configuring an infinite data sync script that ran up massive cloud bills overnight.
- [33:22](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=2002s) A developer shares how unhandled progress synchronization logs filled up disk space and crashed a staging server.
- [36:51](https://www.youtube.com/watch?v=wC_GIP_C4fc&t=2211s) The organizers reveal that printed feedback QR codes pointed to a preview URL, causing all submitted conference feedback to be lost.

## Takeaways

- Always double-check automation scripts and cron jobs to prevent unintended destructive behavior.
- Be mindful of global state and side effects when implementing performance caches or optimization functions.
- Verify that production configuration links and feedback forms point to active endpoints rather than preview modes.

## Questions this talk answers

- How can engineers prevent automated scripts and cron jobs from causing cascading failures?
- What are the best practices for handling global state when implementing application caching?
- How can teams avoid common pitfalls with cloud billing alerts and infinite data sync loops?

## Technologies

Docker, Jenkins, AWS, Google Cloud, PHP, WordPress, Elasticsearch, Kibana, Ansible

## Tags

automation, caching, cloud costs, debugging, devops, production incidents
