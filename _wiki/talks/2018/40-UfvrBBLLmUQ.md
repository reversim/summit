# The Hall of shame

- Speaker: [Sohar Sacks](/wiki/speakers/sohar-sacks.md), [Ido Viron](/wiki/speakers/ido-viron.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=UfvrBBLLmUQ
- Transcript: [/transcripts/2018/40-UfvrBBLLmUQ.md](/transcripts/2018/40-UfvrBBLLmUQ.md)
- Language: Hebrew and English · Type: session · Level: general
- Topics: [Debugging](/wiki/topics/debugging.md), [Cloud Computing](/wiki/topics/cloud.md), [DevOps](/wiki/topics/devops.md), [Developer Experience](/wiki/topics/developer-experience.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk is a humorous event where software engineers share their most embarrassing and catastrophic production blunders and operational mistakes. The speakers recount stories involving accidental data deletion, configuration errors, and major system outages caused by simple typos. Ultimately, the audience learns to laugh at failure, understand that mistakes happen to everyone, and appreciate the importance of robust safety measures.

## Key points

- [3:08](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=188s) The speaker accidentally released a whitelisted IP address in Amazon, causing a night of failed transactions and critical downtime for the company.
- [8:35](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=515s) A developer attempting their first Git push included an accidental space in the command, which inadvertently deleted the main production branch.
- [12:52](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=772s) While trying to clean malware off a family member's computer via TeamViewer, the speaker accidentally removed the wireless network driver and broke the connection.
- [19:17](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=1157s) A young military recruit operating a heavy tractor drove too fast, raised the bucket, and slammed into the ground, shattering the windshield.
- [22:24](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=1344s) Running a recursive delete command with sudo privileges led to the accidental deletion of critical files outside the intended target directory.
- [25:37](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=1537s) An automated machine learning classification system suffered from positive feedback loops, causing categorization topics to drift completely off course.
- [34:16](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=2056s) A performance optimization script inadvertently failed to clean a hidden form, causing multi-million dollar banking transactions to route randomly to incorrect accounts.
- [41:53](https://www.youtube.com/watch?v=UfvrBBLLmUQ&t=2513s) A student learning cloud infrastructure accidentally committed AWS API keys to GitHub, spinning up hundreds of expensive instances and racking up huge costs.

## Takeaways

- Always double-check commands and parameters before running destructive operations like rm -rf or Git pushes.
- Implement strict access controls, secrets management, and automated guardrails to prevent accidental credential leaks and production drops.
- Foster a blameless culture that encourages transparency and learning from operational failures.

## Questions this talk answers

- How can teams prevent accidental deletion of production branches and databases?
- What are the best practices for handling cloud credentials to avoid public exposure on GitHub?
- How do automated classification systems fail when feedback loops are introduced?

## Technologies

Git, AWS, Python, Internet Explorer, Linux

## Tags

aws, devops, git, machine learning, postmortems, production incidents, security
