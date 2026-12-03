# Strength in weakness: JavaScript memory management and weak references

- Speaker: [Dan Shappir](/wiki/speakers/dan-shappir.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=XwV9H3_m4lY
- Transcript: [/transcripts/2021/06-XwV9H3_m4lY.md](/transcripts/2021/06-XwV9H3_m4lY.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Performance](/wiki/topics/performance.md), [JavaScript](/wiki/topics/javascript.md), [Software Engineering](/wiki/topics/software-engineering.md), [Java](/wiki/topics/java.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores advanced memory management features in JavaScript, specifically focusing on weak references and collections. The main argument is that tools like WeakMap, WeakSet, WeakRef, and FinalizationRegistry allow developers to control object lifecycles and prevent memory leaks without introducing tight coupling. The audience learns how these features integrate with the garbage collector and when it is appropriate to use them.

## Key points

- [2:15](https://www.youtube.com/watch?v=XwV9H3_m4lY&t=135s) JavaScript uses an automatic garbage collection mechanism to manage memory, which frees memory that is no longer reachable rather than memory that is simply no longer needed.
- [5:27](https://www.youtube.com/watch?v=XwV9H3_m4lY&t=327s) Extending third-party objects or maintaining a standard Map to associate extra data creates tight coupling and potential memory leaks.
- [11:02](https://www.youtube.com/watch?v=XwV9H3_m4lY&t=662s) WeakMap prevents memory leaks by holding weak references to its keys, allowing objects to be garbage collected when no other strong references remain.
- [19:37](https://www.youtube.com/watch?v=XwV9H3_m4lY&t=1177s) WeakSet acts as a high-performance, lightweight alternative to a standard Set for tracking objects without preventing garbage collection.
- [27:34](https://www.youtube.com/watch?v=XwV9H3_m4lY&t=1654s) WeakRef is a modern ECMAScript feature that lets you hold a weak reference to an object and access it via dereference until it is collected.
- [38:23](https://www.youtube.com/watch?v=XwV9H3_m4lY&t=2303s) FinalizationRegistry enables developers to register cleanup callbacks that run when specific objects are garbage collected by the runtime.

## Takeaways

- Use WeakMap instead of Map for associating metadata with objects to avoid manual cleanup and prevent memory leaks.
- Be cautious when using non-deterministic features like WeakRef and FinalizationRegistry because garbage collection timing is out of your control.
- Implement FinalizationRegistry as a safety net in libraries to clean up unmanaged resources like open sockets or database handles if the user forgets to close them explicitly.

## Questions this talk answers

- How does a WeakMap differ from a standard Map regarding garbage collection and memory leaks?
- When should I use WeakRef instead of a standard object reference in JavaScript?
- Can I rely on FinalizationRegistry to execute cleanup code at a deterministic moment?

## Technologies

JavaScript, TypeScript, Node.js

## Tags

ecmascript, garbage collection, javascript, memory management, performance
