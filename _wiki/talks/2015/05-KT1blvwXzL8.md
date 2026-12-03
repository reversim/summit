# open source, CloudSlang – open source workflow engine to automate your docker process

- Speaker: [Meir Wahnon](/wiki/speakers/meir-wahnon.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=KT1blvwXzL8
- Transcript: [/transcripts/2015/05-KT1blvwXzL8.md](/transcripts/2015/05-KT1blvwXzL8.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk introduces an open-source workflow engine designed to help developers orchestrate and automate their DevOps and Docker processes. The speaker explains how relying solely on custom scripts for tool integration leads to maintenance challenges and unorganized workflows as systems grow. To solve this, the presented solution utilizes a YAML-based DSL that structures workflows and supports Python expressions and out-of-the-box integrations. Ultimately, the audience learns how a workflow engine can replace script spaghetti and enable easy sharing of DevOps processes within a community.

## Key points

- [0:07](https://www.youtube.com/watch?v=KT1blvwXzL8&t=7s) DevOps focuses heavily on culture, automation, measurement, and sharing, with Docker emerging as a fundamental DevOps tool.
- [1:07](https://www.youtube.com/watch?v=KT1blvwXzL8&t=67s) Managing complex Docker environments often requires integrating various ecosystem tools using numerous custom Python and Bash scripts, leading to maintenance issues.
- [2:10](https://www.youtube.com/watch?v=KT1blvwXzL8&t=130s) An open-source workflow engine can provide orchestration and automation capabilities to solve the chaos of managing fragmented scripts.
- [2:10](https://www.youtube.com/watch?v=KT1blvwXzL8&t=130s) The project uses a YAML-based DSL that allows defining inputs, outputs, and embedding inline Python scripts for advanced logic.
- [3:13](https://www.youtube.com/watch?v=KT1blvwXzL8&t=193s) Out-of-the-box content and pre-built integration steps for tools like Docker and OpenStack save development time and encourage community sharing.
- [4:21](https://www.youtube.com/watch?v=KT1blvwXzL8&t=261s) The workflow engine is agentless, performs remote operations, and comes with an embedded command-line interface.

## Takeaways

- Replace unmanageable script collections with structured workflow engines for complex automation.
- Leverage YAML-based DSLs to clearly define inputs, outputs, and process steps.
- Utilize out-of-the-box integrations and community-shared components instead of writing every integration from scratch.

## Questions this talk answers

- How can I manage and scale complex Docker integration scripts without losing track of the workflow?
- What are the benefits of using a YAML-based workflow engine over custom shell or Python scripts for DevOps automation?

## Technologies

Docker, Python, OpenStack, Bash

## Tags

automation, devops, docker, open source, orchestration, workflow engine
