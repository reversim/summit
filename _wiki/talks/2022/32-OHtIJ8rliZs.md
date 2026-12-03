# Jam session: Jamming the world for fun and profit (or just for fun)

- Speaker: [Ran Bar-Zik](/wiki/speakers/ran-bar-zik.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=OHtIJ8rliZs
- Transcript: [/transcripts/2022/32-OHtIJ8rliZs.md](/transcripts/2022/32-OHtIJ8rliZs.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Networking](/wiki/topics/networking.md), [IoT](/wiki/topics/iot.md), [Security](/wiki/topics/security.md), [Distributed Systems](/wiki/topics/distributed-systems.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the physics, software protocols, and legal implications of jamming wireless signals, primarily focusing on stopping disruptive karaoke sessions. The speaker examines how radio frequency jamming, Wi-Fi deauthentication attacks, and Bluetooth flooding can be technically implemented using affordable hardware like Raspberry Pi and microcontrollers. While these techniques offer practical ways to deal with noisy neighbors, the speaker highlights the severe legal risks and criminal penalties involved in interfering with government and military communications. Ultimately, the audience learns the fundamentals of electromagnetic radiation, wireless vulnerabilities, and how to protect their own networks from similar attacks.

## Key points

- [3:16](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=196s) The speaker outlines the agenda of the talk, covering the legal consequences of jamming, physics of electromagnetic radiation, and attacks on Wi-Fi and Bluetooth.
- [4:17](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=257s) Interfering with state-allocated radio frequencies is illegal under communication laws and carries severe criminal penalties.
- [8:00](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=480s) Electromagnetic radiation encompasses a wide spectrum, and understanding its frequency in Hertz is essential for wireless communication and jamming.
- [14:13](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=853s) Radio signals can be jammed or interfered with by broadcasting on the same frequency using specialized hardware or a Raspberry Pi.
- [17:16](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=1036s) Wi-Fi operates on specific frequency bands and can be disrupted accidentally by household appliances like microwaves or intentionally via protocol attacks.
- [19:17](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=1157s) A deauthentication attack exploits protocol vulnerabilities and lack of MAC address validation to disconnect devices from a Wi-Fi network.
- [24:16](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=1456s) Bluetooth is a frequency-hopping protocol that is harder to jam, but cheap devices can still be targeted using flooding techniques.
- [29:00](https://www.youtube.com/watch?v=OHtIJ8rliZs&t=1740s) Low-cost microcontrollers like the ESP32 can be programmed to scan for local wireless devices and continuously flood them to neutralize unwanted audio sources.

## Takeaways

- Understand the legal and criminal risks associated with transmitting unauthorized radio frequencies or interfering with communications.
- Learn how Wi-Fi deauthentication attacks work and why using modern security protocols like WPA3 and VPNs is crucial for network protection.
- Explore how low-cost microcontrollers can be used to interact with or disrupt local wireless frequencies.

## Questions this talk answers

- How do wireless jamming attacks work at the physical and protocol levels?
- What are the legal implications and risks of interfering with radio frequencies?
- How can developers protect their wireless networks from deauthentication and flooding attacks?

## Technologies

Wi-Fi, Bluetooth, Raspberry Pi, ESP32, Python, C Sharp, JavaScript

## Tags

bluetooth, hardware hacking, network protocols, radio frequencies, wifi jamming, wireless security
