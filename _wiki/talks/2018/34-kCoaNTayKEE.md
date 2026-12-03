# Web security

- Speaker: [Ran Bar Zik](/wiki/speakers/ran-bar-zik.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=kCoaNTayKEE
- Transcript: [/transcripts/2018/34-kCoaNTayKEE.md](/transcripts/2018/34-kCoaNTayKEE.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [JavaScript](/wiki/topics/javascript.md), [Testing](/wiki/topics/testing.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores fundamental web security concepts through accessible examples, demonstrating how vulnerabilities like code injection and cross-site scripting occur. The main argument is that understanding basic hacking principles helps developers write significantly more robust and secure applications. Through live demonstrations, the audience learns how dangerous insecure string evaluation and lack of sanitization can be, and how to prevent them.

## Key points

- [2:15](https://www.youtube.com/watch?v=kCoaNTayKEE&t=135s) The speaker humorously warns about the legal consequences of unauthorized website hacking under the computer law.
- [4:16](https://www.youtube.com/watch?v=kCoaNTayKEE&t=256s) Developers should learn hacking not to break things, but to understand how to build resilient applications.
- [8:18](https://www.youtube.com/watch?v=kCoaNTayKEE&t=498s) The speaker introduces server-side code injection vulnerabilities, demonstrating how using eval with user input compromises the server.
- [14:26](https://www.youtube.com/watch?v=kCoaNTayKEE&t=866s) Static code analysis tools should be integrated into the build process to catch dangerous constructs like eval automatically.
- [16:31](https://www.youtube.com/watch?v=kCoaNTayKEE&t=991s) Command injection occurs when applications insecurely execute strings as operating system commands.
- [19:37](https://www.youtube.com/watch?v=kCoaNTayKEE&t=1177s) Validation and sanitization are essential defenses to ensure untrusted user input never reaches the core application safely.
- [23:44](https://www.youtube.com/watch?v=kCoaNTayKEE&t=1424s) Cross-site scripting (XSS) remains prevalent and dangerous, allowing attackers to execute arbitrary scripts in victims' browsers.

## Takeaways

- Always incorporate static code analysis into your build pipeline to catch dangerous functions like eval.
- Treat all incoming user data as untrusted by applying strict validation and sanitization.
- Avoid using regular expressions for complex tasks like email validation and rely on tested validation libraries instead.

## Questions this talk answers

- How can I prevent server-side code injection when dealing with dynamic string evaluation?
- What is the difference between input validation and sanitization, and when should I use each?
- How do stored and reflected XSS vulnerabilities differ, and what are the best ways to mitigate them?

## Technologies

JavaScript, Node.js, Express, PHP, Python, Go, Visual Studio Code

## Tags

code injection, input validation, javascript, static analysis, web security, xss
