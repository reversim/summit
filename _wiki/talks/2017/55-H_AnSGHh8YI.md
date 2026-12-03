# Building a Product That Both Your Grandma and Chuck Norris Can Use

- Speaker: [Eynav Dagan](/wiki/speakers/eynav-dagan.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=H_AnSGHh8YI
- Transcript: [/transcripts/2017/55-H_AnSGHh8YI.md](/transcripts/2017/55-H_AnSGHh8YI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Cloud Computing](/wiki/topics/cloud.md), [Networking](/wiki/topics/networking.md), [Product Management](/wiki/topics/product-management.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the engineering and product design challenges of building a software product that accommodates both non-technical users and domain experts. The speaker details how their cloud migration startup evolved from a naive approach of separate solutions to a hybrid, iterative human-machine workflow. The main argument is that rigid automation alienates advanced users, while complex interactive wizards overwhelm beginners. Ultimately, the audience learns how to design systems that combine automated reasoning with user overrides and safety validations.

## Key points

- [1:15](https://www.youtube.com/watch?v=H_AnSGHh8YI&t=75s) The speaker introduces the universal challenge of designing products that serve a wide spectrum of users, comparing it to software like Word or daily appliances like coffee machines.
- [9:43](https://www.youtube.com/watch?v=H_AnSGHh8YI&t=583s) The company's product enables users to lift and shift their entire data center to the cloud, which requires complex networking configurations.
- [14:06](https://www.youtube.com/watch?v=H_AnSGHh8YI&t=846s) During the early startup phase, the team implemented a DIY networking approach that gave full control and APIs, which only suited domain experts.
- [19:47](https://www.youtube.com/watch?v=H_AnSGHh8YI&t=1187s) To support non-technical IT or DevOps users who lacked networking expertise, the team built a compiler that automatically generated a coherent network from scratch.
- [23:01](https://www.youtube.com/watch?v=H_AnSGHh8YI&t=1381s) The naive automated approach failed because it was an all-or-nothing model, preventing users from making manual adjustments without breaking the automation.
- [29:35](https://www.youtube.com/watch?v=H_AnSGHh8YI&t=1775s) After returning to the drawing board, the team rejected heavy interactive wizards that overwhelm novice users and instead aimed for an iterative human-machine collaborative model.
- [32:14](https://www.youtube.com/watch?v=H_AnSGHh8YI&t=1934s) The development faced major challenges, including handling extremely complex custom networks, preventing cascading errors from user mistakes, and creating a shared data model understood by both humans and machines.

## Takeaways

- Balance full automation with manual override capabilities to satisfy both novice and expert users.
- Avoid forcing complex multi-step interactive wizards that can overwhelm non-technical users.
- Implement strong validation mechanisms to prevent small user errors from escalating into systemic failures.

## Questions this talk answers

- How do you design a system architecture that supports both fully automated setups and manual customizations?
- What are the pitfalls of relying solely on automated code generation for infrastructure configurations?
- How can you prevent a user's manual configuration error from causing cascading failures in an automated system?

## Technologies

DNS, DHCP

## Tags

automation, cloud migration, networking, product development, startup engineering, ux design
