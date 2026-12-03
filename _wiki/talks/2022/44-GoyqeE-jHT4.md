# Follow Your Gut - AI for Depth Estimation in GI Endoscopy

- Speaker: [Erez Posner](/wiki/speakers/erez-posner.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=GoyqeE-jHT4
- Transcript: [/transcripts/2022/44-GoyqeE-jHT4.md](/transcripts/2022/44-GoyqeE-jHT4.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the application of artificial intelligence to estimate depth and camera location during colonoscopy procedures in order to create 3D maps of the colon. Since the required depth data is not provided by the medical camera, the speaker's team developed a hybrid development approach combining synthetic data generation and self-supervised neural networks. The speaker explains how iterative analysis of data gaps versus model assumptions helps optimize resource allocation between data engineering and model tuning. Ultimately, this technology provides doctors with real-time feedback and navigation aids to improve tissue coverage and reduce missed polyp rates.

## Key points

- [2:20](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=140s) Colonoscopy is crucial for detecting colorectal cancer, but doctors frequently miss polyps because they must navigate a flexible tube through the colon while viewing only a small portion at a time.
- [5:40](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=340s) Constructing a 3D model of the colon requires two main ingredients: depth images and camera localization data.
- [7:41](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=461s) Because the specialized endoscope camera only provides standard color images, neural networks must be trained to predict depth and camera trajectory.
- [8:43](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=523s) The speaker contrasts traditional model-centric AI development with the data-centric approach proposed by industry leaders.
- [12:48](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=768s) The team implements a hybrid approach, using unlabeled real data with self-supervised networks and synthetic data for validation, deciding iteratively whether to improve the data or the model based on performance gaps.
- [16:52](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=1012s) To overcome the scarcity of diverse real-world medical training data, the team built a procedural pipeline using CT scans and geometry manipulation to generate rich synthetic colon variations.
- [19:24](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=1164s) Self-supervised training assumptions break down in medical imaging due to perspective-dependent tissue lighting changes, requiring specialized adaptation loss functions borrowed from face recognition.
- [22:32](https://www.youtube.com/watch?v=GoyqeE-jHT4&t=1352s) Instead of a confusing 3D model, the final user interface presents a flattened 2D projection of the colon with a green indicator and a compass to help doctors track coverage in real time.

## Takeaways

- Combine data-centric and model-centric AI development into a hybrid methodology guided by performance gap analysis.
- Use procedural pipelines to generate synthetic data and geometric variations when real-world data is scarce or heavily restricted by regulations.
- Adapt standard self-supervised computer vision loss functions when domain-specific challenges like variable tissue illumination violate basic assumptions.

## Questions this talk answers

- How can you train a depth estimation model when your camera hardware only provides standard 2D color video?
- How do you systematically decide whether to invest your next engineering iteration into improving the dataset or tweaking the model architecture?
- How can synthetic data derived from CT scans be procedurally augmented and rendered to train robust neural networks for medical environments?

## Tags

3d reconstruction, ai development, computer vision, deep learning, medical imaging, synthetic data
