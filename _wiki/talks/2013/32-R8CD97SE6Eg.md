# Vagrant and Puppet, your ops sketching board

- Speaker: [Ronen Narkis](/wiki/speakers/ronen-narkis.md)
- Event: [Reversim Summit 2013](/wiki/years/2013.md)
- Video: https://www.youtube.com/watch?v=R8CD97SE6Eg
- Transcript: [/transcripts/2013/32-R8CD97SE6Eg.md](/transcripts/2013/32-R8CD97SE6Eg.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md), [Software Engineering](/wiki/topics/software-engineering.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The talk explores how to establish a rigorous, iterative development workflow for configuration management and infrastructure using Vagrant and Puppet. The speaker demonstrates how to build isolated sandboxes, manage complex software dependencies, and package software cleanly without polluting host machines. Through practical examples, the audience learns how to treat operations work as software development, making infrastructure repeatable and shareable.

## Key points

- [1:03](https://www.youtube.com/watch?v=R8CD97SE6Eg&t=63s) Introduction to Vagrant as a command-line tool for managing lightweight virtual machine boxes.
- [2:05](https://www.youtube.com/watch?v=R8CD97SE6Eg&t=125s) Spinning up a Vagrant box and understanding shared folders between the host and guest machines.
- [6:19](https://www.youtube.com/watch?v=R8CD97SE6Eg&t=379s) Configuring Vagrant environments using the Vagrantfile and integrating Puppet for automated provisioning.
- [10:48](https://www.youtube.com/watch?v=R8CD97SE6Eg&t=648s) Introducing an open-source tool created to solve dependency management, standard layout, and development workflows for Ops.
- [21:38](https://www.youtube.com/watch?v=R8CD97SE6Eg&t=1298s) Advanced use cases such as managing local development environments and multi-node clusters like Storm.
- [25:58](https://www.youtube.com/watch?v=R8CD97SE6Eg&t=1558s) Building software packages using FPM and standardizing the build process inside the development sandbox.
- [39:02](https://www.youtube.com/watch?v=R8CD97SE6Eg&t=2342s) Writing custom Vagrant extensions using middleware to implement local DNS resolution for virtual machines.

## Takeaways

- Treat infrastructure code as software development by using proper dependency management and project structures.
- Use lightweight virtual machine sandboxes to test configuration changes without polluting the host machine.
- Automate the packaging and provisioning lifecycle to make local environments easily reproducible.

## Questions this talk answers

- How can I set up an iterative development workflow for Puppet or Chef instead of testing directly on staging servers?
- How do I manage complex dependencies and multi-node clusters locally using Vagrant?
- How can I write custom Vagrant extensions or plugins to handle custom networking and DNS?

## Technologies

Vagrant, Puppet, Ruby, VirtualBox, Ubuntu, CentOS, Storm, Zookeeper, Nginx

## Tags

automation, dependency management, devops, infrastructure as code, puppet, vagrant, virtualization
