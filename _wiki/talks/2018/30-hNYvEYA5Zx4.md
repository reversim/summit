# Evolution 3.0 : solve your everyday problems with genetic algorithm

- Speaker: [Mey Maayan Akiva](/wiki/speakers/mey-maayan-akiva.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=hNYvEYA5Zx4
- Transcript: [/transcripts/2018/30-hNYvEYA5Zx4.md](/transcripts/2018/30-hNYvEYA5Zx4.md)
- Language: English · Type: talk · Level: intermediate
- Topics: [Algorithms](/wiki/topics/algorithms.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares how a genetic algorithm was used to solve a complex course scheduling problem in college when traditional backtracking failed due to performance limits. The speaker explains the core components of genetic algorithms, including initial populations, fitness evaluation, reproduction, crossover, and mutation. Additionally, the speaker discusses performance optimization using tournament selection instead of roulette wheel selection through practical trial and error.

## Key points

- [3:18](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=198s) The speaker faced a constraint satisfaction problem when trying to build a college timetable with ten courses.
- [4:19](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=259s) Traditional backtracking failed because it would take millions of years to compute all possible combinations for a large number of courses.
- [5:22](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=322s) The speaker introduced genetic algorithms as an alternative method to find a good enough solution quickly.
- [7:31](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=451s) The algorithm starts by generating a random initial population of potential solutions, including invalid ones.
- [8:33](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=513s) A fitness function grades each solution based on predefined penalties for constraints like schedule gaps and class clashes.
- [12:39](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=759s) Reproduction uses selection methods and crossover to generate new solutions from existing parent solutions.
- [16:52](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=1012s) Mutations are crucial to introduce variety and prevent the algorithm from getting stuck in a local maximum.
- [21:59](https://www.youtube.com/watch?v=hNYvEYA5Zx4&t=1319s) Switching from roulette wheel selection to tournament selection improved the performance of a subsequent diet planner project.

## Takeaways

- Use genetic algorithms to solve complex constraint satisfaction problems when exact algorithms like backtracking are too slow.
- Do not discard invalid solutions immediately; include them in the initial population and penalize them in the fitness function to maintain solution diversity.
- Fine-tune algorithm parameters such as population size, mutation rate, and selection methods through iterative trial and error.
- Implement tournament selection instead of roulette wheel selection to improve the performance of the genetic algorithm.

## Questions this talk answers

- When should a developer choose a genetic algorithm over exact search algorithms like backtracking?
- How do you design a fitness function for a custom constraint satisfaction problem?
- How can you prevent a genetic algorithm from getting stuck at a local maximum?

## Technologies

C#

## Tags

algorithms, constraint satisfaction, evolutionary algorithms, optimization, performance, problem solving
