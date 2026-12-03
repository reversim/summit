# Node Save The Trees

- Speaker: [Galia Ruppin](/wiki/speakers/galia-ruppin.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=7L_xe5Ze5EI
- Transcript: [/transcripts/2022/28-7L_xe5Ze5EI.md](/transcripts/2022/28-7L_xe5Ze5EI.md)
- Language: Hebrew · Type: talk · Level: general
- Topics: [DevOps](/wiki/topics/devops.md), [Open Source](/wiki/topics/open-source.md), [Data Science](/wiki/topics/data-science.md), [Engineering Culture](/wiki/topics/engineering-culture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares the story of creating an open-source system designed to help people protect trees in their neighborhoods. After witnessing a large tree being cut down, the speaker investigated the alarming rate of tree removal in Israel and discovered that while cutting down mature trees requires a special permit and a public notification period, citizens rarely find out in time to object. By partnering with an open-source civic technology organization, the speaker helped build a system that aggregates tree-cutting permits and sends automated location-based alerts to users. Ultimately, the talk demonstrates how open-source software and technology can bridge the gap between bureaucratic data and civic action, empowering communities to save trees and protect public interests.

## Key points

- [1:17](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=77s) The speaker witnessed a massive ficus tree being cut down on the way to work, which sparked the motivation to build a protective system.
- [2:28](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=148s) Statistics reveal that hundreds of thousands of trees are cut down annually in Israel, far outpacing the slow growth rate of newly planted trees.
- [5:32](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=332s) Although Israeli law requires a 14-day public objection period after a tree-cutting permit is published, citizens usually miss this window because the data is scattered and obscure.
- [7:48](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=468s) The speaker partnered with an existing open-source volunteer civic organization to leverage their infrastructure and community reach.
- [8:49](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=529s) The technical challenge involved writing scrapers to collect unstructured and scattered data from multiple sources, predominantly starting with the Ministry of Agriculture.
- [11:59](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=719s) Geocoding tools powered by OpenStreetMap were used to transform plain text addresses from the permit tables into geographic points displayable on a map.
- [13:00](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=780s) An automated background job checks the database for new records and sends email alerts to subscribed users based on their geographic location.
- [18:13](https://www.youtube.com/watch?v=7L_xe5Ze5EI&t=1093s) The system successfully empowered local activists to file appeals and halt destructive tree-cutting and unauthorized development projects across the country.

## Takeaways

- Leverage existing open-source communities and infrastructure instead of building everything from scratch when launching a civic tech project.
- Keep architectures and codebases simple and maintainable to ensure long-term sustainability, especially in volunteer-driven organizations.
- Combine technical solutions with legal and domain-specific guides so that users know not just about an issue, but how to take practical action.

## Questions this talk answers

- How can you scrape and unify unstructured data from multiple government sources when an official API is missing?
- What architectural strategies make an open-source project sustainable when relying entirely on volunteer maintenance?
- How do you implement a location-based notification system using geographic data and geocoding services?

## Technologies

Node.js, AWS, OpenStreetMap

## Tags

automation, civic tech, community organizing, environment, geocoding, open source, web scraping
