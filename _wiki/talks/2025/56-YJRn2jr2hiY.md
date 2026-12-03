# It Takes a Village to Build a Good Hebrew Speech-to-Text Model

- Speaker: [Yanir Marmor](/wiki/speakers/yanir-marmor.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=YJRn2jr2hiY
- Transcript: [/transcripts/2025/56-YJRn2jr2hiY.md](/transcripts/2025/56-YJRn2jr2hiY.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Open Source](/wiki/topics/open-source.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk tells the story of an open-source community effort to build a state-of-the-art Hebrew speech-to-text model. The speaker outlines the challenges of gathering and legally clearing thousands of hours of audio data, crowdsourcing its transcription, and fine-tuning an open model. The audience learns about the technical process of improving automatic speech recognition and the impact of community collaboration. Ultimately, the project led to free public tools like a WhatsApp transcription bot and a Python library.

## Key points

- [0:00](https://www.youtube.com/watch?v=YJRn2jr2hiY) The speaker introduces a community-driven project that created a Hebrew speech-to-text WhatsApp bot named Eliezer to handle voice messages.
- [2:07](https://www.youtube.com/watch?v=YJRn2jr2hiY&t=127s) The project was built on two core principles: maximizing community impact through a non-profit approach, and keeping all models, data, and code open for research and commercial use.
- [5:33](https://www.youtube.com/watch?v=YJRn2jr2hiY&t=333s) The primary bottleneck for Hebrew speech recognition was a severe lack of open, diverse training data.
- [6:44](https://www.youtube.com/watch?v=YJRn2jr2hiY&t=404s) Partnering with a legal expert allowed the creation of a custom license that protects content creators' copyrights while permitting commercial and research model training.
- [8:47](https://www.youtube.com/watch?v=YJRn2jr2hiY&t=527s) A crowdsourcing web interface enabled thousands of volunteers to correct automatic transcripts, resulting in hundreds of hours of labeled audio.
- [11:07](https://www.youtube.com/watch?v=YJRn2jr2hiY&t=667s) With the help of academic compute resources, the team fine-tuned an open-source speech model using their newly collected Hebrew datasets.
- [17:52](https://www.youtube.com/watch?v=YJRn2jr2hiY&t=1072s) To make the technology accessible to non-technical users, the team launched open web interfaces and a Python package for developers.

## Takeaways

- High-quality open-source datasets can be successfully built through community crowdsourcing and proper legal licensing.
- Hebrew speech-to-text can now be run locally and privately using open models without relying on costly proprietary cloud services.
- Grassroots community initiatives can solve complex engineering challenges that large corporations ignore.

## Questions this talk answers

- How can you legally collect and license audio data for training machine learning models?
- What strategies can be used to crowdsource the transcription and labeling of audio datasets?
- How do you fine-tune an open-source speech-to-text model for a low-resource language like Hebrew?

## Technologies

Python, Whisper, Hugging Face, PyTorch, GPU

## Tags

community project, dataset creation, hebrew language, machine learning, nlp, open source, speech recognition
