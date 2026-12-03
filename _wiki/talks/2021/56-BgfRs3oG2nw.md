# The Impact of Clustering on the Animation World

- Speaker: [Yonit Hoffman](/wiki/speakers/yonit-hoffman.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=BgfRs3oG2nw
- Transcript: [/transcripts/2021/56-BgfRs3oG2nw.md](/transcripts/2021/56-BgfRs3oG2nw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Frontend](/wiki/topics/frontend.md), [UX Design](/wiki/topics/ux-design.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how clustering algorithms can be applied to solve the 'too much information' problem in animation video analysis. When processing animation videos with computer vision models, the system generates a massive, unorganized pile of character face crops. The speaker explains the end-to-end pipeline of preprocessing high-dimensional embeddings, applying density-based clustering, and post-processing to handle outliers and improve recall. Ultimately, the audience learns how to structure and organize complex machine learning outputs into clear, actionable insights for users.

## Key points

- [2:15](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=135s) The system uses multiple AI models to index videos, extracting transcripts, text, acoustic events, and character appearances.
- [5:27](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=327s) Standard face detection models trained on human faces fail on animated characters due to the wide variety of shapes, styles, and proportions.
- [7:32](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=452s) Raw computer vision output produces too much disorganized information, highlighting the need for clustering to organize the data.
- [8:34](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=514s) Clustering algorithms come in many families—such as centroid-based, density-based, spectral, distributional, and hierarchical—each suited for different problems.
- [11:51](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=711s) High-dimensional embeddings cannot be passed directly into clustering algorithms, requiring a dimensionality reduction preprocessing step.
- [16:05](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=965s) The OPTICS algorithm is chosen for clustering because it handles outliers effectively and does not require pre-specifying the number of clusters.
- [19:12](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=1152s) A post-processing step uses link functions and thresholds to increase recall by bringing valid outlier images back into the clusters.
- [23:22](https://www.youtube.com/watch?v=BgfRs3oG2nw&t=1402s) A recognition layer allows users to label clusters so that characters can be automatically identified in future videos.

## Takeaways

- Always pair complex machine learning generation models with a clustering or organization layer to prevent information overload for users.
- Perform dimensionality reduction and evaluate distance distributions using metrics like the Hellinger distance before feeding vectors into clustering algorithms.
- Keep algorithm parameters dynamic and dependent on user input rather than hardcoding static values for varying data lengths.

## Questions this talk answers

- How can you cluster high-dimensional embedding vectors when standard algorithms fail in high dimensions?
- Why are density-based clustering algorithms like OPTICS preferred over centroid-based algorithms when the number of clusters is unknown?
- How do you handle outliers and improve recall in an unsupervised clustering pipeline for video character detection?

## Technologies

Azure, Python

## Tags

animation, clustering, computer vision, data science, machine learning, preprocessing
