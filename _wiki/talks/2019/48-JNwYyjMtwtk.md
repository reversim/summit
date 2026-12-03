# Tweek - Feature manager for the people

- Speaker: [Yshay Yaacobi](/wiki/speakers/yshay-yaacobi.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=JNwYyjMtwtk
- Transcript: [/transcripts/2019/48-JNwYyjMtwtk.md](/transcripts/2019/48-JNwYyjMtwtk.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Product Management](/wiki/topics/product-management.md), [Testing](/wiki/topics/testing.md), [Infrastructure](/wiki/topics/infrastructure.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces Tweek, an open-source feature management and configuration system designed to handle feature flags, A/B testing, and dynamic user configurations. The talk demonstrates how the tool allows both developers and product managers to control application behavior in production using hierarchical, typed configurations. Additionally, the speaker highlights features such as targeting, Git-backed auditing, and support for multiple data stores.

## Key points

- [0:10](https://www.youtube.com/watch?v=JNwYyjMtwtk&t=10s) The speaker introduces feature flags and basic use cases like remote control, kill switches, and simple targeting.
- [1:20](https://www.youtube.com/watch?v=JNwYyjMtwtk&t=80s) Expanding beyond booleans to strings enables A/B testing, dynamic configuration, and white labeling.
- [2:20](https://www.youtube.com/watch?v=JNwYyjMtwtk&t=140s) A comprehensive feature management solution requires an SDK, a backend, and a UI accessible to non-developers.
- [3:27](https://www.youtube.com/watch?v=JNwYyjMtwtk&t=207s) A live demo using a React application shows changing default values, setting up user targeting, and performing A/B testing.
- [4:32](https://www.youtube.com/watch?v=JNwYyjMtwtk&t=272s) The demo continues by showing generic alpha user groups and time-based rules evaluated through the UI and REST API.
- [6:48](https://www.youtube.com/watch?v=JNwYyjMtwtk&t=408s) The speaker shares production scale metrics and unique system characteristics like hierarchical, typed configurations and Git integration.
- [7:49](https://www.youtube.com/watch?v=JNwYyjMtwtk&t=469s) The architecture supports editable schemas, multiple databases, cloud-native deployments, and improves developer velocity and release safety.

## Takeaways

- Adopt feature flags to decouple deployment from feature release and reduce production crashes.
- Use hierarchical and typed feature configurations to avoid complex conditional logic in application code.
- Empower product managers and QA teams with a dedicated UI to manage targeting rules and A/B tests.

## Questions this talk answers

- How does Tweek handle hierarchical and typed configurations compared to traditional boolean flag solutions?
- What database options and scalability mechanisms are supported by the system?
- How can non-developers safely update feature flags and targeting rules in production?

## Technologies

React, Redis, CouchBase, MongoDB, Kubernetes, Pulumi

## Tags

ab testing, configuration management, developer velocity, feature flags, open source
