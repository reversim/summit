# Stranger Danger: Your Node.js Attack Surface Just Got Bigger

- Speaker: [Liran Tal](/wiki/speakers/liran-tal.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=Qa-UfhkflIM
- Transcript: [/transcripts/2021/30-Qa-UfhkflIM.md](/transcripts/2021/30-Qa-UfhkflIM.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md), [JavaScript](/wiki/topics/javascript.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the growing attack surface in Node.js applications, moving beyond custom business logic to examine risks in dependencies, containers, and the runtime environment. The speaker demonstrates live exploits including NoSQL injection, prototype pollution, cross-site scripting via vulnerable markdown packages, and remote code execution through image processing utilities. The audience learns how vulnerabilities propagate through transitive dependencies and why security best practices must cover the entire software supply chain. Ultimately, the speaker emphasizes that application security encompasses the entire infrastructure, not just the code written by the developer.

## Key points

- [0:11](https://www.youtube.com/watch?v=Qa-UfhkflIM&t=11s) The speaker introduces the topic of supply chain security in Node.js and the challenges of handling vulnerabilities in the ecosystem.
- [4:54](https://www.youtube.com/watch?v=Qa-UfhkflIM&t=294s) An examination of Express.js middleware reveals how NoSQL injection can occur when request bodies are parsed as JavaScript objects.
- [8:20](https://www.youtube.com/watch?v=Qa-UfhkflIM&t=500s) Statistics show that most Node packages are unmaintained and the vast majority of vulnerabilities stem from transitive dependencies.
- [11:50](https://www.youtube.com/watch?v=Qa-UfhkflIM&t=710s) Using a live demo, the speaker highlights a cross-site scripting vulnerability present in a popular markdown parsing package.
- [20:23](https://www.youtube.com/watch?v=Qa-UfhkflIM&t=1223s) The discussion shifts to containerization, highlighting common security pitfalls in Dockerfiles and base operating systems.
- [23:42](https://www.youtube.com/watch?v=Qa-UfhkflIM&t=1422s) A live demonstration shows how improper input validation in an image processing utility leads to remote code execution.
- [27:50](https://www.youtube.com/watch?v=Qa-UfhkflIM&t=1670s) The speaker explains how vulnerabilities in the Node.js runtime itself can expose applications to directory traversal attacks.

## Takeaways

- Audit transitive dependencies regularly, as most vulnerabilities exist outside of direct dependencies.
- Avoid relying on regular expressions or blacklists for input sanitization to prevent cross-site scripting.
- Secure Docker containers by minimizing base images, avoiding bad practices, and keeping runtimes updated.

## Questions this talk answers

- How do transitive dependencies introduce security risks into a Node.js application?
- Why are regular expressions insufficient for preventing cross-site scripting in user input?
- What steps can developers take to secure their Docker containers and Node.js runtimes?

## Technologies

Node.js, Express, MongoDB, Docker, ImageMagick, NPM

## Tags

code injection, docker, nodejs, security best practices, supply chain security, vulnerabilities
