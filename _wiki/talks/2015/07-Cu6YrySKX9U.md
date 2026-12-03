# The Hall of Shame

- Speaker: Multiple speakers
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=Cu6YrySKX9U
- Transcript: [/transcripts/2015/07-Cu6YrySKX9U.md](/transcripts/2015/07-Cu6YrySKX9U.md)
- Language: Hebrew · Type: session · Level: general
- Topics: [Debugging](/wiki/topics/debugging.md), [Cloud Computing](/wiki/topics/cloud.md), [Databases](/wiki/topics/databases.md), [Distributed Systems](/wiki/topics/distributed-systems.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk features a collection of humorous and humbling disaster stories shared by software engineers about major production failures they caused. The speakers recount incidents ranging from automated parking lot mishaps and accidental massive cloud restoration fees to corrupted databases and inappropriate images displayed during investor pitches. The main lesson is that mistakes happen to everyone, and resilience, proper testing, and keeping a sense of humor are vital parts of software development. The audience learns about real-world failure modes and the importance of robust safety checks in engineering operations.

## Key points

- [0:00](https://www.youtube.com/watch?v=Cu6YrySKX9U) The speaker describes developing an automated robotic parking garage managed entirely by software.
- [1:17](https://www.youtube.com/watch?v=Cu6YrySKX9U&t=77s) A logic oversight caused a rare car model to collide with another robotic lift in production.
- [6:53](https://www.youtube.com/watch?v=Cu6YrySKX9U&t=413s) A developer attempting to restore archived files from cloud storage inadvertently triggered a massive restoration bill costing thousands of dollars.
- [11:47](https://www.youtube.com/watch?v=Cu6YrySKX9U&t=707s) An attempt to rebuild a failed database RAID array mistakenly targeted the wrong drive, completely wiping the core intelligence database.
- [20:35](https://www.youtube.com/watch?v=Cu6YrySKX9U&t=1235s) A stray semicolon typed into a permission-change command accidentally altered directory permissions and took down a third of production.
- [23:45](https://www.youtube.com/watch?v=Cu6YrySKX9U&t=1425s) An educational prank by a colleague left an inappropriate image in a management system that accidentally popped up during an important investor presentation.

## Takeaways

- Always double-check backup integrity and test recovery procedures rather than trusting success reports.
- Be extremely cautious with production scripts, file permissions, and batch operations to avoid catastrophic data loss.
- Understand cloud pricing models thoroughly before executing large-scale data operations or restorations.

## Questions this talk answers

- How can teams prevent simple command-line typos from causing widespread production outages?
- What strategies ensure that disaster recovery plans and backups actually work when needed?
- How should engineering teams handle and learn from critical production failures without inducing blame?

## Technologies

Amazon S3, Cassandra, Linux, Turbo Pascal

## Tags

cloud costs, database backup, disaster recovery, post mortems, production bugs, software engineering humor
