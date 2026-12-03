# Open Source in Israel - re:dash

- Speaker: [Arik Fraimovitch](/wiki/speakers/arik-fraimovitch.md)
- Event: [Reversim Summit 2014](/wiki/years/2014.md)
- Video: https://www.youtube.com/watch?v=41TgPVkmJqA
- Transcript: [/transcripts/2014/24-41TgPVkmJqA.md](/transcripts/2014/24-41TgPVkmJqA.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Data Science](/wiki/topics/data-science.md), [Open Source](/wiki/topics/open-source.md), [Databases](/wiki/topics/databases.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces Redash, an open-source tool created to solve data visualization and sharing challenges within companies dealing with billions of events. Born out of an internal hackathon, the tool provides a web interface for writing SQL queries, sharing them via URLs, and building collaborative dashboards. The audience learns how open-sourcing internal tools can address common organizational pain points around data accessibility.

## Key points

- [0:08](https://www.youtube.com/watch?v=41TgPVkmJqA&t=8s) The speaker introduces Redash, an open-source project created at their company and released to the world a few months prior.
- [0:08](https://www.youtube.com/watch?v=41TgPVkmJqA&t=8s) The company processes billions of events monthly into Redshift, which handles storage and querying well but leaves a gap in data sharing and visualization.
- [1:31](https://www.youtube.com/watch?v=41TgPVkmJqA&t=91s) Traditional enterprise BI tools were discarded because they tried to run heavy queries like select-star on massive datasets and had too steep a learning curve.
- [2:39](https://www.youtube.com/watch?v=41TgPVkmJqA&t=159s) Redash was originally conceived during a company hackathon to provide a simpler web interface for writing SQL, since most employees already knew basic SQL.
- [3:42](https://www.youtube.com/watch?v=41TgPVkmJqA&t=222s) Every query in Redash gets a unique URL, allowing team members to share live data queries instead of static CSV or Excel files.
- [3:42](https://www.youtube.com/watch?v=41TgPVkmJqA&t=222s) Users can fork existing queries, build visualizations like charts and graphs easily, and assemble them into shared dashboards.
- [4:43](https://www.youtube.com/watch?v=41TgPVkmJqA&t=283s) Beyond Redshift, the tool now supports other databases like PostgreSQL and MySQL through community contributions, with room for more.

## Takeaways

- Build internal tools during hackathons to solve real organizational bottlenecks.
- Leverage existing SQL skills across the company instead of forcing complex proprietary BI software.
- Share queries using unique URLs to improve transparency and collaboration instead of passing static files.

## Questions this talk answers

- How can companies make large datasets accessible to non-engineers without complex BI tools?
- What are the benefits of using URL-based query sharing over traditional spreadsheet exports?
- How can an internal hackathon project successfully transition into an open-source project?

## Technologies

Redash, Amazon Redshift, PostgreSQL, MySQL, Graphite

## Tags

business intelligence, dashboards, data visualization, open source, sql
