# Hardware/software co-design - what does it mean from the software perspective?

- Speaker: [Anat Heilper](/wiki/speakers/anat-heilper.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=gPBwtckdHL4
- Transcript: [/transcripts/2022/24-gPBwtckdHL4.md](/transcripts/2022/24-gPBwtckdHL4.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Performance](/wiki/topics/performance.md), [Architecture](/wiki/topics/architecture.md), [Machine Learning](/wiki/topics/machine-learning.md), [IoT](/wiki/topics/iot.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores hardware-software co-design from a software engineering perspective, focusing on the challenges and processes of building specialized processing hardware. The speaker explains the different types of processors, such as CPUs, GPUs, FPGAs, and ASICs, and the strict constraints involved in hardware manufacturing. The audience learns how holistic planning and early simulation allow hardware and software to be developed together successfully.

## Key points

- [0:11](https://www.youtube.com/watch?v=gPBwtckdHL4&t=11s) The speaker introduces hardware-software co-design from a software perspective and outlines the core topics of the talk.
- [3:29](https://www.youtube.com/watch?v=gPBwtckdHL4&t=209s) Processors are categorized into four main types—CPUs, GPUs, FPGAs, and ASICs—each offering different trade-offs in flexibility, cost, and efficiency.
- [6:44](https://www.youtube.com/watch?v=gPBwtckdHL4&t=404s) Hardware development differs fundamentally from software because physical manufacturing requires rigid timelines and carries massive financial risks for mistakes.
- [9:59](https://www.youtube.com/watch?v=gPBwtckdHL4&t=599s) Modern development has shifted left, allowing hardware and software to be designed concurrently using advanced simulations and FPGAs.
- [12:08](https://www.youtube.com/watch?v=gPBwtckdHL4&t=728s) The definition and specification phase is critical because poor architectural choices early on can doom the entire project.
- [14:28](https://www.youtube.com/watch?v=gPBwtckdHL4&t=868s) Architects must evaluate multiple trade-offs including hardware constraints, software ease of use, backward compatibility, validation, and performance.
- [19:47](https://www.youtube.com/watch?v=gPBwtckdHL4&t=1187s) A real-world case study highlights how architectural decisions around scalability and multi-card communication require balancing hardware and software responsibilities.

## Takeaways

- Involve software considerations early in the hardware design process to avoid costly redesigns.
- Use software simulations and FPGAs to test and integrate features before physical silicon is manufactured.
- Balance performance gains against development complexity and manufacturing risks when choosing where to implement features.

## Questions this talk answers

- How does hardware-software co-design differ from traditional software development workflows?
- What are the trade-offs between implementing a feature in software versus dedicated hardware?
- How can engineering teams mitigate the risks of hardware manufacturing delays and bugs?

## Technologies

Linux, TensorFlow

## Tags

architecture, deep learning, embedded systems, hardware-software co-design, performance, scalability
