# Ignites - Tools and Tricks for building a remote friendly team

- Speaker: [Joey Simhon](/wiki/speakers/joey-simhon.md)
- Event: [Reversim Summit 2014](/wiki/years/2014.md)
- Video: https://www.youtube.com/watch?v=thdowZQuwV8
- Transcript: [/transcripts/2014/37-thdowZQuwV8.md](/transcripts/2014/37-thdowZQuwV8.md)
- Language: Hebrew · Type: ignite · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Infrastructure](/wiki/topics/infrastructure.md), [Developer Experience](/wiki/topics/developer-experience.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares how their primarily office-based company successfully executed a critical deployment during an office flood, thanks to early architectural and cultural choices. The talk outlines key practices like using powerful laptops, avoiding critical office VPNs, and automating every part of the build, test, and deployment process. The audience learns practical strategies to build remote-friendly engineering workflows regardless of their company's official structure.

## Key points

- [0:07](https://www.youtube.com/watch?v=thdowZQuwV8&t=7s) The speaker introduces a real-life scenario where their office flooded right before a critical deployment, yet the team still managed to release the version successfully.
- [1:21](https://www.youtube.com/watch?v=thdowZQuwV8&t=81s) Equipping all engineers with powerful laptops and treating the office like a coffee shop ensures that work can happen from anywhere with an internet connection.
- [1:21](https://www.youtube.com/watch?v=thdowZQuwV8&t=81s) Organizations should avoid relying on office VPNs as part of the critical path to prevent total work stoppage during office outages.
- [2:21](https://www.youtube.com/watch?v=thdowZQuwV8&t=141s) Automating building, testing, and deployment processes from day one allows developers to push code safely from home in their underwear.
- [2:21](https://www.youtube.com/watch?v=thdowZQuwV8&t=141s) Centralizing team communication on chat platforms like IRC and using distributed source control like Git are foundational for remote work.
- [2:21](https://www.youtube.com/watch?v=thdowZQuwV8&t=141s) Developers must have the ability to develop and debug completely offline using local virtual machines containing the entire stack.
- [3:26](https://www.youtube.com/watch?v=thdowZQuwV8&t=206s) Systems and servers should proactively broadcast notifications and logs directly into chat channels to keep the team informed.
- [3:26](https://www.youtube.com/watch?v=thdowZQuwV8&t=206s) Fostering a culture of openness by default, including open-source tools and transparent data sharing, empowers remote teams.

## Takeaways

- Design your infrastructure so that the office is not a single point of failure and employees can work from anywhere.
- Invest heavily in automation for builds, tests, and deployments from the very beginning.
- Ensure developers can run the entire tech stack locally to support offline development and debugging.
- Integrate monitoring tools to broadcast system events and alerts directly into team communication channels.

## Questions this talk answers

- How can we design our infrastructure to support seamless remote work without relying on an office network?
- What automation practices are essential for enabling zero-friction deployments from home?
- How do we maintain team visibility and communication when engineers are working remotely?

## Technologies

Git, GitLab, Subversion, Jenkins, Nagios, Jira, Confluence, Google Docs

## Tags

automation, devops, infrastructure, remote work, team culture, tooling
