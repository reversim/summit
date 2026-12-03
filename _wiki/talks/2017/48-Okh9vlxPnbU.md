# Augmented Reality in Reality

- Speaker: [Bar Fingerman](/wiki/speakers/bar-fingerman.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=Okh9vlxPnbU
- Transcript: [/transcripts/2017/48-Okh9vlxPnbU.md](/transcripts/2017/48-Okh9vlxPnbU.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Mobile Development](/wiki/topics/mobile-development.md), [UX Design](/wiki/topics/ux-design.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares how augmented reality was integrated into a mobile app to solve a daily operational challenge in retail data collection. By utilizing native mobile AR frameworks, the app provides real-time visual feedback on multi-perspective panoramic photos taken in supermarkets. This prevents data errors like missed overlaps before images are sent to server-side algorithms. The audience learns about bridging the gap between advanced computer vision capabilities and practical business needs using existing mobile hardware.

## Key points

- [0:10](https://www.youtube.com/watch?v=Okh9vlxPnbU&t=10s) The speaker introduces the company's domain in retail data collection and the challenge of capturing wide shelves using mobile devices.
- [3:22](https://www.youtube.com/watch?v=Okh9vlxPnbU&t=202s) Standard panoramic photos fail to capture enough detail at the edges, necessitating a multi-perspective photo stitching approach.
- [8:42](https://www.youtube.com/watch?v=Okh9vlxPnbU&t=522s) Augmented reality is introduced as an operational tool to display real-time visual feedback of captured photos directly onto physical store shelves.
- [10:54](https://www.youtube.com/watch?v=Okh9vlxPnbU&t=654s) The mechanics of mobile AR are explained, highlighting device tracking and point clouds to understand physical topography.
- [14:13](https://www.youtube.com/watch?v=Okh9vlxPnbU&t=853s) Basic surface detection is utilized out-of-the-box, while custom algorithms are built to detect vertical planes like walls.
- [17:23](https://www.youtube.com/watch?v=Okh9vlxPnbU&t=1043s) An alternative high-end platform with dedicated depth-sensing hardware is discussed and compared against standard mobile AR frameworks.
- [20:55](https://www.youtube.com/watch?v=Okh9vlxPnbU&t=1255s) The speaker concludes that modern mobile AR has reached a level of maturity that allows developers to successfully ship production-ready features to millions of users.

## Takeaways

- Use augmented reality to provide real-time visual feedback and prevent data collection errors in mobile field applications.
- Combine built-in surface detection with custom heuristics when standard SDKs lack domain-specific geometry recognition like wall detection.
- Weigh the superior scanning capabilities of specialized depth-sensing hardware against the mass market availability of standard mobile AR frameworks.

## Questions this talk answers

- How can mobile augmented reality improve data collection accuracy in the field?
- What are the practical limitations of using standard monocular camera AR frameworks compared to dedicated depth-sensing hardware?
- How do you process point cloud data to detect vertical planes like walls for spatial interaction?

## Technologies

iOS, Android, ARKit, ARCore

## Tags

augmented reality, computer vision, image processing, mobile development, retail, user experience
