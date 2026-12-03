# How I became the world's first Quantum DevOps engineer

- Speaker: [Shahak Lahav](/wiki/speakers/shahak-lahav.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=D15eKbqqmDc
- Transcript: [/transcripts/2022/25-D15eKbqqmDc.md](/transcripts/2022/25-D15eKbqqmDc.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Algorithms](/wiki/topics/algorithms.md), [Performance](/wiki/topics/performance.md), [DevOps](/wiki/topics/devops.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the emerging field of quantum computing and discusses the unique engineering challenges involved in writing software for quantum hardware. The talk compares classical and quantum workflows, highlighting concepts like qubits, entanglement, quantum teleportation, and the complexities of debugging without traditional memory inspection. Ultimately, the speaker argues that advancing quantum computing requires heavy innovation in classical software engineering, infrastructure, and DevOps rather than just quantum physics expertise.

## Key points

- [1:18](https://www.youtube.com/watch?v=D15eKbqqmDc&t=78s) The speaker's company focuses on quantum software to fast-track quantum programming and bring it to modern software standards.
- [4:35](https://www.youtube.com/watch?v=D15eKbqqmDc&t=275s) Unlike classical computing where reading memory does not alter its state, reading quantum memory collapses qubits and changes their values.
- [7:58](https://www.youtube.com/watch?v=D15eKbqqmDc&t=478s) Key use cases for quantum computers include cryptography, true random number generation, chemistry, optimization, and quantum machine learning.
- [12:08](https://www.youtube.com/watch?v=D15eKbqqmDc&t=728s) Hardware constraints such as limited qubit count and high noise levels make quantum code development and optimization extremely difficult.
- [17:22](https://www.youtube.com/watch?v=D15eKbqqmDc&t=1042s) Due to quantum entanglement, memory management requires a reverse-computation process called uncomputation to safely release variables.
- [20:27](https://www.youtube.com/watch?v=D15eKbqqmDc&t=1227s) The non-cloning theorem prevents copying unknown qubit states, requiring hybrid algorithms and quantum teleportation techniques.
- [23:59](https://www.youtube.com/watch?v=D15eKbqqmDc&t=1439s) Debugging quantum code is challenging because standard breakpoints and print statements destroy quantum states, necessitating simulators and visualization tools.
- [28:17](https://www.youtube.com/watch?v=D15eKbqqmDc&t=1697s) Solving the bottlenecks of quantum computing relies on classical software solutions like high-level languages, compilers, and DevOps infrastructure.

## Takeaways

- Quantum programming requires dealing with hardware-level assembly and strict memory constraints due to noise and entanglement.
- Developers cannot rely on traditional debugging methods like breakpoints or memory inspection because reading quantum states alters them.
- Building scalable quantum applications heavily depends on classical software tools, compilers, and efficient hybrid architectures.

## Questions this talk answers

- How does quantum memory differ from classical RAM during read and write operations?
- What are the main strategies for debugging quantum code when standard breakpoints cannot be used?
- Why are classical software engineering and DevOps infrastructure crucial for the future of quantum computing?

## Technologies

Python, PyTorch, TensorFlow, AWS Bracket, Q#

## Tags

algorithms, compilers, devops, low level programming, quantum computing, software architecture
