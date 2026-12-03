# open source, JTLocalize - an iOS localization framework

- Speaker: [Matan Eilat](/wiki/speakers/matan-eilat.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=QbJCpbvxds4
- Transcript: [/transcripts/2015/14-QbJCpbvxds4.md](/transcripts/2015/14-QbJCpbvxds4.md)
- Language: Hebrew · Type: ignite · Level: intermediate
- Topics: [Mobile Development](/wiki/topics/mobile-development.md), [Developer Experience](/wiki/topics/developer-experience.md), [Productivity](/wiki/topics/productivity.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker presents JTLocalize, an open-source iOS localization framework developed to solve the cumbersome and fragmented nature of traditional app localization. Through a rhyming presentation, the speaker explains how the built-in iOS localization tools create excessive files and maintenance overhead. The talk highlights how the new framework simplifies translation tracking using a single file, diff scripts, and server-side updates. Ultimately, the audience learns how to streamline the internationalization workflow for mobile apps.

## Key points

- [0:00](https://www.youtube.com/watch?v=QbJCpbvxds4) The speaker introduces a game development startup that suddenly gained international downloads and faced localization challenges.
- [1:11](https://www.youtube.com/watch?v=QbJCpbvxds4&t=71s) The native iOS internationalization approach uses scattered files and macros like NSLocalizedString, which introduces infrastructure overhead.
- [2:22](https://www.youtube.com/watch?v=QbJCpbvxds4&t=142s) Managing multiple localized files manually leads to heavy human error, messy diffs, and difficult iteration tracking.
- [3:26](https://www.youtube.com/watch?v=QbJCpbvxds4&t=206s) The team decided to build and open-source their own framework to consolidate localization into a single, manageable file.
- [3:26](https://www.youtube.com/watch?v=QbJCpbvxds4&t=206s) A custom preparation script generates a pending diff file containing only the strings that changed since the last version.
- [4:35](https://www.youtube.com/watch?v=QbJCpbvxds4&t=275s) Translations can even be updated dynamically from a server, allowing for real-time fixes without pushing a new app version.
- [4:35](https://www.youtube.com/watch?v=QbJCpbvxds4&t=275s) The framework is distributed via CocoaPods for easy installation.

## Takeaways

- Consolidate localization assets into a single file to reduce maintenance friction.
- Use automated diff scripts to isolate only the newly changed strings that need translation.
- Leverage server-side updates to fix translation errors quickly without releasing a new app version.

## Questions this talk answers

- How can I manage iOS localization files more efficiently without dealing with scattered strings files?
- How does a diff-based approach simplify sending new text to translators?
- Can mobile app translations be updated dynamically without an app store release?

## Technologies

iOS, CocoaPods

## Tags

developer tools, ios, localization, mobile development, open source
