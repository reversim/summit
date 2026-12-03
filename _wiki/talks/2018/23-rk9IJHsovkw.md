# Beyond the point estimate: uncertainty in neural networks for recommendations

- Speaker: [Yoel Zeldes](/wiki/speakers/yoel-zeldes.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=rk9IJHsovkw
- Transcript: [/transcripts/2018/23-rk9IJHsovkw.md](/transcripts/2018/23-rk9IJHsovkw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explains how to model and manage uncertainty in neural networks for content recommendation systems. The talk covers three main types of uncertainty: data uncertainty, measurement uncertainty, and model uncertainty. By addressing these uncertainties, the recommendation engine can significantly improve prediction accuracy. Finally, the speaker demonstrates how uncertainty can be leveraged to balance exploration and exploitation in recommendations.

## Key points

- [1:18](https://www.youtube.com/watch?v=rk9IJHsovkw&t=78s) Recommendation systems aim to predict the Click-Through Rate (CTR) to determine which items will interest users.
- [2:28](https://www.youtube.com/watch?v=rk9IJHsovkw&t=148s) Model uncertainty arises from training parameters with limited historical data.
- [3:30](https://www.youtube.com/watch?v=rk9IJHsovkw&t=210s) Data uncertainty stems from unobserved hidden factors in the data, such as a user's current mood.
- [4:43](https://www.youtube.com/watch?v=rk9IJHsovkw&t=283s) Measurement uncertainty is caused by noisy feedback loops when an item is shown a finite number of times.
- [11:52](https://www.youtube.com/watch?v=rk9IJHsovkw&t=712s) Adding a sigma node to the neural network graph allows the model to learn and capture data uncertainty.
- [18:09](https://www.youtube.com/watch?v=rk9IJHsovkw&t=1089s) Dropout techniques applied during inference time can be used to estimate model uncertainty by calculating prediction variance.
- [25:11](https://www.youtube.com/watch?v=rk9IJHsovkw&t=1511s) Uncertainty metrics can actively drive intelligent exploration of new items by boosting scores for items with high epistemic uncertainty.

## Takeaways

- Incorporate explicit uncertainty modeling into neural networks to handle noisy data and limited training samples.
- Use test-time dropout to measure model uncertainty and determine how confident the network is in its predictions.
- Leverage uncertainty scores to optimize the exploration-exploitation tradeoff in recommendation engines.

## Questions this talk answers

- How can a neural network model capture and quantify data uncertainty alongside standard predictions?
- How does test-time dropout help estimate model uncertainty?
- How can uncertainty be used to improve the exploration of new and unfamiliar items in a recommendation system?

## Technologies

Python, Word2Vec, LSTM

## Tags

ctr prediction, deep learning, exploration exploitation, neural networks, recommendation systems, uncertainty estimation
