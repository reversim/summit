# Open Source in Israel - Celestial

- Speaker: [Ronen Narkis](/wiki/speakers/ronen-narkis.md)
- Event: [Reversim Summit 2014](/wiki/years/2014.md)
- Video: https://www.youtube.com/watch?v=h02GppHlZQg
- Transcript: [/transcripts/2014/17-h02GppHlZQg.md](/transcripts/2014/17-h02GppHlZQg.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md), [Cloud Computing](/wiki/topics/cloud.md), [Debugging](/wiki/topics/debugging.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces Celestial, an open-source tool designed to unify and streamline DevOps processes across multiple cloud platforms and hypervisors. Organizations often struggle with disjointed tools for provisioning, configuration, and deployment, which create silos and hinder collaboration. Celestial addresses this by providing a unified lifecycle management tool with an intuitive UI, API, and robust audit logging. Ultimately, the tool enables teams to scale their operational processes and allows non-admin users to safely provision and manage machines.

## Key points

- [0:00](https://www.youtube.com/watch?v=h02GppHlZQg) The speaker introduces the challenges of working with multiple hypervisors and disparate configuration tools in modern Ops.
- [1:09](https://www.youtube.com/watch?v=h02GppHlZQg&t=69s) The core problem is that existing toolsets lack a unified, collaborative process, leading to operational silos.
- [1:09](https://www.youtube.com/watch?v=h02GppHlZQg&t=69s) Celestial is presented as a solution that unifies these systems to handle process scaling for large teams with varying skill levels.
- [2:33](https://www.youtube.com/watch?v=h02GppHlZQg&t=153s) The platform provides auditing, tracking, a user interface, and an API to make infrastructure management accessible.
- [4:06](https://www.youtube.com/watch?v=h02GppHlZQg&t=246s) Users can utilize forms to define machine types, environments, and hypervisors to trigger automated provisioning and configuration jobs.
- [5:07](https://www.youtube.com/watch?v=h02GppHlZQg&t=307s) Transaction IDs allow developers to trace cross-system operations and jump directly into centralized logs for debugging.
- [6:18](https://www.youtube.com/watch?v=h02GppHlZQg&t=378s) The tool supports user roles and multi-environment management, eliminating the need to give developers direct access to cloud accounts like AWS.

## Takeaways

- Unify fragmented deployment and configuration tools into a single collaborative process to avoid operational silos.
- Use centralized logging combined with transaction IDs to easily trace and debug cross-platform infrastructure jobs.
- Implement role-based access control for infrastructure provisioning to empower developers while protecting production environments.

## Questions this talk answers

- How can an organization unify disparate configuration management and deployment tools into a single process?
- What is the best way to allow developers to provision machines without giving them direct access to production cloud accounts?
- How can transaction tracing be implemented across multiple infrastructure and logging systems?

## Technologies

AWS, Docker, VMware, Puppet, Chef, Fabric, Kibana, Graylog, Redis, MySQL

## Tags

cloud management, devops, infrastructure automation, logging, open source, provisioning
