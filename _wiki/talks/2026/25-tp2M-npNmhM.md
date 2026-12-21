# Think Like a Hacker: Field Notes from Inside a Mobile App

- Speaker: [Yonatan Bergman](/wiki/speakers/yonatan-bergman.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=tp2M-npNmhM
- Transcript: [/transcripts/2026/25-tp2M-npNmhM.md](/transcripts/2026/25-tp2M-npNmhM.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Microservices](/wiki/topics/microservices.md), [Mobile Development](/wiki/topics/mobile-development.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker demonstrates how easy it is to perform reverse engineering on mobile applications using basic tools and local file inspection. Through examples from popular apps, the speaker reveals hidden credentials, CI/CD configurations, and test accounts accidentally bundled into production releases. The audience learns common attack vectors on mobile platforms, such as insecure deep links and webview vulnerabilities. Finally, the speaker explains defensive engineering practices, including server-side authorization checks and cryptographic verification mechanisms, to secure mobile apps against tampering.

## Key points

- [0:15](https://www.youtube.com/watch?v=tp2M-npNmhM&t=15s) Any mobile app downloaded to a phone is essentially a zip file that can be easily inspected using basic file explorers.
- [1:14](https://www.youtube.com/watch?v=tp2M-npNmhM&t=74s) Production apps sometimes accidentally bundle sensitive data, such as QA test accounts and internal configuration files.
- [4:04](https://www.youtube.com/watch?v=tp2M-npNmhM&t=244s) Reverse engineering decompiles application code, allowing attackers to discover hardcoded third-party API keys.
- [9:53](https://www.youtube.com/watch?v=tp2M-npNmhM&t=593s) Embedded webviews inside mobile apps can be exploited via deep links to trick users into entering sensitive information.
- [11:47](https://www.youtube.com/watch?v=tp2M-npNmhM&t=707s) Authentication flows using custom URL schemes are vulnerable to interception unless protected by mechanisms like PKCE and universal links.
- [15:49](https://www.youtube.com/watch?v=tp2M-npNmhM&t=949s) Attackers can intercept network traffic using man-in-the-middle proxies if certificate validation is misconfigured or compromised.
- [23:30](https://www.youtube.com/watch?v=tp2M-npNmhM&t=1410s) Runtime manipulation tools like Frida allow attackers to alter client-side UI logic, emphasizing the need for strict server-side validation.
- [26:26](https://www.youtube.com/watch?v=tp2M-npNmhM&t=1586s) App attestation frameworks like App Attest and Play Integrity help servers verify that requests originate from legitimate, unmodified app installations.

## Takeaways

- Always perform a security review and clean up debug files, configuration scripts, and hardcoded secrets before shipping mobile app releases.
- Never trust data or permissions validated solely on the client side; always enforce strict authorization checks on the server.
- Protect authentication flows and deep links using modern mechanisms such as universal links, PKCE, and app attestation services.

## Questions this talk answers

- How can I prevent hardcoded API keys and internal configuration files from leaking in production mobile builds?
- What are the best practices for securing mobile deep links and OAuth authentication flows against interception?
- How can my server verify that incoming API requests originate from a legitimate, untampered mobile application?

## Technologies

AWS, OpenAI, Android, iOS, JavaScript, Kotlin, Swift

## Tags

api security, app vulnerabilities, client-side security, cryptography, mobile security, reverse engineering
