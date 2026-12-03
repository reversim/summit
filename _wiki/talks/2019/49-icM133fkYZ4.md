# Sboblegate - how the famous Internet Guru Forced me to roll back the Change...

- Speaker: [Tzvika Barenholz](/wiki/speakers/tzvika-barenholz.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=icM133fkYZ4
- Transcript: [/transcripts/2019/49-icM133fkYZ4.md](/transcripts/2019/49-icM133fkYZ4.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Product Management](/wiki/topics/product-management.md), [Startups](/wiki/topics/startups.md), [Algorithms](/wiki/topics/algorithms.md), [Debugging](/wiki/topics/debugging.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk shares a post-mortem story from the development of a social network's friend suggestion feature years ago. The speaker explains how optimizing metrics like click-through rates led the platform to inadvertently promote internet celebrities over real-life acquaintances, clashing with the intended social dynamics. After attempting to fix the algorithm, a complaint from a prominent influencer forced an immediate rollback of the change. Ultimately, the audience learns valuable lessons about the limits of percentage-based experiments and the hidden systemic effects in networked products.

## Key points

- [1:10](https://www.youtube.com/watch?v=icM133fkYZ4&t=70s) The speaker managed a young product team responsible for the friend suggestion feature in a newly launched social network competing with Facebook.
- [2:12](https://www.youtube.com/watch?v=icM133fkYZ4&t=132s) The team decided to let click-through rates determine whether to suggest real-life acquaintances or tech celebrities.
- [3:20](https://www.youtube.com/watch?v=icM133fkYZ4&t=200s) Users increasingly clicked on celebrities, turning the platform's feed into something resembling Twitter rather than Facebook.
- [5:32](https://www.youtube.com/watch?v=icM133fkYZ4&t=332s) The team decided to tweak the algorithm to favor close acquaintances over popular internet figures.
- [6:33](https://www.youtube.com/watch?v=icM133fkYZ4&t=393s) Days after the release, an executive panicked in the middle of the night and ordered an immediate rollback of the feature.
- [7:33](https://www.youtube.com/watch?v=icM133fkYZ4&t=453s) The algorithm change had caused a massive drop in the follower growth rate of a major internet guru, prompting his complaint to top management.
- [14:00](https://www.youtube.com/watch?v=icM133fkYZ4&t=840s) Standard percentage-based A/B testing failed to catch this network-wide systemic impact because the influencer was still getting traffic from unaffected user segments.
- [15:19](https://www.youtube.com/watch?v=icM133fkYZ4&t=919s) Products with strong network effects require alternative testing strategies, such as switchback or post-tests, rather than standard incremental rollouts.

## Takeaways

- Products with heavy network effects must be designed correctly from day one because early momentum creates an irreversible path.
- Traditional percentage-based A/B testing can completely miss systemic, network-wide impacts that only surface when a feature affects 100% of the users.
- Product managers must anticipate unintended consequences and second-order effects, especially regarding how changes impact key influencers.

## Questions this talk answers

- How do you properly test features with strong network effects when standard percentage-based A/B testing falls short?
- What strategies can product teams use to balance engagement metrics with the intended long-term vision of a platform?
- How should engineering and product teams handle stakeholder pressure and emergency rollbacks caused by influential users?

## Technologies

Android

## Tags

a/b testing, algorithms, network effects, post mortem, product management, social networks
