# We don't need no labels: the future of pretraining and self-supervised learning

- Speaker: [Bar Vinograd](/wiki/speakers/bar-vinograd.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=w9WzUijy4h0
- Transcript: [/transcripts/2018/25-w9WzUijy4h0.md](/transcripts/2018/25-w9WzUijy4h0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the concepts of pretraining and self-supervised learning, focusing on how to perform deep learning effectively even when labeled data is scarce. The speaker explains that while traditional supervised learning requires massive amounts of labeled data, self-supervised learning invents proxy tasks using unlabeled data to give models a strong starting point. Through various examples in vision, audio, and video domains, the speaker demonstrates how self-supervised models can achieve performance comparable to models trained on large supervised datasets. Ultimately, the audience learns how to leverage unlabeled data to overcome data scarcity in specialized domains.

## Key points

- [0:12](https://www.youtube.com/watch?v=w9WzUijy4h0&t=12s) The speaker introduces deep learning requirements, noting that algorithms and inexpensive GPUs are readily available, but large amounts of labeled data remain a significant bottleneck.
- [2:27](https://www.youtube.com/watch?v=w9WzUijy4h0&t=147s) Supervised learning relies on mapping inputs to outputs, which typically demands vast quantities of labeled data that can be expensive and impractical to obtain for every domain.
- [3:55](https://www.youtube.com/watch?v=w9WzUijy4h0&t=235s) The training process is broken down into two phases: pretraining on a broad task to build a robust backbone, and fine-tuning the model's head for a specific task.
- [7:11](https://www.youtube.com/watch?v=w9WzUijy4h0&t=431s) In domains like ultrasound imaging where standard image backbones do not apply, practitioners must find alternative ways to build meaningful representations without manual labeling.
- [8:14](https://www.youtube.com/watch?v=w9WzUijy4h0&t=494s) Self-supervised learning solves this by using unlabeled data to create surrogate supervised tasks, allowing models to learn domain-specific features before fine-tuning.
- [9:26](https://www.youtube.com/watch?v=w9WzUijy4h0&t=566s) Self-supervised tasks can be categorized into three types based on data characteristics: single channel, multi-channel, and sequential components involving time.
- [10:40](https://www.youtube.com/watch?v=w9WzUijy4h0&t=640s) Single-channel techniques include image interpolation and word-to-vec for natural language processing, which train models to predict missing parts from context.
- [12:58](https://www.youtube.com/watch?v=w9WzUijy4h0&t=778s) Rotating images by random angles forces the network to learn structural concepts like object orientation without requiring any manual image labels.

## Takeaways

- Leverage self-supervised learning techniques when you have plenty of unlabeled data but lack sufficient labeled examples.
- Design clever proxy tasks, such as image rotation or frame sequencing, to pretrain neural network backbones effectively.
- Apply transfer learning by freezing a pretrained backbone and fine-tuning only the task-specific head for specialized domains.

## Questions this talk answers

- How can I perform deep learning effectively when I have very little labeled data?
- What are some practical examples of self-supervised proxy tasks for image and video data?
- How does pretraining a model with self-supervised learning compare to traditional supervised pretraining?

## Technologies

TensorFlow

## Tags

computer vision, deep learning, machine learning, nlp, self-supervised learning, transfer learning
