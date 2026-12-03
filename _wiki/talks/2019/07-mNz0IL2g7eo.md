# How to Reach the Moon

- Speaker: [Yoav Landsman](/wiki/speakers/yoav-landsman.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=mNz0IL2g7eo
- Transcript: [/transcripts/2019/07-mNz0IL2g7eo.md](/transcripts/2019/07-mNz0IL2g7eo.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [IoT](/wiki/topics/iot.md), [Testing](/wiki/topics/testing.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares the behind-the-scenes story of building and launching a historic robotic lunar mission on a tight budget. The talk covers the engineering challenges of designing a lightweight spacecraft, navigating radiation belts, and managing continuous software anomalies during deep space operations. Despite crashing upon landing, the mission achieved unprecedented milestones and captured global attention. Audience members learn about resource-constrained aerospace engineering, iterative navigation strategies, and the complexities of interplanetary flight.

## Key points

- [1:09](https://www.youtube.com/watch?v=mNz0IL2g7eo&t=69s) The speaker discusses an international private lunar competition where their nonprofit team became the only private group to successfully launch and reach the Moon.
- [25:50](https://www.youtube.com/watch?v=mNz0IL2g7eo&t=1550s) The spacecraft evolved from an initial target weight of 40 kg to nearly 600 kg fully fueled to accommodate commercial launch requirements.
- [27:56](https://www.youtube.com/watch?v=mNz0IL2g7eo&t=1676s) Because launching directly to the Moon is cost-prohibitive for small payloads, the spacecraft relied on ridesharing with commercial communications satellites.
- [39:27](https://www.youtube.com/watch?v=mNz0IL2g7eo&t=2367s) Pre-launch environmental testing in vacuum chambers and mechanical shakers is critical to ensure hardware can survive harsh launch vibrations and thermal swings.
- [41:55](https://www.youtube.com/watch?v=mNz0IL2g7eo&t=2515s) The mission used an innovative orbital transfer strategy, gradually raising Earth orbits using engine burns instead of a direct injection trajectory to save fuel.
- [43:02](https://www.youtube.com/watch?v=mNz0IL2g7eo&t=2582s) Passing repeatedly through Earth's radiation belts caused unexpected computer reboots, requiring the team to patch software dynamically in flight.
- [44:08](https://www.youtube.com/watch?v=mNz0IL2g7eo&t=2648s) During the final landing sequence, a sensor glitch triggered an emergency reboot that disabled the main engine and led to a high-speed impact with the lunar surface.

## Takeaways

- Use iterative orbital maneuvers and incremental burns to reach distant destinations efficiently with limited fuel.
- Design robust software recovery mechanisms and remote patching pipelines for deep-space hardware where physical access is impossible.
- Collaborate with international agencies and leverage existing global networks to solve critical tracking and communication bottlenecks.

## Questions this talk answers

- How can you design autonomous software that survives unexpected computer reboots during critical propulsion maneuvers?
- What strategies can be used to optimize fuel consumption and trajectory planning when launching as a secondary payload on commercial rockets?

## Technologies

GPS

## Tags

aerospace engineering, embedded systems, hardware testing, resilience, software updates, space missions
