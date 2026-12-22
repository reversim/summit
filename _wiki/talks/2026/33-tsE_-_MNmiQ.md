# How We Merged Outbrain’s and Teads’ Clouds Without Starting a Holy War

- Speaker: [Shahar Barak](/wiki/speakers/shahar-barak.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=tsE_-_MNmiQ
- Transcript: [/transcripts/2026/33-tsE_-_MNmiQ.md](/transcripts/2026/33-tsE_-_MNmiQ.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Cloud Computing](/wiki/topics/cloud.md), [Infrastructure](/wiki/topics/infrastructure.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares the real-world story of merging the cloud and infrastructure stacks of two major ad-tech companies following an acquisition, handling a clash between on-premise efficiency advocates and cloud-first speed advocates. To resolve this "religious war," the speaker developed a data-driven model to compare costs on an "apples-to-apples" basis across multiple cloud and on-premise options. Ultimately, the organization decided to transition to the cloud despite higher direct compute costs due to talent shortages and business volatility. The audience learns how to structure large-scale infrastructure negotiations and evaluate Total Cost of Ownership (TCO) objectively.

## Key points

- [1:10](https://www.youtube.com/watch?v=tsE_-_MNmiQ&t=70s) Two major ad-tech companies merged, combining distinct tech stacks with over 8 million requests per second and 1,000 microservices.
- [5:57](https://www.youtube.com/watch?v=tsE_-_MNmiQ&t=357s) Infrastructure teams divided into two ideological camps: the on-premise efficiency religion versus the cloud-first velocity religion.
- [8:57](https://www.youtube.com/watch?v=tsE_-_MNmiQ&t=537s) The on-premise setup achieved double the industry benchmark in server utilization efficiency using mostly depreciated hardware.
- [11:49](https://www.youtube.com/watch?v=tsE_-_MNmiQ&t=709s) Comparing options required creating a standardized 'apples-to-apples' model centered primarily on compute costs.
- [15:49](https://www.youtube.com/watch?v=tsE_-_MNmiQ&t=949s) Initial cloud cost proposals showed that cloud vCPU was 30% to 60% more expensive than running on-premise.
- [16:44](https://www.youtube.com/watch?v=tsE_-_MNmiQ&t=1004s) Despite lower direct costs, on-premise was rejected for the long term due to severe talent shortages and high business volatility.
- [21:36](https://www.youtube.com/watch?v=tsE_-_MNmiQ&t=1296s) Post-migration realities included unexpected cost explosions in managed networking services like NAT gateways and load balancers.

## Takeaways

- Build a standardized, metrics-driven evaluation model to compare different infrastructure providers fairly.
- Factor in organizational constraints like talent acquisition and business volatility, not just raw compute costs.
- Be prepared for hidden cost spikes in managed cloud networking services during migrations.

## Questions this talk answers

- How do you compare the cost of running workloads on-premise versus public cloud fairly?
- What factors should drive the decision between staying on-premise and migrating to the cloud when cloud is initially more expensive?
- How can an organization handle unexpected cost explosions in managed cloud networking services after a migration?

## Technologies

AWS, GCP, Azure, EC2

## Tags

cloud migration, cost optimization, infrastructure, mergers and acquisitions, on-premise, tco
