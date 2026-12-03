# Reverse Engineering the "Human API" for Automation and Profit

- Speaker: [Nati Cohen](/wiki/speakers/nati-cohen.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=gzLFDc65VEY
- Transcript: [/transcripts/2016/47-gzLFDc65VEY.md](/transcripts/2016/47-gzLFDc65VEY.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Infrastructure](/wiki/topics/infrastructure.md), [DevOps](/wiki/topics/devops.md), [IoT](/wiki/topics/iot.md), [Security](/wiki/topics/security.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the challenges of automating hardware maintenance tasks, specifically replacing hard drives in large clusters. The speaker shares a humorous personal frustration with physical storage failures and explains how automation falls short when physical APIs are missing. Through practical examples, the audience learns how to treat human support workflows and physical infrastructure as missing API endpoints that can be bridged. Ultimately, the talk demonstrates how creative engineering solutions can bypass infrastructure limitations to achieve seamless automation.

## Key points

- [0:09](https://www.youtube.com/watch?v=gzLFDc65VEY&t=9s) The speaker introduces a humorous dislike for hard drives and the scaling issues of big data storage.
- [0:09](https://www.youtube.com/watch?v=gzLFDc65VEY&t=9s) Hard drive failures become statistically frequent and painful at scale, especially in large Hadoop clusters.
- [0:09](https://www.youtube.com/watch?v=gzLFDc65VEY&t=9s) Automating the repetitive hard drive replacement process requires two missing API endpoints.
- [0:09](https://www.youtube.com/watch?v=gzLFDc65VEY&t=9s) The speaker solves the verification problem by tracking serial numbers in a database to detect replacements.
- [0:09](https://www.youtube.com/watch?v=gzLFDc65VEY&t=9s) To solve the physical replacement problem, the speaker attempts to craft the ultimate email to data center support.
- [0:09](https://www.youtube.com/watch?v=gzLFDc65VEY&t=9s) Initial naive support requests fail because technicians do not know the exact physical location of a logical drive.
- [0:09](https://www.youtube.com/watch?v=gzLFDc65VEY&t=9s) Blinking indicator lights on the server help bridge the gap between logical identification and physical location.

## Takeaways

- Identify missing API endpoints in operational workflows and find creative ways to simulate them.
- Track physical hardware inventory with serial numbers in a database to enable automated validation.
- Bridge the gap between software automation and physical human processes using visual indicators like server lights.

## Questions this talk answers

- How can you automate infrastructure tasks when the hardware lacks native APIs?
- What is the best way to track physical hardware state changes programmatically?
- How do you handle communication with human support teams inside an automated pipeline?

## Technologies

Hadoop

## Tags

automation, datacenter, hardware, infrastructure, operations, reverse engineering
