# Rise of the (content) chat bots - how NLP, search and recommendations play together

- Speaker: [Shaked Bar](/wiki/speakers/shaked-bar.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=gB_1mJ58aDk
- Transcript: [/transcripts/2016/27-gB_1mJ58aDk.md](/transcripts/2016/27-gB_1mJ58aDk.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Databases](/wiki/topics/databases.md), [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the engineering and algorithmic challenges of building a content chatbot for media publishers. The speaker discusses how to combine push-based content recommendations with pull-based search to deliver personalized news inside messaging platforms. The audience learns about natural language processing techniques, intent classification, entity extraction, and handling spelling mistakes in user inputs. Additionally, the presentation reviews usage statistics gathered from hundreds of thousands of real user interactions.

## Key points

- [3:24](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=204s) The speaker introduces the company's background in content discovery and recommendations across major news sites.
- [5:31](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=331s) Content chatbots combine pull-based search queries with push-based personalized recommendations into a single conversational interface.
- [7:38](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=458s) An analysis of one hundred thousand user inputs reveals user behavior patterns, query lengths, and unexpected non-search interactions.
- [12:55](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=775s) Natural language processing for chatbots requires focusing on a specific domain rather than attempting general-purpose semantic understanding.
- [15:01](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=901s) Intent classification uses regular expressions and pattern matching to map user messages to predefined conversational goals.
- [17:10](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=1030s) Entity extraction identifies specific people, locations, and topics by matching user input against a dynamic dictionary of article entities.
- [19:14](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=1154s) Elasticsearch is utilized as the underlying search and indexing infrastructure to retrieve relevant articles quickly.
- [22:40](https://www.youtube.com/watch?v=gB_1mJ58aDk&t=1360s) Historical query logs help solve the vocabulary gap where articles lack explicit keywords by linking past successful user searches to documents.

## Takeaways

- Combine search and recommendation engines to provide both user-driven discovery and automated personalized suggestions.
- Limit natural language processing scope to the specific domain of your application to achieve higher accuracy.
- Use smart spell correction focused specifically on domain entities rather than full dictionary corrections.

## Questions this talk answers

- How can you combine search functionality with recommendation systems inside a chatbot?
- What strategies can be used for entity extraction and intent classification in domain-specific chat applications?
- How do you handle spelling errors and missing keywords in user search queries?

## Technologies

Elasticsearch, Lucene

## Tags

chatbots, data analysis, elastic search, nlp, recommendation systems, search engines
