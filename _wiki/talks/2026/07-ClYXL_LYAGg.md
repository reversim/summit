# From a Minute to a Second: Hardcore Engineering Behind Making Video Generation Fast

- Speaker: [Barak Yoresh](/wiki/speakers/barak-yoresh.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=ClYXL_LYAGg
- Transcript: [/transcripts/2026/07-ClYXL_LYAGg.md](/transcripts/2026/07-ClYXL_LYAGg.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Performance](/wiki/topics/performance.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the deep engineering challenges and optimization techniques required to make video generation models run significantly faster, reducing generation time from a minute down to a few seconds. The talk covers the internal mechanics of diffusion transformers and attention mechanisms, explaining why their quadratic complexity becomes a major performance bottleneck. Various hardware and software optimization strategies are then examined, including kernel compilation, quantization, and multi-GPU parallelization. Ultimately, the audience learns how understanding the underlying mechanics enables engineers to successfully accelerate heavy AI workloads without sacrificing output quality.

## Key points

- [4:11](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=251s) Video generation models rely on two foundational technologies: attention-based transformers and multi-step diffusion.
- [5:10](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=310s) Diffusion works by iteratively refining noise over multiple steps, treating the entire video tensor as a single block rather than individual frames.
- [6:06](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=366s) Attention mechanisms calculate interactions between every token, resulting in a quadratic complexity that consumes up to seventy percent of runtime at high resolutions.
- [9:51](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=591s) Optimizing matrix multiplication and streaming the softmax calculation mathematically reduces runtime without altering results.
- [13:37](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=817s) Generating video at half-resolution for most diffusion steps followed by a high-resolution refinement step drastically saves time.
- [15:30](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=930s) Compiler optimizations reduce overhead by fusing multiple GPU operations into single execution blocks.
- [18:22](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=1102s) Quantization reduces precision from sixteen bits down to lower bit rates to leverage specialized hardware instructions for faster execution.
- [25:20](https://www.youtube.com/watch?v=ClYXL_LYAGg&t=1520s) Scaling across multiple GPUs requires distributing attention heads rather than splitting sequence dimensions due to global token dependencies.

## Takeaways

- Profile and measure every optimization because theoretical speedups do not always translate to practical gains or preserved quality.
- Target performance bottlenecks such as attention quadratic complexity by applying algorithmic approximations and specialized hardware modes.
- Combine multi-stage generation processes, like low-resolution base generation with high-resolution refinement, to save computational resources.

## Questions this talk answers

- How can the quadratic complexity of attention mechanisms be mitigated in high-resolution video generation models?
- What are the trade-offs between reducing precision via quantization and maintaining output video quality?
- How do you effectively distribute transformer workloads across multiple GPUs when global token visibility is required?

## Technologies

PyTorch, CUDA, NVIDIA

## Tags

ai inference, deep learning, diffusion models, gpu acceleration, performance optimization, transformers, video generation
