# What the Premier League can teach us about Zero Trust Security

- Speaker: [Michal Davidson](/wiki/speakers/michal-davidson.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=YSC6mVUx25w
- Transcript: [/transcripts/2022/33-YSC6mVUx25w.md](/transcripts/2022/33-YSC6mVUx25w.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Architecture](/wiki/topics/architecture.md), [Networking](/wiki/topics/networking.md), [Cloud Computing](/wiki/topics/cloud.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the principles of Zero Trust Security by drawing parallels with the video security and pay-TV industries, which have practiced these concepts since 1995. The speaker highlights how modern challenges like cloud computing, hybrid work, and IoT devices make traditional network perimeters obsolete, requiring continuous validation instead. The audience learns that enterprise security can adopt proven lessons from content protection, such as managing device identity, encryption, and maintaining a healthy paranoia. Ultimately, the speaker provides practical tips for implementing Zero Trust in legacy and modern systems alike.

## Key points

- [2:13](https://www.youtube.com/watch?v=YSC6mVUx25w&t=133s) Zero Trust is a fundamental mindset shift that relies on continuous validation of users, devices, and actions rather than trusting the network perimeter.
- [3:19](https://www.youtube.com/watch?v=YSC6mVUx25w&t=199s) While enterprise Zero Trust gained mainstream attention around 2003 and later via NIST in 2020, the pay-TV and video security industry has applied Zero Trust architecture since 1995.
- [5:37](https://www.youtube.com/watch?v=YSC6mVUx25w&t=337s) Traditional enterprise security resembled a parking lot where perimeter entry granted free movement, creating major vulnerabilities when attackers stole credentials.
- [7:47](https://www.youtube.com/watch?v=YSC6mVUx25w&t=467s) The rise of cloud environments, multi-cloud architectures, and hybrid work from home or public Wi-Fi networks broke traditional security boundaries.
- [16:04](https://www.youtube.com/watch?v=YSC6mVUx25w&t=964s) The video security industry operates on strict Zero Trust principles because content piracy is rampant and users will exploit loopholes if trusted implicitly.
- [18:34](https://www.youtube.com/watch?v=YSC6mVUx25w&t=1114s) Video protection relies on complex cryptography, unique device keys, and conditional access rather than trusting the client or the underlying network.
- [21:59](https://www.youtube.com/watch?v=YSC6mVUx25w&t=1319s) In bring-your-device and cloud environments without hardware enclaves, developers face the risk of clone attacks where encryption keys are duplicated.
- [27:24](https://www.youtube.com/watch?v=YSC6mVUx25w&t=1644s) Implementing Zero Trust is a journey that requires identifying high-value assets, encrypting data in flight and at rest, and ensuring uniform logging for future anomaly detection.

## Takeaways

- Never blindly trust the internal corporate network; implement continuous validation for all actions and requests.
- Identify your most valuable digital assets and prioritize applying strong encryption and strict access controls to them first.
- Design systems with uniform logging, monitoring, and events to prepare for future machine learning-based security analytics.
- Adopt a paranoid mindset regarding client-side security and assume that software keys can be targeted by clone attacks.

## Questions this talk answers

- How does Zero Trust differ from traditional network perimeter security?
- What lessons can enterprise software engineers learn from video digital rights management?
- How can developers protect encryption keys against clone attacks when building software for unmanaged devices?

## Technologies

AWS, Azure, Google Cloud, Samsung Knox, iOS

## Tags

access control, cloud security, encryption, security architecture, video security, zero trust
