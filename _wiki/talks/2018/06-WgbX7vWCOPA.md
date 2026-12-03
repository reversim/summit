# Same same, but different: Lessons learned from building the same feature twice a 1Y/ Shachar Brenner

- Speaker: 
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=WgbX7vWCOPA
- Transcript: [/transcripts/2018/06-WgbX7vWCOPA.md](/transcripts/2018/06-WgbX7vWCOPA.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Product Management](/wiki/topics/product-management.md), [Startups](/wiki/topics/startups.md), [Debugging](/wiki/topics/debugging.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a candid story about building the exact same product feature twice over the course of a year after making a major architectural mistake. Initially, the team blindly adopted a customer's suggested solution of filtering out alerts, which compromised their core event correlation value proposition. After realizing the mistake, they redesigned the feature to keep alerts in the pipeline while providing proper management tools and visibility. Through this journey, the speaker highlights crucial lessons about validating customer requests, defining a true MVP that delivers value, and improving internal cross-team communication.

## Key points

- [4:44](https://www.youtube.com/watch?v=WgbX7vWCOPA&t=284s) A major enterprise deal presented an opportunity for the startup, but the client demanded a maintenance plan feature to suppress specific alerts.
- [5:51](https://www.youtube.com/watch?v=WgbX7vWCOPA&t=351s) The team implemented the feature using a suppression mechanism that dropped matching alerts entirely before they entered the pipeline.
- [6:54](https://www.youtube.com/watch?v=WgbX7vWCOPA&t=414s) Three months into development, the team realized this approach destroyed their core event correlation capability and hid critical ongoing issues.
- [8:05](https://www.youtube.com/watch?v=WgbX7vWCOPA&t=485s) After recognizing the flawed approach, the team went back to the drawing board and spent a year rebuilding the feature correctly.
- [9:06](https://www.youtube.com/watch?v=WgbX7vWCOPA&t=546s) The first major lesson learned was not to blindly accept a customer's proposed technical solution just because they have a problem.
- [13:36](https://www.youtube.com/watch?v=WgbX7vWCOPA&t=816s) The second lesson focused on building a true MVP that delivers actual customer value rather than over-reducing the feature scope to the point of uselessness.
- [16:48](https://www.youtube.com/watch?v=WgbX7vWCOPA&t=1008s) The third lesson highlighted the importance of breaking down silos and ensuring robust communication between business, product, and technical teams.

## Takeaways

- Do not blindly adopt a customer's requested technical solution; instead, understand the underlying pain points and design a solution that fits your product's architecture.
- Ensure your MVP provides genuine user value rather than cutting the scope so much that the feature becomes useless.
- Maintain transparent and continuous communication across all company departments including product, engineering, sales, and customer success.

## Questions this talk answers

- How do you balance customer feature requests with your product's core architectural advantages?
- What defines a proper MVP when building complex enterprise features?
- How can engineering and business teams improve cross-functional communication during feature development?

## Technologies

Slack

## Tags

customer feedback, event correlation, mvp, product management, software architecture, startup lessons, team communication
