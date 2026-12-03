# My Browser can be a Musical Instrument?

- Speaker: [Marik Shnitman](/wiki/speakers/marik-shnitman.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=BzkV-9pvpaA
- Transcript: [/transcripts/2022/08-BzkV-9pvpaA.md](/transcripts/2022/08-BzkV-9pvpaA.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Frontend](/wiki/topics/frontend.md), [JavaScript](/wiki/topics/javascript.md), [Performance](/wiki/topics/performance.md), [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker demonstrates how to turn a web browser into a musical instrument using the Web Audio API. The talk explains the fundamental concepts of sound, waveforms, frequency, and amplitude, and how these are processed programmatically. The audience learns how to create oscillators, apply audio filters, synthesize drum sounds, and perform sound analysis for audio visualization.

## Key points

- [0:11](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=11s) The speaker introduces the core question of whether a browser can become a musical instrument using the Web Audio API.
- [1:26](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=86s) Sound is explained physically as vibrations and waves that travel through molecules and are interpreted by the brain.
- [2:27](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=147s) Waveforms are described through three main components: frequency, amplitude, and wave type.
- [4:36](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=276s) The Web Audio API works by constructing a graph composed of connected audio nodes that perform specific operations.
- [7:54](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=474s) Basic sound synthesis is demonstrated using oscillators and gain nodes connected to the audio context destination.
- [11:05](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=665s) More complex sounds like a snare drum are created by combining white noise buffers, high-pass filters, and oscillators.
- [16:25](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=985s) Audio analysis is performed using analyzer nodes that implement the Fast Fourier Transform algorithm to extract frequency data.
- [17:28](https://www.youtube.com/watch?v=BzkV-9pvpaA&t=1048s) Microphone input can be captured via media devices and processed through the audio graph for real-time sound visualization.

## Takeaways

- Utilize the Web Audio API to synthesize and manipulate sounds directly in modern web browsers.
- Combine audio nodes such as oscillators, gain nodes, and filters to build complex sound effects like drum hits.
- Implement the Fast Fourier Transform using analyzer nodes to create real-time audio visualizations.

## Questions this talk answers

- How can I generate custom synthetic sounds using JavaScript in the browser?
- What is the difference between source nodes, processing nodes, and destination nodes in the Web Audio API?
- How do I analyze audio frequencies in real-time to create visualizer graphics?

## Technologies

Web Audio API, JavaScript

## Tags

audio processing, browser apis, frontend, javascript, sound synthesis, web audio api
