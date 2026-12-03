# Data Science of the Road @Waze

- Speaker: [Roy Sasson](/wiki/speakers/roy-sasson.md), [Philippe Adjiman](/wiki/speakers/philippe-adjiman.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=h7x2nyOuAkk
- Transcript: [/transcripts/2022/04-h7x2nyOuAkk.md](/transcripts/2022/04-h7x2nyOuAkk.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Data Science](/wiki/topics/data-science.md), [Machine Learning](/wiki/topics/machine-learning.md), [MLOps](/wiki/topics/mlops.md), [Product Management](/wiki/topics/product-management.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how data science and analytics are structured and applied at Waze to tackle complex urban transportation challenges. The speaker discusses the shift from treating transportation as a purely physical problem to viewing it as an economic issue driven by supply and demand. Furthermore, the speaker and a colleague present practical applications of sequential models, such as ETA prediction, user routine modeling, and accident forecasting. Finally, they highlight organizational principles and MLOps practices that bridge research and production to improve user experience.

## Key points

- [0:11](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=11s) The speaker introduces the scale of Waze, handling over 150 million monthly active users and vast amounts of real-time incident and GPS data.
- [3:22](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=202s) Waze organizes data scientists, product analysts, and engineers into cross-functional domain teams rather than isolated silos.
- [5:23](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=323s) Transportation is framed as an economic supply and demand problem rather than just a physical one, requiring dynamic models.
- [8:40](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=520s) The speaker outlines three guiding principles for the data guild: product-oriented data science, data mesh architectures, and treating sequential models as first-class citizens.
- [40:54](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=2454s) The second speaker presents Smart Sum, a deep learning model for ETA prediction that significantly reduces optimistic routing errors.
- [1:12:54](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=4374s) A custom user-centric metric called bad ETA session measures prediction errors based on user patience regarding optimistic versus pessimistic arrival times.
- [1:28:54](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=5334s) Routine modeling leverages sequential architectures to learn user commuting habits and power proactive notifications before trips begin.
- [1:41:54](https://www.youtube.com/watch?v=h7x2nyOuAkk&t=6114s) The MLOps infrastructure standardizes deployment processes, allowing various domain teams to scale and update models efficiently.

## Takeaways

- Structure data science teams around product domains rather than functional silos to improve agility.
- Treat sequential data and recurrent neural networks as primary tools when modeling time-series and behavioral paths.
- Align data metrics directly with product user experience and business goals to minimize user frustration.

## Questions this talk answers

- How can you structure a data science organization to bridge the gap between research and production?
- Why are sequential models effective for solving navigation and traffic prediction problems?
- How do you design custom evaluation metrics that accurately reflect real-world user satisfaction?

## Technologies

GCP, Vertex AI, TensorFlow

## Tags

data science, deep learning, mlops, product analytics, routing, sequential models, transportation
