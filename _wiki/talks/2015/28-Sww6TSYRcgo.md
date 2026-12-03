# Magneto - taking our Automated Testing to the next level

- Speaker: [Ran Ben Aharon](/wiki/speakers/ran-ben-aharon.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=Sww6TSYRcgo
- Transcript: [/transcripts/2015/28-Sww6TSYRcgo.md](/transcripts/2015/28-Sww6TSYRcgo.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Testing](/wiki/topics/testing.md), [Mobile Development](/wiki/topics/mobile-development.md), [DevOps](/wiki/topics/devops.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces Magneto, an open-source testing framework developed to address the pain points of mobile test automation. The talk highlights common challenges such as flaky tests, poor integration into the release flow, and lack of trust from developers. Magneto leverages Python and interacts directly with Android's UI Automator to provide reliable, fast, and asynchronous UI and log testing. Ultimately, the speaker demonstrates how the framework integrates into CI pipelines and offers rich reporting with screenshots, videos, and logs.

## Key points

- [1:27](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=87s) The speaker introduces Magneto, an internal framework built as a safety net for an Android launcher app.
- [6:19](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=379s) The biggest struggle in mobile automation is gaining the development team's trust and cooperation.
- [7:29](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=449s) Unreliable tests, separation from the release flow, poor visibility, and cumbersome tools lead to developer distrust.
- [9:02](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=542s) Tests must live in the same repository as the product code to ensure they evolve alongside new features.
- [14:37](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=877s) Magneto allows running tests easily via command-line tools using Python and pytest.
- [19:56](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=1196s) Magneto solves asynchronous timing issues by providing built-in wait functions for UI elements and log entries.
- [22:57](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=1377s) Failed tests automatically generate rich artifacts including logcats, UI hierarchies, screenshots, and videos.
- [28:38](https://www.youtube.com/watch?v=Sww6TSYRcgo&t=1718s) The interactive mode allows developers to execute commands directly on the connected device for easier debugging.

## Takeaways

- Keep automation tests in the same code repository as the application to prevent them from breaking during feature development.
- Avoid arbitrary sleep timers in tests; instead, use explicit wait conditions for elements, state changes, or log outputs.
- Provide rich debugging artifacts like video recordings and logcats on test failure to maintain developer trust.

## Questions this talk answers

- How can we build trust between developers and the QA automation team?
- How do we handle flaky tests caused by asynchronous UI rendering and network requests?
- What is the best way to structure test reporting so developers can quickly debug failures?

## Technologies

Python, Android, Appium, Robotium, Espresso, Jenkins

## Tags

android testing, ci cd, mobile automation, open source, python, test reliability
