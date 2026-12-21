# Through the AI Glasses: Creating a Drawing Timelapse

- Speaker: [Gil Peled](/wiki/speakers/gil-peled.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=iitLKy_-RHk
- Transcript: [/transcripts/2026/16-iitLKy_-RHk.md](/transcripts/2026/16-iitLKy_-RHk.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [IoT](/wiki/topics/iot.md), [Mobile Development](/wiki/topics/mobile-development.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker describes how the engineering team solved a complex computer vision problem to create a drawing timelapse using AI-powered smart glasses. The project involved tracking a drawing process from first pencil stroke to final result under challenging conditions like low frame rates, camera movement, and visual clutter. By adopting an iterative approach and simplifying the problem geometrically rather than relying on complex pixel-level tracking, the team successfully built an on-device pipeline. The audience learns practical machine learning engineering strategies for tackling edge-device challenges and exotic domain problems.

## Key points

- [0:15](https://www.youtube.com/watch?v=iitLKy_-RHk&t=15s) The speaker introduces the challenge of building a computer vision solution to capture drawing timelapses using wearable AI glasses.
- [3:06](https://www.youtube.com/watch?v=iitLKy_-RHk&t=186s) Integration with Meta Ray-Ban AI glasses introduced constraints such as a vertical perspective, low resolution, and a 1 frame-per-second limit.
- [6:56](https://www.youtube.com/watch?v=iitLKy_-RHk&t=416s) The technical challenge involved tracking a moving, dynamically created target that is frequently occluded by the user's hand while background noise like reference drawings is present.
- [10:49](https://www.youtube.com/watch?v=iitLKy_-RHk&t=649s) The team initially used semantic segmentation models like Unet++ starting with specialists per drawing type, moving from narrow to general.
- [11:49](https://www.youtube.com/watch?v=iitLKy_-RHk&t=709s) An initial attempt at image registration failed because users move and rotate the paper while drawing.
- [14:36](https://www.youtube.com/watch?v=iitLKy_-RHk&t=876s) Training models on a massive dataset of children's drawings provided a strong baseline, which was then improved using negative examples from actual smart glasses sessions.
- [20:20](https://www.youtube.com/watch?v=iitLKy_-RHk&t=1220s) For stabilization, the team bypassed pixel-level vector flows and instead decomposed the problem into orientation, center position, and scale using Kalman filters.
- [23:22](https://www.youtube.com/watch?v=iitLKy_-RHk&t=1402s) The entire pipeline runs in real-time and entirely on-device, ensuring user privacy and bypassing backend complexity.

## Takeaways

- Start with narrow models and iterate toward general solutions as you gather domain-specific data.
- Utilize negative examples to train models to ignore background noise and irrelevant objects.
- Simplify complex multidimensional problems by breaking them down into separate geometric properties handled by classic filters like Kalman filters.

## Questions this talk answers

- How do you track a dynamically changing target in computer vision when it is actively being created?
- What strategies can be used to handle camera jitter and low frame rates on edge wearable devices?
- How can you effectively filter out background noise and unwanted visual elements in real-time video streams?

## Technologies

Meta Ray-Ban AI Glasses, Apple Vision Pro, Galaxy XR, Unet++

## Tags

augmented reality, computer vision, edge ai, image segmentation, machine learning, mobile development
