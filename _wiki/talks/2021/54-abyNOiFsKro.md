# How I Used "Cyber" to Beat my Little Brother

- Speaker: [Akiva Schiff Blass](/wiki/speakers/akiva-schiff-blass.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=abyNOiFsKro
- Transcript: [/transcripts/2021/54-abyNOiFsKro.md](/transcripts/2021/54-abyNOiFsKro.md)
- Language: Hebrew · Type: talk · Level: intro
- Topics: [Security](/wiki/topics/security.md), [Microservices](/wiki/topics/microservices.md), [Debugging](/wiki/topics/debugging.md), [Networking](/wiki/topics/networking.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a lighthearted story about using an HTTP proxy to inspect mobile game traffic while pretending to work. By intercepting network requests, the speaker discovered that the game server was sending all possible valid words for the board and accepting client-submitted scores without validation. This security flaw allowed the speaker to easily win word games against a younger brother by manipulating the data. Ultimately, the talk highlights how accessible network traffic inspection is and serves as a reminder to developers not to trust client-side data.

## Key points

- [0:11](https://www.youtube.com/watch?v=abyNOiFsKro&t=11s) A manager suggested that the speaker learn how to use an HTTP proxy for development tasks.
- [0:11](https://www.youtube.com/watch?v=abyNOiFsKro&t=11s) An HTTP proxy allows routing a phone's internet traffic through a computer to inspect HTTP requests and responses.
- [0:11](https://www.youtube.com/watch?v=abyNOiFsKro&t=11s) While playing a mobile word game, the speaker noticed API calls passing user profile data and game states through the proxy.
- [0:11](https://www.youtube.com/watch?v=abyNOiFsKro&t=11s) Inspecting the game's initial API response revealed a field containing all the correct words for the current board.
- [0:11](https://www.youtube.com/watch?v=abyNOiFsKro&t=11s) The speaker noticed that POST requests at the end of a game were sending the final score and word list directly to the server.
- [0:11](https://www.youtube.com/watch?v=abyNOiFsKro&t=11s) By editing and replaying the POST requests, the speaker was able to manipulate scores and win games against their brother.

## Takeaways

- Use an HTTP proxy to debug mobile applications and inspect network traffic easily.
- Never trust data sent from the client side, including scores and game validation logic.
- Avoid storing sensitive game data or answers where they can be easily read by clients.

## Questions this talk answers

- How can I inspect HTTP traffic coming from a mobile device on my computer?
- Why is it dangerous to calculate and accept scores directly from the client side?
- How do API responses expose unintended data to mobile application users?

## Technologies

Python

## Tags

api security, debugging, http proxy, mobile games, security
