# How hackers destroyed Mat Honan's life

- Speaker: [Moria Ahi Mordehai](/wiki/speakers/moria-ahi-mordehai.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=zxJ7j-Xwc_4
- Transcript: [/transcripts/2017/17-zxJ7j-Xwc_4.md](/transcripts/2017/17-zxJ7j-Xwc_4.md)
- Language: Hebrew · Type: ignite · Level: general
- Topics: [Security](/wiki/topics/security.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker tells the true story of how a journalist's entire digital life was destroyed by hackers in just one hour using social engineering and interconnected account vulnerabilities. The talk details the step-by-step chain reaction, beginning with a public email address and exploiting weak customer support policies at Amazon and Apple. The audience learns how seemingly harmless data points across different services can be combined by attackers to bypass authentication mechanisms. Ultimately, the speaker emphasizes the critical importance of implementing two-factor authentication to prevent such devastating attacks.

## Key points

- [0:09](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=9s) The speaker introduces the devastating case of a technology writer whose digital life was wiped out by hackers in one hour.
- [1:09](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=69s) Attackers used the victim's public Gmail address to discover a backup recovery address associated with Apple on Google's password recovery page.
- [1:09](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=69s) Using domain registration lookup tools, the hackers found the victim's physical address to impersonate him when calling Amazon support.
- [2:25](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=145s) The hackers successfully added a fake credit card to Amazon and then used it to add a new email address to the account.
- [2:25](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=145s) Amazon displayed the last four digits of the victim's real credit card, which Apple support accepted as valid proof of identity.
- [3:26](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=206s) With access to the Apple account, the hackers reset the Gmail password, remotely wiped the victim's devices, and hijacked his Twitter account.
- [4:27](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=267s) The speaker highlights that this complex breach was executed entirely through social engineering without writing a single line of code.
- [4:27](https://www.youtube.com/watch?v=zxJ7j-Xwc_4&t=267s) The speaker concludes that enabling two-factor authentication across all services is the essential defense against this type of attack.

## Takeaways

- Always enable two-factor authentication on every online account, especially email and cloud services.
- Be cautious about exposing personal information like your email address and physical address publicly.
- Understand how different online services trust each other's authentication data, creating cascading security risks.

## Questions this talk answers

- How can attackers chain vulnerabilities across multiple independent service providers to compromise an account?
- Why are customer support verification policies often the weakest link in digital security?
- How does enabling two-factor authentication prevent social engineering attacks based on password resets?

## Technologies

Google, Amazon, Apple, Gmail, Twitter, Google Authenticator

## Tags

account security, authentication, privacy, security, social engineering
