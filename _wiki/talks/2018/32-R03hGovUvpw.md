# Monitoria - A Monitoring Democracy

- Speaker: [Yaron Idan](/wiki/speakers/yaron-idan.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=R03hGovUvpw
- Transcript: [/transcripts/2018/32-R03hGovUvpw.md](/transcripts/2018/32-R03hGovUvpw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [DevOps](/wiki/topics/devops.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares how their engineering organization evolved its monitoring strategy from relying on a single dedicated individual to a decentralized, self-service model. By implementing monitoring-as-code and utilizing tools like Prometheus, Icinga, and Puppet, developers are empowered to define and maintain their own alerts. This approach reduces alert fatigue, fosters a culture of ownership, and ensures that the people writing the code are also responsible for its reliability in production. Ultimately, the audience learns how to scale monitoring alongside team growth by making it accessible and democratic across the entire engineering department.

## Key points

- [0:00](https://www.youtube.com/watch?v=R03hGovUvpw) The speaker defines monitoring as gaining visibility into production systems to understand user experience and get notified of critical issues.
- [3:16](https://www.youtube.com/watch?v=R03hGovUvpw&t=196s) The organization's monitoring journey started with a single designated person who handled all alerts, leading to burnout.
- [5:20](https://www.youtube.com/watch?v=R03hGovUvpw&t=320s) To scale effectively, the team established three core requirements for a new monitoring solution: self-service, scalability, and being open-source.
- [6:21](https://www.youtube.com/watch?v=R03hGovUvpw&t=381s) The underlying data layer utilizes Prometheus for metrics and Elasticsearch for logs, coupled with Icinga for checking system states.
- [9:27](https://www.youtube.com/watch?v=R03hGovUvpw&t=567s) By combining Icinga with Puppet, developers can configure monitoring declarations as code using familiar JSON formats and templates.
- [12:28](https://www.youtube.com/watch?v=R03hGovUvpw&t=748s) PagerDuty is used as the alerting layer to route notifications reliably to developers through Slack, mobile apps, or phone calls.
- [14:35](https://www.youtube.com/watch?v=R03hGovUvpw&t=875s) A decentralized monitoring-as-code repository enabled over 73 contributors to write checks, including non-developers tracking business KPIs.

## Takeaways

- Adopt a monitoring-as-code approach using configuration management tools like Puppet to let developers define alerts easily.
- Empower developers to own the alerts for the services they build, closing the loop between development and production support.
- Extend monitoring beyond traditional infrastructure metrics to include direct business KPIs and user experience indicators.

## Questions this talk answers

- How can you scale monitoring and reduce alert fatigue as an engineering team grows?
- What is the advantage of using a monitoring-as-code workflow with tools like Puppet and Icinga?
- How do you enable non-developers to contribute to and benefit from the monitoring infrastructure?

## Technologies

Prometheus, Elasticsearch, Icinga, Puppet, PagerDuty, Grafana, Kubernetes, Docker, JavaScript, Python, Ruby

## Tags

alerting, culture, devops, monitoring, observability, open source, scaling
