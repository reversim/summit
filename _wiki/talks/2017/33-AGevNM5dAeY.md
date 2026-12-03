# Open for Business: How Thinking "Productly Open" Will Save You Time

- Speaker: [Danny Albocher](/wiki/speakers/danny-albocher.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=AGevNM5dAeY
- Transcript: [/transcripts/2017/33-AGevNM5dAeY.md](/transcripts/2017/33-AGevNM5dAeY.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Microservices](/wiki/topics/microservices.md), [Product Management](/wiki/topics/product-management.md), [Architecture](/wiki/topics/architecture.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how B2B software companies face the dilemma of building custom features for individual clients versus maintaining a scalable, generic platform. The proposed solution is to adopt a product-mindset focused on openness, where the core platform exposes APIs and web views that allow third-party developers and clients to build custom features and integrations. By doing this, businesses save development time, keep their core architecture clean, and empower their customers to be creative. Ultimately, embracing a platform approach transforms a product into a thriving ecosystem.

## Key points

- [2:31](https://www.youtube.com/watch?v=AGevNM5dAeY&t=151s) The speaker introduces the classic trade-off in software development between features, quality, and timelines, and relates it to the B2B dilemma of custom tailoring versus scalable platforms.
- [3:43](https://www.youtube.com/watch?v=AGevNM5dAeY&t=223s) Every product starts by trying to satisfy an early client, but as the company grows, it inevitably encounters clients demanding hyper-specific features from legacy systems.
- [7:39](https://www.youtube.com/watch?v=AGevNM5dAeY&t=459s) Identifying the core business helps separate truly unique value propositions from standard administrative features that do not need to be custom-built in-house.
- [9:56](https://www.youtube.com/watch?v=AGevNM5dAeY&t=596s) Instead of building every requested feature or report, the platform should expose mechanisms like web views and APIs to let third parties implement extensions with zero development effort from the core team.
- [14:15](https://www.youtube.com/watch?v=AGevNM5dAeY&t=855s) By integrating web views with a secure JavaScript SDK, third-party developers can build seamless native-like experiences directly inside the mobile application.
- [23:01](https://www.youtube.com/watch?v=AGevNM5dAeY&t=1381s) Real-world examples demonstrate how clients utilized open APIs and web views to build custom engagement games and mobile payment flows independently.
- [34:32](https://www.youtube.com/watch?v=AGevNM5dAeY&t=2072s) Sharing data with clients rather than locking it away builds trust and enables customers to derive valuable business insights using their own tools.
- [35:35](https://www.youtube.com/watch?v=AGevNM5dAeY&t=2135s) Opening up the platform naturally evolves into an ecosystem where business models adapt, partnerships form, and a marketplace can eventually be created.

## Takeaways

- Identify your core business logic and do not waste engineering time building generic peripheral features requested by single clients.
- Expose well-documented APIs and web view integration points to let customers and third parties build their own custom extensions.
- Do not lock up customer data; sharing data builds trust and enables users to create their own advanced analytics and workflows.

## Questions this talk answers

- How can a B2B SaaS company stop building custom features for every client without losing sales?
- What are the architectural patterns for securely embedding third-party web views inside a native mobile application?
- How do you decide which parts of your product data and functionality to expose via API?

## Technologies

JavaScript, AWS S3, Google Storage, Google Analytics

## Tags

apis, architecture, b2b, integrations, platform engineering, product strategy, scaling
