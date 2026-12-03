# Detection of malicious footprints in large scale DNS traffic

- Speaker: [Ada Sharoni](/wiki/speakers/ada-sharoni.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=Ni0o7uhpTfQ
- Transcript: [/transcripts/2017/37-Ni0o7uhpTfQ.md](/transcripts/2017/37-Ni0o7uhpTfQ.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Machine Learning](/wiki/topics/machine-learning.md), [Debugging](/wiki/topics/debugging.md), [Data Engineering](/wiki/topics/data-engineering.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how malicious activities such as botnets and malware operate at scale using DNS traffic and how global Content Delivery Networks can detect them. By leveraging massive datasets and machine learning algorithms, security systems can identify anomalous domain patterns and command-and-control communications. The audience learns about the architecture of large-scale threat detection and the continuous cat-and-mouse game between attackers and security defenders.

## Key points

- [1:13](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=73s) DNS acts as the phone book of the internet, translating domain names to IP addresses across billions of queries.
- [3:41](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=221s) Cybercriminals employ various monetization strategies, including credential theft, corporate breaches, ransomware, and attacking botnets.
- [6:49](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=409s) Malware infections typically require an initial vector like browser vulnerabilities or default administrative passwords to gain access.
- [12:05](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=725s) Botnets rely on command-and-control servers, often utilizing hardcoded IP addresses or domain names to receive instructions.
- [14:11](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=851s) Attackers evade traditional blocks by using domain generation algorithms or rotating through compromised consumer routers.
- [17:20](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=1040s) Processing billions of daily DNS records requires big data infrastructure and distributed computing platforms like Spark.
- [18:25](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=1105s) Machine learning models analyze feature extraction and global snapshots to flag anomalous communication patterns in real-time.
- [20:34](https://www.youtube.com/watch?v=Ni0o7uhpTfQ&t=1234s) Next-generation security defenses route suspicious traffic to isolated environments for inspection instead of immediately blocking it.

## Takeaways

- Utilize big data frameworks to process and analyze massive streams of network telemetry for threat detection.
- Look beyond static IP addresses and focus on behavioral anomalies and domain-hopping patterns to catch advanced botnets.
- Balance security thresholds carefully to minimize false positives and avoid disrupting legitimate users.

## Questions this talk answers

- How can you detect malicious command-and-control traffic when attackers constantly rotate domains?
- What kind of big data architecture is required to process billions of DNS requests in near real-time?
- How do you handle false positives when automatically blocking suspicious domains at scale?

## Technologies

Spark, DNS

## Tags

anomaly detection, big data, botnets, cybersecurity, dns, machine learning, threat detection
