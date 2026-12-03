# How to REVERSE a Giant Arch Decision

- Speaker: [Pavel Brodsky](/wiki/speakers/pavel-brodsky.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=0q74ehl0AXI
- Transcript: [/transcripts/2021/35-0q74ehl0AXI.md](/transcripts/2021/35-0q74ehl0AXI.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Architecture](/wiki/topics/architecture.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Debugging](/wiki/topics/debugging.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a case study of how an engineering team decided to reverse a massive architectural decision after realizing their multi-cloud migration strategy using complex technologies was failing. Facing tight deadlines and overwhelming complexity, the team stopped the migration, abandoned Kubernetes, and reverted to a simpler approach using virtual machines. Through this experience, the speaker highlights the importance of psychological safety, accountability, and knowing when to cut losses. Ultimately, the audience learns how to handle major engineering failures constructively and maintain trust across the organization.

## Key points

- [2:08](https://www.youtube.com/watch?v=0q74ehl0AXI&t=128s) The company decided to adopt a multi-cloud strategy by expanding to Azure to accommodate enterprise clients who were competitors of their primary cloud provider.
- [4:24](https://www.youtube.com/watch?v=0q74ehl0AXI&t=264s) The team faced a critical architecture choice between using a cloud-agnostic abstraction layer like Kubernetes or duplicating their codebase for multiple clouds.
- [5:38](https://www.youtube.com/watch?v=0q74ehl0AXI&t=338s) They ultimately chose Kubernetes and Istio to minimize long-term risk and align with industry standards, despite lacking in-house experts.
- [8:55](https://www.youtube.com/watch?v=0q74ehl0AXI&t=535s) The team encountered severe unexpected difficulties, including the complexities of running blue-green deployments and multi-cluster communication in Istio.
- [11:06](https://www.youtube.com/watch?v=0q74ehl0AXI&t=666s) Migration efforts failed under tight deadlines and developer pressure, leading to a total breaking point where the team decided to stop.
- [13:18](https://www.youtube.com/watch?v=0q74ehl0AXI&t=798s) With the support of leadership, who provided psychological safety, the team made the courageous decision to reverse the Kubernetes adoption.
- [15:23](https://www.youtube.com/watch?v=0q74ehl0AXI&t=923s) The speaker communicated the pivot to the entire company with radical honesty, humility, and full accountability.
- [18:29](https://www.youtube.com/watch?v=0q74ehl0AXI&t=1109s) Key retrospective lessons included ignoring sunk cost fallacies, reducing concurrent project complexity, and embracing short iterations.

## Takeaways

- Discard the sunk cost fallacy and be willing to abandon failing projects or architectures when necessary.
- Cultivate psychological safety so that team members feel secure admitting mistakes without fear of blame.
- Communicate architectural pivots transparently with radical honesty, humility, and clear accountability.
- Avoid taking on too many complex technologies simultaneously to prevent multiplying system complexity.

## Questions this talk answers

- How do you decide when to abandon a major architectural choice instead of pushing through?
- How can engineering leaders effectively communicate a failed architectural pivot to the rest of the company?
- What strategies can help manage the immense complexity of multi-cloud deployments?

## Technologies

Kubernetes, Istio, AWS, Azure, Docker

## Tags

architecture, decision making, engineering culture, failure management, kubernetes, migration, multi-cloud
