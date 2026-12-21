# Who's Running Something on Our Servers at 3 AM?

- Speaker: [Yoni Lindenfeld](/wiki/speakers/yoni-lindenfeld.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=TwriK47qEIg
- Transcript: [/transcripts/2026/19-TwriK47qEIg.md](/transcripts/2026/19-TwriK47qEIg.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Cloud Computing](/wiki/topics/cloud.md), [Security](/wiki/topics/security.md), [Infrastructure](/wiki/topics/infrastructure.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a detective-like story about investigating a mysterious spike in cloud costs and outbound data traffic that occurred late at night. After analyzing access patterns, file types, and contents with the help of automated tools, the team discovered that pirates were using their file storage buckets to stream World Cup matches. The talk highlights how creative modern attackers can be and emphasizes the critical importance of robust monitoring and fast incident response.

## Key points

- [1:11](https://www.youtube.com/watch?v=TwriK47qEIg&t=71s) Late-night anomaly alerts revealed massive data egress originating from one of the cloud storage buckets.
- [2:07](https://www.youtube.com/watch?v=TwriK47qEIg&t=127s) Investigation into the traffic source showed that downloads were coming from the user-uploaded files bucket, which used unguessable public URLs.
- [3:06](https://www.youtube.com/watch?v=TwriK47qEIg&t=186s) Analysis of the downloaded files revealed binary data in a streaming format, which was successfully converted into playable video files using automated scripts.
- [4:05](https://www.youtube.com/watch?v=TwriK47qEIg&t=245s) The investigation uncovered that a pirate had abused the platform to illegally stream World Cup matches to viewers on Egyptian television.
- [5:00](https://www.youtube.com/watch?v=TwriK47qEIg&t=300s) The speaker concludes that preventing such sophisticated attacks is extremely difficult, making fast detection, heavy monitoring, and rapid response essential.

## Takeaways

- Implement strict cloud cost and network traffic monitoring to detect anomalies early.
- Investigate recurring unusual traffic patterns instead of dismissing them as random glitches.
- Be aware that attackers creatively abuse legitimate features like public file URLs for unintended purposes.

## Questions this talk answers

- How can you detect unauthorized data egress from cloud storage buckets?
- What steps should a development team take when investigating unusual spikes in cloud infrastructure costs?

## Technologies

Amazon S3, MP4

## Tags

cloud costs, incident response, monitoring, security, storage
