# Progressive Web Applications and an Offline First Mentality

- Speaker: [Omer Goldberg](/wiki/speakers/omer-goldberg.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=6JEjnxlwNuM
- Transcript: [/transcripts/2018/12-6JEjnxlwNuM.md](/transcripts/2018/12-6JEjnxlwNuM.md)
- Language: English · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [Mobile Development](/wiki/topics/mobile-development.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the capabilities and business case of Progressive Web Applications (PWAs), comparing mobile website reach with native app engagement. The talk demonstrates how modern web APIs bridge this gap by enabling features like home screen installation, offline caching, and push notifications. Attendees learn how to progressively adopt these technologies to deliver faster, more engaging user experiences.

## Key points

- [0:11](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=11s) The speaker introduces Progressive Web Apps and highlights how modern web APIs are blurring the line between websites and native applications.
- [4:17](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=257s) Installing a PWA requires three core components: a web manifest, HTTPS, and a registered service worker.
- [9:32](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=572s) Service workers are event-driven web workers that run in the background and act as programmable network proxies.
- [12:04](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=724s) The service worker lifecycle consists of registration, installation, and activation phases.
- [14:11](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=851s) The cache API allows developers to programmatically manage responses for given requests using a JavaScript map structure.
- [16:18](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=978s) Various caching strategies such as cache-only, network-only, and hybrid approaches can be implemented depending on application requirements.
- [19:20](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=1160s) The web push API enables browser-based notifications previously restricted to native applications.
- [21:31](https://www.youtube.com/watch?v=6JEjnxlwNuM&t=1291s) Push notifications utilize browser push services, application server keys, and push subscriptions to deliver messages to users.

## Takeaways

- Adopt PWAs incrementally by leveraging individual web APIs according to your business needs rather than doing a complete rewrite.
- Use service workers and the cache API to implement offline-first strategies and reliable asset loading.
- Configure a web manifest to provide a native-like splash screen and home screen installation prompt for users.

## Questions this talk answers

- What are the minimum requirements to make a mobile website prompt users to install it as a PWA?
- How do service workers intercept network requests to enable offline caching strategies?
- How do you implement web push notifications using service workers and browser push services?

## Technologies

JavaScript, Chrome, Firefox, Safari, Opera

## Tags

caching, mobile web, offline first, push notifications, pwa, service workers, web apis
