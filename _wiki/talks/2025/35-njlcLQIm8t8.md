# Breakin ‘Em All – Overcoming Pokemon’s Go Anti-Cheat Mechanism

- Speaker: [Tal Skverer](/wiki/speakers/tal-skverer.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=njlcLQIm8t8
- Transcript: [/transcripts/2025/35-njlcLQIm8t8.md](/transcripts/2025/35-njlcLQIm8t8.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Open Source](/wiki/topics/open-source.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Mobile Development](/wiki/topics/mobile-development.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker recounts a personal adventure from 2016 involving the reverse engineering of a popular mobile game's API to build a local radar scanner. Faced with strict anti-cheat mechanisms like certificate pinning and encrypted payloads, the speaker joined a collaborative online hacker community for a high-intensity hackathon. Through traffic sniffing, protocol analysis, and dynamic instrumentation, the team successfully bypassed the game's security measures. The talk highlights the technical challenges of mobile game security and the power of grassroots developer communities.

## Key points

- [3:30](https://www.youtube.com/watch?v=njlcLQIm8t8&t=210s) The speaker used an HTTP proxy to inspect network traffic between the mobile application and the game servers.
- [4:41](https://www.youtube.com/watch?v=njlcLQIm8t8&t=281s) The network protocol was identified as Protocol Buffers (Protobuf) used for serialized data exchange.
- [8:01](https://www.youtube.com/watch?v=njlcLQIm8t8&t=481s) By analyzing game identifiers and message structures, the specific API request for fetching nearby map objects was discovered.
- [14:36](https://www.youtube.com/watch?v=njlcLQIm8t8&t=876s) The game introduced certificate pinning, which blocked standard proxy sniffing, requiring dynamic reverse engineering to bypass.
- [18:47](https://www.youtube.com/watch?v=njlcLQIm8t8&t=1127s) Static and dynamic analysis tools were used to examine both Java and native C++ code to locate the function generating cryptographic request signatures.
- [23:13](https://www.youtube.com/watch?v=njlcLQIm8t8&t=1393s) The encryption algorithm protecting the request payload was identified as a custom implementation resembling CBC mode.
- [25:18](https://www.youtube.com/watch?v=njlcLQIm8t8&t=1518s) Through active probing and collaboration with an online hacker community, the required fields within the encrypted signature payload were successfully reverse-engineered.

## Takeaways

- HTTP proxies and packet inspection are effective first steps for analyzing mobile application network protocols.
- Dynamic instrumentation tools allow developers to hook into runtime functions and bypass certificate pinning.
- Understanding binary structures and native code is essential when dealing with obfuscated mobile security mechanisms.

## Questions this talk answers

- How can you intercept and inspect HTTPS traffic from a mobile application using a proxy?
- What steps are involved in bypassing certificate pinning during mobile app penetration testing?
- How do you locate and analyze cryptographic signing functions in native mobile binaries?

## Technologies

Python, Java, C++, Protocol Buffers, Fiddler, Frida, Xposed, IDA, Ghidra, JADX

## Tags

community collaboration, cryptography, mobile security, network sniffing, protocol buffers, reverse engineering
