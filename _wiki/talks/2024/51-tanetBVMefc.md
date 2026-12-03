# DRYing up your CI/CD with Git Rebase

- Speaker: [Erik Zaadi](/wiki/speakers/erik-zaadi.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=tanetBVMefc
- Transcript: [/transcripts/2024/51-tanetBVMefc.md](/transcripts/2024/51-tanetBVMefc.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Developer Experience](/wiki/topics/developer-experience.md), [DevOps](/wiki/topics/devops.md), [Performance](/wiki/topics/performance.md), [Productivity](/wiki/topics/productivity.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how to optimize CI/CD pipelines and reduce build times by properly managing Git history. The speaker argues that standard merge commits and platform-generated merge buttons often invalidate build caches by altering commit hashes, forcing pipelines to re-run tests unnecessarily. By utilizing git rebase and fast-forward merges, developers can preserve exact commit hashes from feature branches to the main branch, thus reusing previously built artifacts. Ultimately, the audience learns practical Git workflows to clean up their commit logs and speed up their CI/CD cycles.

## Key points

- [0:00](https://www.youtube.com/watch?v=tanetBVMefc) The speaker introduces the topic of using git rebase to improve CI/CD workflows.
- [1:00](https://www.youtube.com/watch?v=tanetBVMefc&t=60s) Long CI/CD build times and unnecessary duplicate test runs are common pain points in software development.
- [2:01](https://www.youtube.com/watch?v=tanetBVMefc&t=121s) Standard merge commits and platform UI merge buttons alter commit metadata and hashes, breaking the ability to reuse build artifacts.
- [3:05](https://www.youtube.com/watch?v=tanetBVMefc&t=185s) Avoiding merge commits and keeping a clean linear history allows the exact same commit hash to travel from the feature branch to main.
- [4:05](https://www.youtube.com/watch?v=tanetBVMefc&t=245s) Using git rebase enables developers to squash messy commit messages, pull main changes cleanly, and push updates safely with lease options.
- [5:11](https://www.youtube.com/watch?v=tanetBVMefc&t=311s) Merging into the main branch with a fast-forward strategy prevents CI/CD pipelines from redundantly rebuilding unchanged code.

## Takeaways

- Use git rebase instead of merge commits to maintain identical commit hashes between feature branches and main.
- Leverage interactive rebasing to clean up and squash redundant commit messages before pushing.
- Use fast-forward merges when merging to main to preserve build artifacts and prevent redundant CI/CD runs.

## Questions this talk answers

- How does git rebase help save CI/CD build time?
- Why do standard merge commits cause CI/CD pipelines to rebuild code?
- How can I keep a clean commit history while working on a feature branch?

## Technologies

Git, GitHub, Docker

## Tags

build optimization, ci/cd, developer productivity, git, version control
