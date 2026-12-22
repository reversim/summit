# Sleep Tight, the Agent’s On-Call: Autonomous Ops in the Real World

- Speaker: [Shira Navot](/wiki/speakers/shira-navot.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=BXPnRPw_VGs
- Transcript: [/transcripts/2026/37-BXPnRPw_VGs.md](/transcripts/2026/37-BXPnRPw_VGs.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [DevOps](/wiki/topics/devops.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares insights on building an autonomous agentic system to handle on-call alerts for physical and software operations, aiming to reduce false alarms and eliminate unnecessary night-time interruptions. The architecture uses a multi-layered approach combining cheap deterministic detectors, multiple LLM-based judge layers, and a deterministic safety floor to filter out noise. By integrating with production data and establishing a rigorous evaluation process with support teams, the system achieved high accuracy and a 90% reduction in time-to-ticket creation. Ultimately, this approach builds trust in autonomous operations, saves engineering time, and allows on-call engineers to sleep soundly.

## Key points

- [1:09](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=69s) Software and hardware on-call engineers suffer from alert fatigue due to countless false alarms and scattered notifications.
- [2:07](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=127s) The speaker introduces an autonomous agentic system designed to evaluate alerts and decide what is actually worth waking up for at night.
- [6:56](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=416s) The architecture utilizes inexpensive deterministic rule-based detectors alongside visual language models to monitor production data continuously.
- [9:54](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=594s) Initial iterations yielded 60% false positives, highlighting the critical need for accuracy and noise reduction before deploying automation.
- [11:54](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=714s) A multi-layered judgment system using multiple LLM grades and a deterministic safety floor ensures cost-efficient and safe alert filtering.
- [17:51](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=1071s) Integrating production tools like Salesforce allows the agent to check for existing support cases before triggering new alerts.
- [19:50](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=1190s) Continuous evaluation by human support teams tagging agent alerts against human findings enables self-improvement and high system accuracy.
- [22:40](https://www.youtube.com/watch?v=BXPnRPw_VGs&t=1360s) The final system achieved 92% accuracy, reduced false positives drastically, and cut alert resolution time by 90%.

## Takeaways

- Combine deterministic rules with LLMs to keep costs low and prevent critical issues from being missed.
- Gradually build trust in autonomous systems by starting with silent logging before granting alerting and execution permissions.
- Implement continuous human evaluation and tagging to systematically improve agent prompts and detector logic.

## Questions this talk answers

- How can you design a multi-tiered LLM architecture to minimize operational costs while maintaining high alert accuracy?
- What strategies can be used to safely transition an automated on-call agent from shadow mode to full autonomy?
- How do you handle deterministic safety nets in an AI-driven incident response system?

## Technologies

Python, Salesforce, Slack, S3, BigQuery

## Tags

automation, autonomous agents, incident management, llm, observability, on-call, system architecture
