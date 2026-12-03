# Developers as a Malware Distribution Vehicle

- Speaker: [Danny Grander](/wiki/speakers/danny-grander.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=PH5C-oDvZyw
- Transcript: [/transcripts/2019/35-PH5C-oDvZyw.md](/transcripts/2019/35-PH5C-oDvZyw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Software Engineering](/wiki/topics/software-engineering.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how software developers and their tools are frequently targeted and used as vehicles for malware distribution. The speaker walks through several historical and modern supply chain attacks, including compromised development environments, typosquatting in package managers, and leaked credentials. Finally, the speaker provides practical advice on how organizations and developers can protect themselves against these vectors.

## Key points

- [1:14](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=74s) The speaker introduces XcodeGhost, a malicious version of Apple's IDE distributed in China that injected malware into hundreds of legitimate applications.
- [4:27](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=267s) Older compilation attacks like the Delphi Trojan Induk demonstrate that compromised development environments have a long history.
- [5:34](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=334s) Ken Thompson's classic 1984 paper 'Reflections on Trusting Trust' proved how difficult it is to detect a backdoored compiler.
- [8:44](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=524s) Typosquatting attacks in package managers like NPM trick developers into installing malicious packages that exfiltrate environment variables.
- [15:10](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=910s) Compromised maintainer accounts on NPM allowed attackers to publish malicious versions of popular libraries designed to steal authentication tokens.
- [16:12](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=972s) Attackers successfully injected malicious code into a popular open-source library specifically to target cryptocurrency wallet build environments.
- [19:42](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=1182s) Developers accidentally leaking API tokens and cloud storage credentials in private or public code repositories can lead to major data breaches.
- [21:45](https://www.youtube.com/watch?v=PH5C-oDvZyw&t=1305s) Mitigation strategies include automating security controls, using password managers, enabling multi-factor authentication, and running bug bounty programs.

## Takeaways

- Always use a password manager and enforce multi-factor authentication across all developer accounts and services.
- Implement automated secret scanning to prevent API keys and cloud credentials from being committed to code repositories.
- Regularly scan third-party dependencies and open-source packages for known vulnerabilities and malicious code.

## Questions this talk answers

- How can developers protect their build pipelines from compromised open-source dependencies?
- What are the best ways to prevent accidental leakage of API tokens and credentials in source code?
- How do attackers leverage package manager registries to distribute malware to developers?

## Technologies

Xcode, iOS, Delphi, C, Go, NPM, JavaScript, Ruby, Python, Docker, AWS, Node.js

## Tags

best practices, dependencies, malware, open source, security, supply chain security
