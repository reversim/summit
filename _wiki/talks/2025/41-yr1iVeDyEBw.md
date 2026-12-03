# Attacks on Machine Learning Models

- Speaker: [Ran Bar-Zik](/wiki/speakers/ran-bar-zik.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=yr1iVeDyEBw
- Transcript: [/transcripts/2025/41-yr1iVeDyEBw.md](/transcripts/2025/41-yr1iVeDyEBw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how attackers can manipulate input data to fool machine learning and computer vision models. The speaker demonstrates various real-world attack vectors, including adversarial patches, image corruption, and audio tampering. The main argument is that machine learning inputs must be treated with the same skepticism as traditional software inputs. Ultimately, the audience learns how these attacks work in practice and why fundamental engineering principles still apply in the age of AI.

## Key points

- [2:27](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=147s) The speaker introduces the topic of attacking machine learning algorithms as opposed to working with standard LLMs.
- [4:45](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=285s) A practical experiment involving a smart sink demonstrates how simple image classification can be spoofed in the physical world.
- [9:12](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=552s) The core premise of the talk is established: machine learning inputs are still just inputs and can be manipulated.
- [11:23](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=683s) The speaker discusses how OCR can be exploited via prompt injection attacks hidden within images.
- [15:33](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=933s) The Fast Gradient Sign Method (FGSM) technique is explained as a way to introduce subtle pixel noise that confuses machine models while remaining imperceptible to humans.
- [20:05](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=1205s) Adversarial patches are demonstrated as physical stickers or objects that drastically misguide object detection and image classification models.
- [23:32](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=1412s) The discussion expands to audio attacks and how smart speakers can be tricked by hidden audio payloads or laser manipulation.
- [27:02](https://www.youtube.com/watch?v=yr1iVeDyEBw&t=1622s) Potential defenses such as safeguards, compression, and multi-model validation are reviewed alongside the reminder that basic engineering validation rules remain vital.

## Takeaways

- Treat all machine learning inputs with extreme skepticism, just like traditional user-provided data.
- Understand that physical world objects, prints, and patches can easily trick computer vision systems.
- Implement validation layers and preprocessing steps like compression to mitigate adversarial noise attacks.

## Questions this talk answers

- How can adversarial patches trick object detection models in autonomous systems?
- What is the Fast Gradient Sign Method (FGSM) and how does it affect image classification?
- How should developers secure applications that rely on machine learning outputs from the physical world?

## Technologies

Python, GPT, ImageNet, Raspberry Pi

## Tags

adversarial attacks, ai safety, computer vision, image classification, input validation, machine learning security
