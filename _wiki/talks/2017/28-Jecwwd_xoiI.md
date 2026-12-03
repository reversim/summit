# Chaos Drills FTW - Introducing GomJabbar

- Speaker: [Eran Harel](/wiki/speakers/eran-harel.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=Jecwwd_xoiI
- Transcript: [/transcripts/2017/28-Jecwwd_xoiI.md](/transcripts/2017/28-Jecwwd_xoiI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [DevOps](/wiki/topics/devops.md), [Scalability](/wiki/topics/scalability.md), [Distributed Systems](/wiki/topics/distributed-systems.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces Chaos Drills, a practice aimed at improving system resilience and monitoring by intentionally introducing random failures during work hours. The main argument is that organizations can proactively test their systems and identify hidden weaknesses before unexpected outages occur in the middle of the night. The audience learns how to design controlled chaos drills, overcome fear through preparation, and use an open-source tool called GomJabbar to automate the process.

## Key points

- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) The speaker introduces Chaos Drills as a method to improve system resilience, infrastructure reliability, and monitoring capabilities.
- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) An open-source tool called GomJabbar was created to help teams run these failure injection drills smoothly and safely.
- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) A chaos drill involves selecting random targets and failures during convenient work hours to test self-healing mechanisms and team response.
- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) Post-drill retrospectives are essential for analyzing how the system and metrics behaved compared to expectations.
- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) To reduce organizational fear, teams must be informed and prepared in advance, and sensitive areas can be protected with filters.
- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) GomJabbar automates the process by integrating with service discovery and remote execution tools like Ansible and Rundeck.
- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) Real-world drills at the speaker's company revealed broken alerts, unowned legacy services, and missing timeout implementations leading to cascading failures.
- [0:10](https://www.youtube.com/watch?v=Jecwwd_xoiI&t=10s) The speaker encourages the audience to start running chaos drills in their own companies, with or without the specialized automation tool.

## Takeaways

- Run scheduled chaos drills during normal working hours to test system resilience and team preparedness.
- Start small with simple failure injections and gradually increase complexity while protecting sensitive production zones.
- Conduct thorough post-drill reviews to uncover blind spots in monitoring, alerts, and error handling.

## Questions this talk answers

- How can we introduce chaos engineering practices into production safely without risking customer downtime?
- What kind of tooling is needed to automate failure injection and rollback in a microservices environment?
- What common failure modes and monitoring gaps are typically uncovered during the first few chaos drills?

## Technologies

Ansible, Rundeck

## Tags

automation, chaos engineering, incident response, monitoring, reliability, resilience
