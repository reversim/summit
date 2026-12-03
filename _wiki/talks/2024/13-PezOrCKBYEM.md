# Stop using your ORM to manage your database schema

- Speaker: [Rotem Tamir](/wiki/speakers/rotem-tamir.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=PezOrCKBYEM
- Transcript: [/transcripts/2024/13-PezOrCKBYEM.md](/transcripts/2024/13-PezOrCKBYEM.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Databases](/wiki/topics/databases.md), [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md), [Software Engineering](/wiki/topics/software-engineering.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the common pitfalls of using Object-Relational Mappers (ORMs) to manage database schemas and migrations. The main argument is that treating database migrations as a localized problem within each programming language leads to outdated practices and severe production incidents. The audience learns about the declarative approach to database schema management and how treating database infrastructure separately can prevent costly outages.

## Key points

- [1:10](https://www.youtube.com/watch?v=PezOrCKBYEM&t=70s) The speaker shares a horror story from 2021 where adding an enum value to a user status in a Node.js application caused a major production incident.
- [3:28](https://www.youtube.com/watch?v=PezOrCKBYEM&t=208s) Modifying an enum type in MySQL improperly required the database to rewrite the entire table on disk, taking locks that caused a complete outage.
- [9:05](https://www.youtube.com/watch?v=PezOrCKBYEM&t=545s) Traditional migration tools rely on an imperative approach where developers must manually plan the exact steps, contrasting with modern declarative infrastructure tools like Terraform.
- [16:42](https://www.youtube.com/watch?v=PezOrCKBYEM&t=1002s) Database migrations carry high risks such as accidental data loss, failed deployments due to constraint violations, and breaking changes.
- [22:28](https://www.youtube.com/watch?v=PezOrCKBYEM&t=1348s) The industry needs to stop treating schema management as a localized problem for every ORM and instead adopt a shared infrastructure approach.
- [24:36](https://www.youtube.com/watch?v=PezOrCKBYEM&t=1476s) A schema loader interface allows any ORM or programming language to export its data model state so external tools can plan and apply migrations safely.

## Takeaways

- Avoid relying solely on ORM-generated imperative migrations for complex database schema changes.
- Adopt declarative database management to reduce mental overhead and let specialized tools calculate diffs automatically.
- Implement static analysis and linting for database migrations to catch breaking changes before reaching production.

## Questions this talk answers

- How can we prevent database locks and outages when performing schema migrations on large tables?
- What are the main differences between imperative and declarative database migration approaches?
- How can developers integrate database schema validation into their CI/CD pipelines?

## Technologies

MySQL, PostgreSQL, Node.js, Go, Sequelize, Ent, Atlas, Terraform, Kubernetes

## Tags

databases, devops, infrastructure, migrations, mysql, orm, postgres
