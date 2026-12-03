# DevTools and Headless Chrome - The Automation Power-Couple

- Speaker: [Yonatan Mevorach](/wiki/speakers/yonatan-mevorach.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=vLvhilFjGq0
- Transcript: [/transcripts/2017/47-vLvhilFjGq0.md](/transcripts/2017/47-vLvhilFjGq0.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [Testing](/wiki/topics/testing.md), [Developer Experience](/wiki/topics/developer-experience.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker demonstrates how to leverage Headless Chrome and the Chrome DevTools Protocol to build advanced web automation tools beyond simple UI testing. The talk covers the evolution of headless browsers, the benefits of using Puppeteer for Node.js automation, and how to communicate directly with the DevTools Protocol. The audience learns how to build custom performance and code quality monitors, such as an unused CSS percentage calculator.

## Key points

- [1:00](https://www.youtube.com/watch?v=vLvhilFjGq0&t=60s) The speaker introduces Chrome DevTools as a powerful tool not just for debugging, but as a foundation for modern web automation.
- [4:22](https://www.youtube.com/watch?v=vLvhilFjGq0&t=262s) The limitations of traditional headless browsers like PhantomJS are discussed, paving the way for Headless Chrome introduced in version 59.
- [6:27](https://www.youtube.com/watch?v=vLvhilFjGq0&t=387s) The speaker introduces Puppeteer, a Node.js library by Google that provides a high-level API to control Headless Chrome.
- [13:05](https://www.youtube.com/watch?v=vLvhilFjGq0&t=785s) The architecture of Chrome DevTools is explained, showing that it is essentially a web application communicating with the browser via the DevTools Protocol over WebSockets.
- [18:16](https://www.youtube.com/watch?v=vLvhilFjGq0&t=1096s) The speaker demonstrates how to launch and control Headless Chrome manually using command-line flags and raw DevTools Protocol commands.
- [23:56](https://www.youtube.com/watch?v=vLvhilFjGq0&t=1436s) A practical use case is presented: building a custom script to measure and monitor unused CSS in a web application after simulating user interactions.

## Takeaways

- Use Headless Chrome and Puppeteer for reliable, modern web automation instead of outdated tools like PhantomJS.
- Leverage the Chrome DevTools Protocol to build custom automation and monitoring tools tailored to your application's unique needs.
- Combine generic automation wrappers with custom interaction scripts to test specific user experiences and performance metrics.

## Questions this talk answers

- How can I automate browser interactions without needing a visible graphical user interface?
- What is the difference between using Puppeteer and interacting directly with the Chrome DevTools Protocol?
- How can I programmatically measure unused CSS in my web application during automated user flows?

## Technologies

Chrome, Headless Chrome, Chrome DevTools, Node.js, Puppeteer, PhantomJS, Firefox, Selenium, JavaScript, HTML, CSS

## Tags

css coverage, dev tools protocol, headless chrome, performance, puppeteer, testing, web automation
