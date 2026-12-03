# Mmm... smells like Chips!

- Speaker: [Diana Gastrin](/wiki/speakers/diana-gastrin.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=ib6Tz7JbRDs
- Transcript: [/transcripts/2022/54-ib6Tz7JbRDs.md](/transcripts/2022/54-ib6Tz7JbRDs.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [IoT](/wiki/topics/iot.md), [Infrastructure](/wiki/topics/infrastructure.md), [Productivity](/wiki/topics/productivity.md), [Startups](/wiki/topics/startups.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares their journey of building a hardware side project called "Fokimeter" to solve a smelly restroom issue at home. They explain the process of evolving the project from an Arduino starter kit prototype to a custom microcontroller-based device powered by a printed circuit board. Along the way, the speaker covers hardware components, data sheets, handling power constraints, coding in C, debouncing with hysteresis, and debugging. Ultimately, the audience learns how software engineering skills can be successfully applied to DIY hardware projects.

## Key points

- [1:32](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=92s) The speaker identifies a relatable daily problem of walking into a smelly restroom and decides to build a hardware solution.
- [3:57](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=237s) The solution, named Fokimeter, uses an air sensor to indicate the odor level in the restroom using green, orange, and red LEDs.
- [11:00](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=660s) The initial prototype is built using an Arduino starter kit, a methane sensor, a button, and LEDs on a breadboard.
- [23:10](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=1390s) To reduce size and cost, the project transitions to a smaller PIC microcontroller.
- [31:16](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=1876s) Power consumption issues are discovered when running the methane sensor on a 9-volt battery, leading to a shift to USB power.
- [38:01](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=2281s) Reading the hardware datasheet becomes essential for understanding chip pins and capabilities.
- [1:02:18](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=3738s) The project is finalized by designing a custom PCB using free software, ordering it from China, and assembling a 3D-printed enclosure.
- [1:03:39](https://www.youtube.com/watch?v=ib6Tz7JbRDs&t=3819s) Software techniques like hysteresis and moving averages are implemented to stabilize sensor readings and prevent LED flickering.

## Takeaways

- Apply software engineering problem-solving methodologies to tackle hardware projects.
- Read component datasheets carefully to understand hardware limitations and pin configurations.
- Use software algorithms like hysteresis and moving averages to filter out noisy sensor data.

## Questions this talk answers

- How can you transition a prototype from an Arduino breadboard to a custom PCB?
- How do you handle noisy sensor readings and prevent state flickering in embedded projects?
- What considerations are important when designing low-power hardware devices?

## Technologies

Arduino, Python

## Tags

arduino, embedded systems, hardware, iot, pcb design, side project
