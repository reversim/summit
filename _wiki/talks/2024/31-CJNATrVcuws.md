# Troubleshooting: from Art, to Science to Automation

- Speaker: [Aviva Peisach](/wiki/speakers/aviva-peisach.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=CJNATrVcuws
- Transcript: [/transcripts/2024/31-CJNATrVcuws.md](/transcripts/2024/31-CJNATrVcuws.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [DevOps](/wiki/topics/devops.md), [Developer Experience](/wiki/topics/developer-experience.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a journey of transforming troubleshooting from an ad-hoc art into a science and automated process. Confronting long incident resolution times, the organization discovered through mapping that eighty percent of troubleshooting practices were shared across different engineering groups despite architectural differences. By introducing targeted monitoring distributions, hands-on training simulators, automated alert enrichment, and production debugging tools, the team significantly reduced troubleshooting duration. The talk demonstrates that tackling complex operational challenges is possible through data-driven discovery, automation, and community mobilization.

## Key points

- [2:46](https://www.youtube.com/watch?v=CJNATrVcuws&t=166s) Troubleshooting was identified as a major bottleneck with median resolution times exceeding an hour.
- [10:02](https://www.youtube.com/watch?v=CJNATrVcuws&t=602s) An initial assumption that every engineering group has completely unique troubleshooting practices was debunked through data mapping.
- [11:07](https://www.youtube.com/watch?v=CJNATrVcuws&t=667s) Mapping revealed that eighty percent of troubleshooting steps are actually shared across all company groups.
- [14:17](https://www.youtube.com/watch?v=CJNATrVcuws&t=857s) Improvement initiatives were categorized into four main areas: monitoring, training, automation, and external debugging tools.
- [16:23](https://www.youtube.com/watch?v=CJNATrVcuws&t=983s) A training simulator called something-to-troubleshoot was developed to help developers practice resolving production issues in a sterile environment.
- [17:26](https://www.youtube.com/watch?v=CJNATrVcuws&t=1046s) An automated alert enrichment tool was introduced to perform preliminary investigations and suggest immediate remediation steps directly in messaging channels.
- [22:43](https://www.youtube.com/watch?v=CJNATrVcuws&t=1363s) Integration with production debugging tools enabled setting non-restarting breakpoints in production without code redeploys.
- [23:46](https://www.youtube.com/watch?v=CJNATrVcuws&t=1426s) The systematic improvements ultimately resulted in a forty-seven percent reduction in troubleshooting times.

## Takeaways

- Challenge your assumptions by gathering actual data on your manual processes instead of relying on intuition.
- Focus automation efforts on the eighty percent of troubleshooting steps that are shared across different teams.
- Invest in safe, simulated environments and onboarding kits to build developer confidence for on-call duties.

## Questions this talk answers

- How can engineering teams identify common patterns in their production incidents?
- What strategies can be used to automate the initial investigation phase of an alert?
- How do you train developers to handle production issues effectively before they join the on-call rotation?

## Technologies

Grafana, Rox, Slack

## Tags

automation, developer experience, incident management, observability, production debugging, troubleshooting
