# Growth Marketing - It’s all Reverse Engineering

- Speaker: [Nathaniel Yanky Yankelevich](/wiki/speakers/nathaniel-yanky-yankelevich.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=BC-fBhvExlM
- Transcript: [/transcripts/2021/24-BC-fBhvExlM.md](/transcripts/2021/24-BC-fBhvExlM.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Product Management](/wiki/topics/product-management.md), [Data Science](/wiki/topics/data-science.md), [Algorithms](/wiki/topics/algorithms.md), [Startups](/wiki/topics/startups.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a personal journey from software development to growth marketing and explains how developers can apply reverse engineering techniques to online advertising platforms like Facebook. By treating ad algorithms as classifiers and running clever experiments with small budgets, developers can uncover how algorithms work, test assumptions, and optimize user acquisition. The main argument is that technical skills and scientific thinking give engineers a superpower to solve complex marketing problems and make a massive impact. Audience members learn the mechanics of ad auctions, attribution, and how to debug black-box systems.

## Key points

- [3:08](https://www.youtube.com/watch?v=BC-fBhvExlM&t=188s) Modern internet advertising relies on a massive collection of real-time auctions where advertisers bid on user attention.
- [6:18](https://www.youtube.com/watch?v=BC-fBhvExlM&t=378s) Advertising platforms calculate bids by multiplying the probability of a user taking a specific action by how much the advertiser is willing to pay.
- [9:26](https://www.youtube.com/watch?v=BC-fBhvExlM&t=566s) Attribution URLs contain rich query parameters that allow marketers to track exactly which ad, device, and campaign drove a user to the site.
- [15:43](https://www.youtube.com/watch?v=BC-fBhvExlM&t=943s) Developers can reverse engineer whether an ad platform's classifier actually knows certain user attributes by applying train-test splits and audience overlap tools.
- [23:06](https://www.youtube.com/watch?v=BC-fBhvExlM&t=1386s) To study how an online learning algorithm responds to different business values without spending a fortune, marketers can simulate events using low-cost proxy signals.
- [27:23](https://www.youtube.com/watch?v=BC-fBhvExlM&t=1643s) By setting high bids and limiting frequency capping in retargeting experiments, developers can analyze user behavior histograms to see how often people open the app.

## Takeaways

- Treat advertising platforms as black-box machine learning classifiers and use experimental design to test what they actually know.
- Use proxy events and low-cost actions to simulate expensive conversion scenarios when running marketing experiments.
- Analyze ad attribution URLs to extract valuable metadata about campaigns, placements, and user targeting.

## Questions this talk answers

- How do online advertising auctions calculate the optimal bid for a specific user?
- How can developers test what targeting attributes an ad platform's algorithm actually possesses?
- How can you run low-cost experiments on ad platforms without wasting large advertising budgets?

## Technologies

Facebook

## Tags

ad tech, algorithms, data analysis, experimentation, growth marketing, reverse engineering
