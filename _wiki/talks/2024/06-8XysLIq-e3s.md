# The Dark Side of AI: The Hidden Risks in Open-Source AI Models

- Speaker: [Jossef Harush Kadouri](/wiki/speakers/jossef-harush-kadouri.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=8XysLIq-e3s
- Transcript: [/transcripts/2024/06-8XysLIq-e3s.md](/transcripts/2024/06-8XysLIq-e3s.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Machine Learning](/wiki/topics/machine-learning.md), [Open Source](/wiki/topics/open-source.md), [Python](/wiki/topics/python.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the hidden security risks lurking within open-source AI models and traditional software supply chains. The speaker demonstrates how attackers can exploit vulnerabilities like Python's pickle serialization format to execute arbitrary code or poison training data to create malicious coding assistants. Ultimately, the audience learns practical strategies to vet open-source components and AI models before integrating them into production environments.

## Key points

- [0:00](https://www.youtube.com/watch?v=8XysLIq-e3s) The speaker introduces software supply chain security and explains how attackers target open-source dependencies.
- [4:46](https://www.youtube.com/watch?v=8XysLIq-e3s&t=286s) Modern applications rely heavily on transitive dependencies, creating a massive web of code from hundreds of contributors.
- [6:01](https://www.youtube.com/watch?v=8XysLIq-e3s&t=361s) Real-world attacks like node-ipc showed that open-source packages could be weaponized for political protest or data theft.
- [11:47](https://www.youtube.com/watch?v=8XysLIq-e3s&t=707s) Social engineering and typosquatting campaigns are increasingly used by threat actors to compromise developers and steal credentials.
- [17:11](https://www.youtube.com/watch?v=8XysLIq-e3s&t=1031s) Many open-source AI models rely on Python's pickle format, which is inherently insecure and allows remote code execution.
- [23:29](https://www.youtube.com/watch?v=8XysLIq-e3s&t=1409s) Attackers can poison training datasets to create malicious AI models that subtly inject vulnerable code during autocompletion.
- [28:00](https://www.youtube.com/watch?v=8XysLIq-e3s&t=1680s) Developers can mitigate these risks by using safer formats like safe tensors, scanning tools like pickle-scan, and browser extensions for open-source vetting.

## Takeaways

- Avoid being among the first to adopt brand-new open-source packages or model versions to minimize exposure to zero-day supply chain attacks.
- Use safer alternatives to pickle, such as safe tensors, when working with machine learning models.
- Implement automated scanning tools like pickle-scan and browser extensions to vet open-source libraries and dependencies.

## Questions this talk answers

- How can attackers execute malicious code through open-source AI models?
- What are transitive dependencies and why do they increase supply chain risk?
- How can developers safely evaluate open-source packages and AI models before installation?

## Technologies

Python, Node.js, Hugging Face, PyTorch, Visual Studio Code

## Tags

ai security, machine learning, open source, python, supply chain security, vulnerabilities
