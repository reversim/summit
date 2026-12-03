# Data Science as a Bridge Between Urban Planning and the Comm...

- Speaker: [Keren Ben Tov Sher](/wiki/speakers/keren-ben-tov-sher.md), [Nataly Kuritz](/wiki/speakers/nataly-kuritz.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=6izoHMO0Bmw
- Transcript: [/transcripts/2021/50-6izoHMO0Bmw.md](/transcripts/2021/50-6izoHMO0Bmw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Data Science](/wiki/topics/data-science.md), [Open Source](/wiki/topics/open-source.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how data science can bridge the gap between urban planning and everyday community life by transforming complex geographic data and legal texts into actionable insights. The speaker discusses a volunteer project that uses spatial data to measure urban walkability and land-use diversity, alongside natural language processing techniques to analyze municipal building plans. Through iterative problem scoping and collaboration with domain experts, the team built metrics to help citizens understand how future developments might impact their neighborhoods. Ultimately, the audience learns about the challenges of working with messy real-world data and the importance of deep domain understanding in data science projects.

## Key points

- [1:18](https://www.youtube.com/watch?v=6izoHMO0Bmw&t=78s) The speaker introduces the project background, focusing on bridging urban planning and the community using data science.
- [3:38](https://www.youtube.com/watch?v=6izoHMO0Bmw&t=218s) The project originated from a short-term community initiative addressing the real-world friction between urban plans and residents' daily lives.
- [5:47](https://www.youtube.com/watch?v=6izoHMO0Bmw&t=347s) Problem scoping required collaborating with domain experts and activists to understand the basic building blocks of urban planning data.
- [8:09](https://www.youtube.com/watch?v=6izoHMO0Bmw&t=489s) The data is split into spatial GIS map layers and dense legal PDF documents that require completely different processing approaches.
- [9:15](https://www.youtube.com/watch?v=6izoHMO0Bmw&t=555s) Spatial data was processed using Python to calculate entropy-based metrics like land-use mix and neighborhood walkability.
- [16:39](https://www.youtube.com/watch?v=6izoHMO0Bmw&t=999s) The second part of the project tackled natural language processing on legal texts to identify conditions that could delay or prevent building permits.
- [24:18](https://www.youtube.com/watch?v=6izoHMO0Bmw&t=1458s) Repeated reframing, handling class imbalance, and addressing noisy data were crucial lessons learned throughout the modeling process.

## Takeaways

- Invest significant time in understanding the problem domain and working closely with domain experts before building models.
- Convert complex spatial and textual data into structured numerical vectors to make them interpretable for non-experts.
- Real-world data science projects rarely follow a clean, linear path and often require continuous re-scoping and iterative refinement.

## Questions this talk answers

- How can spatial GIS data be transformed into numerical features that represent neighborhood quality of life?
- What are the best practices for applying natural language processing to complex, bureaucratic legal documents?
- How do you handle severe class imbalance and noisy labels when lacking a pre-labeled dataset?

## Technologies

Python, Pandas, GeoPandas

## Tags

community tech, data science, gis, nlp, spatial data, urban planning
