# Standard Score for Trend Analysis

- Speaker: [Guy Louzon](/wiki/speakers/guy-louzon.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=rOiINwgpdYs
- Transcript: [/transcripts/2025/37-rOiINwgpdYs.md](/transcripts/2025/37-rOiINwgpdYs.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Data Science](/wiki/topics/data-science.md), [Machine Learning](/wiki/topics/machine-learning.md), [Debugging](/wiki/topics/debugging.md), [Product Management](/wiki/topics/product-management.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how to effectively analyze business trends and evaluate campaign performance using statistical methods. The speaker explains the limitations of simple absolute and relative changes when dealing with day-to-day data volatility. By introducing rolling averages and standard scores, the audience learns how to establish reliable benchmarks that automatically adjust to seasonality. Ultimately, the speaker demonstrates how standard scores provide a universal metric to monitor any KPI in real-time and accurately detect anomalies.

## Key points

- [0:08](https://www.youtube.com/watch?v=rOiINwgpdYs&t=8s) Looking at raw business data on a graph helps visualize the overall pulse of the business, but absolute numbers often fail to separate true campaign success from normal daily fluctuations.
- [1:13](https://www.youtube.com/watch?v=rOiINwgpdYs&t=73s) Absolute and relative changes compared to yesterday or last week are insufficient benchmarks because business cycles vary constantly.
- [1:13](https://www.youtube.com/watch?v=rOiINwgpdYs&t=73s) Using a seven-day rolling average helps neutralize specific daily noise while keeping the baseline current and preventing the graph from collapsing.
- [2:24](https://www.youtube.com/watch?v=rOiINwgpdYs&t=144s) Standard deviation acts as a custom ruler measuring how far data points deviate from the average, adhering to standard statistical distribution rules.
- [3:25](https://www.youtube.com/watch?v=rOiINwgpdYs&t=205s) Calculating the standard score by subtracting the rolling average from yesterday's sales and dividing by the standard deviation reveals how many standard deviations away a result is.
- [3:25](https://www.youtube.com/watch?v=rOiINwgpdYs&t=205s) Standard scores automatically self-adjust for both highly volatile data and slow-moving data, making them universally applicable across different metrics.
- [4:35](https://www.youtube.com/watch?v=rOiINwgpdYs&t=275s) Applying standard scores to all KPIs simultaneously allows teams to monitor the entire value chain in real-time and immediately spot anomalies.

## Takeaways

- Use rolling averages instead of fixed historical comparisons to neutralize weekly seasonality and noise.
- Calculate standard scores to normalize metrics and accurately judge whether a performance spike is statistically significant.
- Apply standard scores universally across different business KPIs to automate anomaly detection in real-time.

## Questions this talk answers

- How can I evaluate campaign performance when daily business traffic naturally fluctuates throughout the week?
- What is the best way to normalize different business metrics so they can be monitored using a single threshold?
- How do standard scores help automatically adjust benchmarks for both volatile and stable data streams?

## Tags

anomaly detection, data analysis, kpi tracking, statistics, trend analysis
