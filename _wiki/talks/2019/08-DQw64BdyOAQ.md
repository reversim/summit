# Track all users! How to locate & track users and bypass all those nagging privacy...

- Speaker: [Ran Bar Zik](/wiki/speakers/ran-bar-zik.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=DQw64BdyOAQ
- Transcript: [/transcripts/2019/08-DQw64BdyOAQ.md](/transcripts/2019/08-DQw64BdyOAQ.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Security](/wiki/topics/security.md), [Networking](/wiki/topics/networking.md), [Frontend](/wiki/topics/frontend.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores various techniques used by websites and tracking companies to bypass standard privacy mechanisms and track users across the internet. The presentation covers methods such as supercookies, eTags, DNS cookies, WebRTC IP leaks, browser fingerprinting, and password manager autocomplete exploits. The main argument is that standard privacy measures like clearing cookies or using incognito mode are often insufficient to prevent tracking. Ultimately, the audience learns both how tracking works under the hood and how to better defend their privacy.

## Key points

- [6:28](https://www.youtube.com/watch?v=DQw64BdyOAQ&t=388s) Cookies are the most common tracking mechanism in HTTP, but users can easily delete them or use incognito mode.
- [8:33](https://www.youtube.com/watch?v=DQw64BdyOAQ&t=513s) Supercookies attempt to recreate deleted browser cookies using alternative storage methods like Flash cache or HTML5 storage.
- [11:55](https://www.youtube.com/watch?v=DQw64BdyOAQ&t=715s) eTags can be abused by servers to recognize returning users even after they have cleared their browser cookies.
- [14:09](https://www.youtube.com/watch?v=DQw64BdyOAQ&t=849s) DNS cookies operate at a lower network level and can persist across browser clearing and router reboots.
- [18:19](https://www.youtube.com/watch?v=DQw64BdyOAQ&t=1099s) WebRTC can expose a user's internal IP address even when they are actively using a VPN to hide their location.
- [19:25](https://www.youtube.com/watch?v=DQw64BdyOAQ&t=1165s) Browser fingerprinting collects dozens of subtle hardware and software details to create a nearly unique identifier for each user.
- [23:47](https://www.youtube.com/watch?v=DQw64BdyOAQ&t=1427s) Password managers with autocomplete features can be tricked into filling hidden login forms, exposing user identities.

## Takeaways

- Clearing browser cookies and using incognito mode are not enough to guarantee privacy against advanced tracking techniques.
- Disable WebRTC in browser settings or use a VPN that explicitly blocks it to prevent IP leaks.
- Be cautious with password manager autocomplete features, as hidden forms can sometimes extract your credentials.

## Questions this talk answers

- How can websites track users even after they clear their browser cookies and cache?
- What is browser fingerprinting and how does it uniquely identify users?
- How can a VPN user still accidentally leak their real IP address through the browser?

## Technologies

JavaScript, HTML5, HTTP, DNS, WebRTC

## Tags

cookies, fingerprinting, networking, privacy, security, tracking, web development
