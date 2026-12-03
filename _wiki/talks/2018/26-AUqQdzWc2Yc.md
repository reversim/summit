# Shifting Sec to the Left with Conjur Open Source

- Speaker: [Inbal Zilberman Kubovsky](/wiki/speakers/inbal-zilberman-kubovsky.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=AUqQdzWc2Yc
- Transcript: [/transcripts/2018/26-AUqQdzWc2Yc.md](/transcripts/2018/26-AUqQdzWc2Yc.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the critical importance of shifting security to the left by addressing secrets management from day one of software development. The talk highlights three core requirements for protecting secrets: authentication and authorization for both humans and machines, secret rotation, and auditing. To solve these challenges, the speaker introduces an open-source secrets management tool and demonstrates how it integrates seamlessly with applications without requiring code changes. Ultimately, developers learn how to reduce their attack vector and meet compliance standards efficiently.

## Key points

- [0:12](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=12s) The speaker shares a personal story of a product release delay caused by a critical security vulnerability involving hardcoded credentials.
- [1:15](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=75s) Three basic requirements for secrets management are introduced: secure authentication and authorization, especially for machine-to-machine communication.
- [2:15](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=135s) The second and third requirements are secret rotation to minimize the lifespan of exposed secrets, and comprehensive auditing for security forensics and compliance.
- [3:18](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=198s) Security is often patched on late in the development cycle, which disrupts workflows and leads to vulnerabilities.
- [4:20](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=260s) An open-source secrets management tool is presented, offering role-based access control, machine identity solutions, rotation mechanisms, and native integrations.
- [5:25](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=325s) A demo is set up using a Java Spring web application interacting with a database using traditional hardcoded environment variables.
- [6:27](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=387s) The security tool is configured using a YAML policy file to define hosts, secrets, and permissions.
- [8:27](https://www.youtube.com/watch?v=AUqQdzWc2Yc&t=507s) A companion CLI and execution wrapper tool injects secrets safely into environment variables at runtime without modifying application code.

## Takeaways

- Incorporate secrets management and security considerations from the very first day of the development lifecycle.
- Solve machine identity and authentication challenges by defining clear host and container attributes in security policies.
- Use runtime wrapper tools to inject secrets into environment variables securely without hardcoding or altering application source code.

## Questions this talk answers

- How can developers securely manage application secrets without hardcoding them or exposing them in environment variables?
- What are the best practices for authenticating non-human entities like microservices and containers?
- How can you implement secret rotation and auditing without rewriting existing application code?

## Technologies

Kubernetes, AWS, PCF, OpenShift, Ansible, Puppet, Chef, Jenkins, .NET, Java, Ruby, Go, Spring

## Tags

authentication, compliance, containers, devsecops, open source, secrets management, security
