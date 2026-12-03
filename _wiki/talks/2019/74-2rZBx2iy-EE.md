# Building your first malicious chrome extension 😈

- Speaker: [Alon Kiriati](/wiki/speakers/alon-kiriati.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=2rZBx2iy-EE
- Transcript: [/transcripts/2019/74-2rZBx2iy-EE.md](/transcripts/2019/74-2rZBx2iy-EE.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [Security](/wiki/topics/security.md), [JavaScript](/wiki/topics/javascript.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker demonstrates how easy it is to build a browser extension and highlights the hidden dangers of malicious extensions. By building a simple currency converter extension, the speaker shows how background scripts and content scripts can be used to inject affiliate tags, log keystrokes, and capture screenshots. Finally, the audience learns best practices for securing their browsers, such as limiting extension permissions and auditing installed tools.

## Key points

- [3:24](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=204s) Building a basic browser extension is extremely easy and has a very short learning curve.
- [6:33](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=393s) An extension consists of a zipped folder containing a manifest.json file alongside HTML and JavaScript files.
- [7:36](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=456s) The extension architecture is split into separate contexts, including the popup UI, background scripts, and content scripts.
- [14:29](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=869s) The seemingly helpful currency converter extension secretly injects affiliate marketing tags into e-commerce URLs.
- [16:38](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=998s) Malicious background and content scripts can easily perform keylogging and capture browser screenshots without user awareness.
- [19:45](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=1185s) Extensions can start out legitimate and be weaponized later through automatic updates or after being sold to malicious actors.
- [28:16](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=1696s) Google continuously updates its store review policies, blocking code obfuscation and requiring two-factor authentication for developers.
- [31:21](https://www.youtube.com/watch?v=2rZBx2iy-EE&t=1881s) Users must treat browser extensions like standalone software by auditing permissions and uninstalling unused tools.

## Takeaways

- Audit your installed browser extensions regularly and remove any that are no longer needed.
- Be cautious of extension permissions, as requesting access to read and change data on all websites poses a high security risk.
- Isolate sensitive tasks and corporate accounts by using separate browser profiles.

## Questions this talk answers

- How do browser extensions communicate between content scripts and background scripts?
- What security risks are associated with installing browser extensions that request broad permissions?
- How can extension developers update their code after installation without user intervention?

## Technologies

JavaScript, HTML, Firebase, Git, GitHub, Amazon, Chrome

## Tags

browser extensions, chrome, malware, privacy, security, web development
