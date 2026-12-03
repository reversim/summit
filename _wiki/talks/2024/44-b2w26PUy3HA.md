# How to Spy on Your Neighbors: Discover What You Can't See

- Speaker: [Noa Bratman Tomer Lev](/wiki/speakers/noa-bratman-tomer-lev.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=b2w26PUy3HA
- Transcript: [/transcripts/2024/44-b2w26PUy3HA.md](/transcripts/2024/44-b2w26PUy3HA.md)
- Language: Hebrew · Type: talk · Level: intro
- Topics: [Security](/wiki/topics/security.md), [Networking](/wiki/topics/networking.md), [IoT](/wiki/topics/iot.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the cybersecurity risks associated with Internet of Things (IoT) devices in home and office environments. The speakers demonstrate how an attacker can infiltrate a home network, perform reconnaissance using tools like Nmap, and exploit unsecure devices such as a smart camera. Finally, the audience learns practical defensive strategies, including network segmentation and proper password management, to secure their personal networks.

## Key points

- [2:30](https://www.youtube.com/watch?v=b2w26PUy3HA&t=150s) The Internet of Things (IoT) consists of everyday physical devices embedded with sensors and communication modules that are becoming increasingly common.
- [3:42](https://www.youtube.com/watch?v=b2w26PUy3HA&t=222s) As connectivity grows, IoT devices introduce significant security risks by acting as entry vectors for attackers or becoming directly controlled targets.
- [8:12](https://www.youtube.com/watch?v=b2w26PUy3HA&t=492s) The first phase of an attack on a network is discovery, where a malicious actor identifies active devices and looks for the weakest link.
- [12:48](https://www.youtube.com/watch?v=b2w26PUy3HA&t=768s) Network reconnaissance techniques include passive sniffing, which listens to traffic quietly, and active probing, which generates traffic to discover devices.
- [16:59](https://www.youtube.com/watch?v=b2w26PUy3HA&t=1019s) An attacker who gains access to a Wi-Fi network can use network scanning tools like Nmap to map out the subnet and find vulnerable devices.
- [19:29](https://www.youtube.com/watch?v=b2w26PUy3HA&t=1169s) Open ports and unencrypted protocols like RTSP on poorly secured devices can be exploited to stream video feeds or take control.
- [21:38](https://www.youtube.com/watch?v=b2w26PUy3HA&t=1298s) Every connected device in a home is discoverable and potentially vulnerable, requiring careful evaluation before integration.
- [23:49](https://www.youtube.com/watch?v=b2w26PUy3HA&t=1429s) Network segmentation allows users to isolate smart home devices from guest or primary networks to limit potential damage.

## Takeaways

- Carefully evaluate whether smart home devices are necessary before bringing them into your network.
- Change default passwords on all routers, Wi-Fi networks, and IoT devices immediately.
- Use network segmentation on your router to separate guest traffic from sensitive smart home devices.

## Questions this talk answers

- How do attackers discover vulnerable IoT devices once they connect to a local network?
- What practical steps can developers and homeowners take to secure unmanaged IoT devices that lack antivirus support?
- How does network segmentation protect sensitive home devices from compromised guest devices?

## Technologies

Wi-Fi, Bluetooth, Nmap, Wireshark, VLC, OpenWrt, Python, HTTP, RTSP, Telnet, ARP, SNMP

## Tags

cybersecurity, home network, iot security, network scanning, penetration testing, vulnerabilities
