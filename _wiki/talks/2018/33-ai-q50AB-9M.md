# Breaking into my 3D Printer's Firmware

- Speaker: [Uri Shaked](/wiki/speakers/uri-shaked.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=ai-q50AB-9M
- Transcript: [/transcripts/2018/33-ai-q50AB-9M.md](/transcripts/2018/33-ai-q50AB-9M.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Data Science](/wiki/topics/data-science.md), [IoT](/wiki/topics/iot.md), [Python](/wiki/topics/python.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a personal project about reverse-engineering the encrypted firmware of a faulty 3D printer. Using Python, data science techniques, and pattern recognition, the speaker systematically rebuilt the decryption table byte by byte. This journey involved overcoming dead ends, searching for strings, finding a matching code snippet on Stack Overflow, and using interpolation. Ultimately, the speaker achieved a 100% decryption rate, demonstrating how unconventional tools can solve reverse engineering challenges.

## Key points

- [1:14](https://www.youtube.com/watch?v=ai-q50AB-9M&t=74s) The speaker bought a new 3D printer on Kickstarter that arrived full of bugs and required an updated firmware.
- [4:41](https://www.youtube.com/watch?v=ai-q50AB-9M&t=281s) The control software was written in .NET, allowing the speaker to extract the encrypted firmware files using available tools.
- [7:44](https://www.youtube.com/watch?v=ai-q50AB-9M&t=464s) Python and Jupyter Notebooks were used to plot histograms of byte frequencies, helping guess common characters like null bytes.
- [14:15](https://www.youtube.com/watch?v=ai-q50AB-9M&t=855s) Borrowing a byte-swapping trick from an open-source project for the company's previous printer model was the breakthrough needed to start finding known strings.
- [24:55](https://www.youtube.com/watch?v=ai-q50AB-9M&t=1495s) Searching Google for specific byte patterns led to a Stack Overflow snippet containing the exact table used in the firmware, jumping progress to 70%.
- [26:59](https://www.youtube.com/watch?v=ai-q50AB-9M&t=1619s) SciPy interpolation functions in Python were used to guess missing floating-point numbers in mystery tables, raising progress to 85%.
- [29:14](https://www.youtube.com/watch?v=ai-q50AB-9M&t=1754s) Standard reverse engineering tools like IDA were used to decode the remaining assembly instructions and complete the decryption key.

## Takeaways

- Look for patterns and repetitions in data when attempting to break unknown encryptions or formats.
- Python and data science libraries like SciPy can be powerful tools for tasks outside of machine learning, such as interpolation and puzzle-solving.
- Persistence is crucial in reverse engineering, as progress often comes in sudden leaps after hours of dead ends.

## Questions this talk answers

- How can you identify if a file is encrypted using histogram analysis?
- What role can data science tools like interpolation play in reverse engineering binary files?
- How do you approach breaking a substitution cipher or custom encryption scheme without knowing the key?

## Technologies

Python, .NET, Jupyter, SciPy, IDA

## Tags

data science, firmware, python, reverse engineering, security
