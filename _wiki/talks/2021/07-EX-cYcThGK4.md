# What If I Told You, You're Only Using Half of Your Chip

- Speaker: [Barak Yoresh](/wiki/speakers/barak-yoresh.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=EX-cYcThGK4
- Transcript: [/transcripts/2021/07-EX-cYcThGK4.md](/transcripts/2021/07-EX-cYcThGK4.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Performance](/wiki/topics/performance.md), [Game Development](/wiki/topics/game-development.md), [Infrastructure](/wiki/topics/infrastructure.md), [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explains how mobile applications can leverage the GPU for heavy parallel computations beyond traditional graphics rendering, focusing on general-purpose GPU programming or GPGPU. Using image blurring as a practical example, the speaker details how the GPU architecture differs from the CPU and why it excels at tasks requiring massive parallelism. The audience learns the core concepts of GPU pipelines, including vertices, fragments, and shaders, and how to apply them to achieve real-time performance. Ultimately, listeners discover how to tap into unused hardware capabilities to dramatically speed up computationally intensive operations.

## Key points

- [1:15](https://www.youtube.com/watch?v=EX-cYcThGK4&t=75s) Image blurring is a computationally expensive operation that requires calculating color averages across a kernel window for every pixel in an image.
- [3:30](https://www.youtube.com/watch?v=EX-cYcThGK4&t=210s) Processing high-resolution images at 60 frames per second for interactive mobile experiences results in billions of operations per second, which is solved by using the GPU.
- [8:01](https://www.youtube.com/watch?v=EX-cYcThGK4&t=481s) While CPUs feature a few powerful cores for diverse multi-threaded tasks, GPUs contain hundreds of simpler cores that execute the same instructions simultaneously.
- [9:02](https://www.youtube.com/watch?v=EX-cYcThGK4&t=542s) Developing for the GPU requires a parallel mindset where each pixel or data point is processed independently without relying on the results of neighboring computations.
- [13:24](https://www.youtube.com/watch?v=EX-cYcThGK4&t=804s) GPGPU adapts hardware designed for graphics to solve unrelated parallel problems by understanding four key concepts: textures, vertices, fragments, and shaders.
- [15:34](https://www.youtube.com/watch?v=EX-cYcThGK4&t=934s) The GPU rendering pipeline processes geometry through vertex shaders, rasterization, and fragment shaders to produce the final output on a screen or a texture.
- [21:11](https://www.youtube.com/watch?v=EX-cYcThGK4&t=1271s) Implementing an image blur filter on a GPU involves writing a fragment shader that samples neighboring pixels from a source texture using a kernel loop.
- [24:25](https://www.youtube.com/watch?v=EX-cYcThGK4&t=1465s) Developers can implement GPU and GPGPU solutions using established APIs and frameworks such as OpenGL, Vulkan, Metal, WebGL, OpenCL, and CUDA.

## Takeaways

- Identify highly parallel problems in your applications where individual tasks do not depend on each other.
- Utilize GPGPU techniques to offload heavy computational workloads from the CPU to the GPU for real-time performance.
- Structure your GPU code to avoid conditional branching and 'if' statements to maintain optimal hardware execution speed.
- Choose the appropriate graphics and compute APIs based on your target platform, such as Metal for Apple devices or Vulkan and OpenGL for cross-platform and mobile.

## Questions this talk answers

- When should a developer choose to offload a task from the CPU to the GPU?
- How do vertex shaders and fragment shaders work together in a GPU rendering pipeline?
- What are the best practices for writing efficient shader code and avoiding performance bottlenecks like conditional branching?

## Technologies

OpenGL, Vulkan, Metal, WebGL, OpenCL, CUDA

## Tags

gpu programming, hardware acceleration, image processing, mobile development, parallel computing, performance optimization
