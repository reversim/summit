# Agile Data Science

- Speaker: [Noa Agiv](/wiki/speakers/noa-agiv.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=YXGHuWhXrUE
- Transcript: [/transcripts/2019/27-YXGHuWhXrUE.md](/transcripts/2019/27-YXGHuWhXrUE.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Agile](/wiki/topics/agile.md), [Data Science](/wiki/topics/data-science.md), [Infrastructure](/wiki/topics/infrastructure.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

Many data science projects fail because they struggle with moving models into production and maintaining them over time. The speaker explains how applying agile methodologies and building internal infrastructure can dramatically reduce these failure rates. By automating testing, model serving, and pipeline management, organizations can iterate quickly and deliver real value. The talk demonstrates practical tools developed to streamline this lifecycle from research to production.

## Key points

- [0:00](https://www.youtube.com/watch?v=YXGHuWhXrUE) Many data science projects fail in real-world scenarios due to issues with data collection, validation, and maintenance.
- [3:51](https://www.youtube.com/watch?v=YXGHuWhXrUE&t=231s) While standard software development projects have a much lower failure rate, data science projects can improve drastically by adopting agile practices.
- [4:52](https://www.youtube.com/watch?v=YXGHuWhXrUE&t=292s) Agile in data science means breaking projects down into small, iterative steps that deliver minimal value to production quickly, embracing fast failure.
- [8:08](https://www.youtube.com/watch?v=YXGHuWhXrUE&t=488s) An internal tool called Modelannis was created to automate testing, visualization, and performance comparison for machine learning models.
- [31:43](https://www.youtube.com/watch?v=YXGHuWhXrUE&t=1903s) A standardized model serving framework was developed to package machine learning models into Docker containers and deploy them easily to production.
- [56:58](https://www.youtube.com/watch?v=YXGHuWhXrUE&t=3418s) Version control and fallback strategies are essential when updating models in production to prevent breaking client APIs.
- [1:25:31](https://www.youtube.com/watch?v=YXGHuWhXrUE&t=5131s) Future infrastructure efforts focus on automating the data pipeline stage, keeping raw data centralized and accessible close to research code.

## Takeaways

- Apply agile iterations to data science projects to fail fast and deliver incremental value.
- Automate model testing, validation, and serving to bridge the gap between research and production.
- Use containerization like Docker to ensure consistent model dependencies and smooth deployments.

## Questions this talk answers

- How can we reduce the high failure rate of data science projects?
- How do we bridge the gap between data science research and production deployment?
- What is the best way to handle versioning and API changes for machine learning models in production?

## Technologies

Python, Docker, Flask, Scikit-learn

## Tags

agile, automation, data science, infrastructure, mlops, production, testing
