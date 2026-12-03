# Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%

- Speaker: Ethan Pransky
- Event: Reversim Summit 2019
- YouTube: https://www.youtube.com/watch?v=aejjRzjGYOE
- Model: gemini-3.5-flash-lite

> Machine transcript, may contain errors.

---

[00:10] Okay, Googlizers, grubbers, lollies. How cricket helped us improve our throughput by 200%.
[00:16] Um, okay, we're talking about cricket, the sport, not the animal.
[00:20] Googlizers, grubbers and lollies are three slang words from cricket that have nothing to do with the stock. They're just funny sounding cricket words.
[00:26] If you want to know what they mean, you can look them up online, but cricket is very relevant to this talk and soon I'll tell you why.
[00:32] Um, my name is Ethan Pransky and I'm a software engineer at AppsFlyer.
[00:37] Been at AppsFlyer for about two years and, [00:40] thank you.
[00:41] And I'm in a team called Partner Development Solutions.
[00:43] And our responsibility in Partner Development Solutions is for all the outbound communication that uh, AppsFlyer handles.
[00:52] And what is AppsFlyer? AppsFlyer is a mobile attribution and analytics platform that helps our clients, app marketers, [01:00] optimize their user acquisition funnel.
[01:03] And the way that this works is that we have an SDK which our clients integrate in their applications.
[01:09] And our application can be found in about 99% of devices worldwide.
[01:15] Um, and basically the way that our solution works is that that SDK fires events to our web servers whenever, [01:21] whenever an event happens inside one of our clients' applications.
[01:25] And that sums up to about 60 billion incoming, uh, events every day that we receive in our web servers.
[01:33] And in PDS, we handle, we end up sending about the same amount in outbound communication.
[01:38] Outbound communication, I mean we send HTTP requests which we call postbacks.
[01:41] So we also send about 60 billion postbacks every day and peaks of 1 million postbacks per second.
[01:48] Okay, so why are we here?
[01:52] So, over the past few years, we've grown a lot, okay?
[01:58] And a little over a year ago, we were handling just a, out a third of the traffic that we're handling today.
[02:02] So about 20 billion events.
[02:05] And we, and so that means that over this time we've had to learn how to scale both quickly and efficiently.
[02:11] And as developers, we don't want to spend our time doing performance optimization.
[02:15] A lot of people say, don't do performance optimization at all, only do it when it's absolutely necessary.
[02:19] As developers, we're paid to build features and fix bugs, right?
[02:25] So, [02:26] I want to tell you about a story that happened to us about a year ago when we were forced to handle a massive increase in incoming events.
[02:33] And how we scaled up to, to handle those incoming events.
[02:38] And from this experience, [02:40] how we generated a, a simple, um, an easy framework or methodology [02:49] for, for scale adaptation and performance optimization, which doesn't break your development cycle, and is based on first order principles.
[02:55] And I think this methodology is [02:58] applicable to any sort of application and any sort of organization.
[03:03] Okay, so I told you I would say, I would tell you why cricket is relevant to this talk.
[03:07] And cricket is relevant to this talk because at AppsFlyer, [03:11] um, over the past year, we've become huge cricket fans, okay?
[03:13] And this guy's name is Rohit Sharma, and he's the captain of the Mumbai Indians, Indian Premier League cricket team.
[03:20] And he's huge in India.
[03:22] Okay?
[03:23] And you might be wondering, [03:25] why is an Israeli R&D organization so obsessed with cricket?
[03:30] Well, a year ago, this happened.
[03:33] The first game of the 2018 Indian Premier League cricket season, and it featured the Mumbai Indians, our favorite team, [03:40] facing off against their rival, the Chennai Super Kings.
[03:43] The Mumbai Indians were the reigning champions, and the Chennai Super Kings were our fierce competitor.
[03:48] And everybody in India was watching this game, [03:51] including tens of millions of peoples on their, on their mobile devices.
[03:55] And it just so happened that one of our clients, [03:59] Hotstar, had just secured the exclusive rights to stream all Indian Premier League games for the 2018 and beyond.
[04:08] And as you can imagine, those 10 million users, those 10 million, uh, Indian fans started bombarding our servers with events.
[04:15] And overnight, we started experiencing, um, an over 50% increase in incoming events.
[04:21] So instead of handling 20 billion events per day, we were handling 40 billion events per day and, and more.
[04:27] And this continued day in and day out as the season continued.
[04:31] And we were struggling to manage, especially in partner development solutions, we were struggling to manage.
[04:36] And I'll tell you a little bit about, uh, uh, what we do in partner development solutions to get a better idea.
[04:42] Basically, [04:43] we have three main services that we handle in PDS.
[04:47] Um, we have a service, which is a rule engine with which given an incoming event from our SDK and a client configuration, [04:54] decides to whom we send postbacks and what those postbacks contain.
[04:59] It passes that information on to a service we call the Tentacle.
[05:03] And the Tentacle's job is to do the actual network IO, to send the HTTP request, to receive the response.
[05:10] And then it passes that response on to a third service, which is an, a post-processing service, which does, which logs to databases or decides to do retries, whatever is necessary to do with the response.
[05:22] And what I mean when I said that we were struggling to handle this, this express itself in the fact that the Tentacle was building up a lot of what's called consumer lag.
[05:32] And by consumer lag, it's because these all three of these services communicate with one another using Kafka, okay?
[05:38] And what consumer lag is, is the difference between the offset that you've successfully consumed from a topic and the highest offset in that topic.
[05:48] And basically you can, [05:49] you can scale up, what's great about Kafka is that you can have as many parallel consumers [05:54] as you want on a topic, but it has to be pre-configured.
[05:57] You can have as many parallel consumers as there are what's called partitions on the topic.
[06:03] So, the first thing that we did is we tried scaling up the amount of instances that, uh, that were running the Tentacle.
[06:09] The Tentacle runs, by the way, um, each one runs in a Docker on its own machine.
[06:16] So we tried to scale up the amount of instances of the Tentacle to the maximum amount of partitions allowed, [06:22] but we still weren't keeping up with the traffic.
[06:24] And so the only other thing that we could do at this point is we could try to upgrade the instance types that we were using to more powerful machines, machines with more cores.
[06:32] But when we did this, [06:34] this actually didn't work either.
[06:36] Um, we still had these, these lags building up and we weren't keeping up with the incoming traffic.
[06:40] And this is really problematic because our clients depend on this outbound communication in order to make real-time business decisions.
[06:47] Okay?
[06:47] And they even do billing based on this.
[06:48] So it was really important that we, that we meet an SLA that our clients are expecting of, of near real-time.
[06:55] So we had this lag, we couldn't let this happen.
[06:57] So, you know, eventually we could reconfigure our Kafka topic so that we can allow more partitions, allow more instance of the Tentacle to consume, and we, and we, we met the demand, but this is really problematic because [07:07] it showed that [07:10] that we didn't have elasticity, right?
[07:12] It showed that even though, even when we upgraded our machines, we didn't know how to take advantage of those machines in order to overcome the incoming traffic.
[07:19] And reconfiguring your, your Kafka topics and your configurations is kind of a slow and arduous process, [07:25] and it's not the type of thing that you would consider elastic.
[07:30] So we're looking for a solution and trying to figure out what was happening.
[07:34] And then a colleague of mine [07:36] came to me, I like to think of this colleague as the Jesus cuz cuz cuz no nobody fucks with them.
[07:42] And, [07:43] and he said that, [07:45] you know, you really should be thinking about this problem and and elasticity in general in terms of, in terms of what queuing theory has to tell us.
[07:51] Okay?
[07:52] And he said more specifically, you should be thinking about it in terms of this idea from queuing theory called Little's Law.
[07:59] And Little's Law is that, as I said, is an idea from queuing queuing theory, which was developed in the field of operations research.
[08:06] So, uh, optimizing factories and, um, supply chains, etc.
[08:13] And basically what it says is this.
[08:15] It says that given a system, the number of units in a system will be equal to the arrival rate of units to the system, times the time spent of a unit in that system.
[08:26] Hope that made sense.
[08:27] I'll I'll get into it more in a little bit.
[08:29] And then the more that we started using this and started applying to our systems, we actually realized that it's this, this law is not just, it is universally applicable, and, and it actually can be applied to any sort of application and any level of application.
[08:44] And it's so applicable that we, in order to remind us of ourselves of this is that we developed a sort of mantra that we call everything is little.
[08:51] Okay?
[08:52] And that's to remind us that it can be applicable everywhere, but it also has a few double meanings.
[08:57] And the double meanings are that in and of itself is a very little equation.

[09:02] And it takes very little to conceptualize this law. It's really simple.
[09:05] Um,
[09:07] and it helps us and the power of it is is that it helps us break our large-scale systems
[09:12] into little problems that are easy to diagnose and and solve.
[09:16] This is John Little, by the way. He didn't he proved this law.
[09:20] He's still alive.
[09:22] Um,
[09:23] and he's a professor at MIT.
[09:25] Anyway, so I'll define these variables. I rewrote it, so it's a little bit more applicable for
[09:29] for software development, for our realm.
[09:32] And the way I like to define it is this, that C, our capacity,
[09:35] so the amount of events in our applications at a given time
[09:39] is equal to our throughput, which is the exit rate of events from our applications,
[09:43] times the latency of events in our application. So, latency is the amount of time that an event spends
[09:48] in our application.
[09:50] And I'll define one more variable, which is arrival rate, which if throughput is the
[09:53] the rate at which events exit our system, arrival rate is is the rate at which events enter our system.
[10:01] And so, how can we start applying this? Well, at a high level, we said that the the our problematic system,
[10:06] our applications, the tentacle, right?
[10:09] And the tentacle was consuming from from Kafka, okay?
[10:12] So, how can we model
[10:15] uh this relationship using using Little's Law?
[10:18] Let's take an example
[10:20] to
[10:21] to understand this relationship a little bit better.
[10:24] So, this is Wankhede Stadium.
[10:25] This is where the Mumbai Indians play their home games.
[10:29] And the scenario is that we have a bunch of
[10:31] a bunch of excited Indian uh Mumbai Indian fans arriving to Wankhede Stadium.
[10:36] They're arriving at about 200 fans per minute.
[10:40] And there are ticket stands that are spread outside the stadium,
[10:43] and it takes each fan about a minute to pick up uh his or her ticket.
[10:48] And they said there's 100 stands around the stadium.
[10:51] Okay, so let's play this scenario out for a second.
[10:54] What happens in the first minute?
[10:56] 200 fans arrive. 100 fans go into the ticket booth, 100 fans go into the queue.
[11:01] After the second minute,
[11:03] the 100 fans from from in the ticket booth leave,
[11:06] and 100 fans from the queue go into the ticket booth, and we have 200 new fans in the queue. So, now 200 fans in the queue.
[11:11] After the third minute, 100 fans again leave the ticket booths, 100 fans from the queue,
[11:16] another 200 into the queue. Now we have 300 fans in the queue.
[11:18] After 400 after 4 minutes, we have 400 fans in the queue.
[11:22] And what we can see is that Little's law holds up, right? So, we have uh
[11:26] 100 fans as our capacity,
[11:28] our latency is 1 minute, and we can see that always,
[11:31] uh, every minute we have 100 fans leaving. So, our throughput is actually 100 fans per minute.
[11:36] This is uh and for if it if it wasn't clear, the the ticket booths here represent the tentacle and and the queue here represents Kafka, right?
[11:45] And what's cool about this is that
[11:47] not that we can just think about this system as a whole in terms of Little's Law, but we can actually think of
[11:53] the ticket booth area and the queuing area each as their own subsystems and apply Little's Law to each one of them.
[11:59] So, we saw what happened in the ticket booth. We said that it has a throughput of 100 fans per minute.
[12:04] But, what's happening in the queue? Well, the queue, if you think about it, it has a throughput also of 100 fans per minute. It doesn't have any logic of its own. It inherits the throughput
[12:12] of the ticket booths, right?
[12:15] And what's the capacity of of of the queuing area?
[12:18] Well, it's just the size of the queue, right?
[12:20] So, if we rewrite Little's Law, we can understand that
[12:24] um we can figure out what the latency will be at any given time for the queue, okay?
[12:29] And just as an aside, a lot of people think that when they're using queues in their in their systems that
[12:34] they can make some voodoo uh increasing or decreasing the size of their queue and that'll help their throughput.
[12:39] But this proves that it doesn't, right? Because if we
[12:41] if we just limit the size that a queue can be, it also limit the latency of of that queue, right?
[12:49] And if we don't limit the size of of that queue, we can see that it'll just grow endlessly and endlessly, right? So, the capacity
[12:55] will keep growing and growing and growing and it'll approach infinity, and since the capacity will approach infinity,
[13:01] also the latency
[13:03] of of the queue will also approach infinity.
[13:06] And so that shows us that from a fan's perspective,
[13:09] even though the system as a whole always has a throughput of 100 fans per minute, from from the experience of
[13:15] of the fan,
[13:16] it'll be the sum of the latency of the queue and the latency of the ticketing error, which is also infinity.
[13:21] Okay?
[13:22] And this tells us something profound that queuing theory tells us, which is that
[13:24] whenever we have an arrival rate
[13:26] which is greater than the throughput of our system,
[13:30] the latency of that system will also will always strive to approach infinity.
[13:36] Okay? And so that means that our goal
[13:39] is always to
[13:41] increase our throughput
[13:42] to at least the level of our arrival rate in order to reach a stable system.
[13:47] And so, how do we do this? Well, if we rewrite Little's Law again, we can see that we only have two levers for for affecting throughput, right? We can either
[13:53] increase capacity or decrease latency. That's it.
[13:56] Okay?
[13:58] And if we take this into the the realm of of software development again,
[14:03] if we think about latency, well, what's latency in terms of software development? It's
[14:07] it's doing the same task but in less time, okay?
[14:11] And that means better algorithms or otherwise touching your code, which in general is a is something we want to try to avoid, right? Because
[14:18] we don't want to break our development cycle. We don't want to spend time doing performance optimization.
[14:24] So, so when we're thinking about doing scale optimization, we want to
[14:27] we want to lift towards capacity increase because capacity increase
[14:31] well, it might not be free, it's it's easier, right? You're usually touching configurations. In fact, in the example with the Kafka and the Tentacle, in order to we just had to
[14:39] increase the instances. We didn't actually have to do we didn't have to make any merge requests, we didn't have to commit code or otherwise. All we had to do is increase the amount of instances. So it was so it was relatively easy, right?
[14:51] So the rule of thumb is, let's look towards capacity increase before we look at latency decrease.
[14:58] So, we can actually break down this relationship between Kafka and Tentacle a little bit more because what's happening? What's actually a Kafka topic? It's a set of partitions and each partition
[15:06] is its own queue.
[15:08] And we can look at the relationship between a Kafka partition
[15:12] and each of the instances and break down the instances
[15:16] themselves into into their own subsystems, right?
[15:19] And if we do that, we can see in in the tentacle, we basically had
[15:22] three subsystems if we break it down.
[15:25] We have a consumer subsystem,
[15:27] which its queue is Kafka and it's a thread that all it does is
[15:30] take from Kafka and it puts into another queue,
[15:33] which is our sender subsystem, which that does the actual
[15:37] IO,
[15:38] receives a response and then puts in the producer queue
[15:41] and the producer subsystem just produces the Kafka. That's all the service does,
[15:44] okay?
[15:45] So this is a little bit different from the from the example before, cuz now we have multiple subsystems. We don't just have a single subsystem,
[15:50] a single system.
[15:52] So we need to
[15:53] understand how multiple subsystems work and get an intuition for that. So we can
[15:56] expand our example from before.
[16:00] And this time,
[16:02] we see that we we always have a throughput of
[16:04] 100 fans per minute leaving our our ticket booths. But now this is a subsystem of a system as a whole.
[16:10] And that 100 fans per minute
[16:13] throughput now determines the arrival rate of our next station, which is a security check.
[16:17] And in the security check, we have 250 stations, and it also takes 1 minute to process them.
[16:22] Okay?
[16:23] And so the potential throughput of the security system is 250 fans per minute,
[16:28] but in actuality, it'll only have a throughput of 100 fans per minute because that's that's the arrival rate, right?
[16:34] So this tells us something profound that that queuing theory tells us about
[16:38] about when we have multiple subsystems, which is that
[16:42] when we have multiple subsystems, the throughput of our system as a whole will only ever be as good
[16:47] as the lowest throughput of our of our subsystems.
[16:51] And it also shows us that if we misallocate our resources that we can
[16:56] cause for ourselves suboptimal throughput, right?
[16:59] Because if you see here, if we could just move 100 of those security checkers over to the tickets,
[17:04] then we could gain the throughput that we need. We'd have an efficiently running system.
[17:10] So now with all this in mind, we can think about this like we all think about this. We can think about this like like bottlenecks, right? We're all familiar with bottlenecks.
[17:16] But now we can define what a bottleneck is. A bottleneck is whenever we have
[17:19] is is the is the subsystem within a system,
[17:22] which has the lowest throughput, okay?
[17:25] And and we have the tools to fix that that throughput. We either increase capacity or decrease latency.
[17:33] And we can keep doing this. We can keep increasing the the throughput of our subsystems
[17:38] until we reach the max capacity of our system as a whole, which when we're talking about
[17:42] software, that's defined by our machine, right? So our CPU, our memory, and our disk.
[17:46] That's it. So we can go through this exercise until we reach the maximum of those resources.
[17:52] And so when we looked at our tentacle instances, this ended up giving
[17:55] us a hint at what was going wrong because when we looked at our tentacle instances, we saw that
[18:00] the machines after we upgraded them were only using 30 to 50% of the CPU
[18:04] that each machine had allocated to it.
[18:07] So we had some work we could do. So how do we go about debugging it?

[18:10] Well, this is what was happening in the tentacle. When when we were reaching peak times, our our two internal queues were all filling up. We knew what was happening in Kafka, a lag was building up, okay?
[18:20] So we had some bottlenecks we need to work out.
[18:22] So what do we do? We want to add capacity. In software development, we add capacity by adding concurrency.
[18:27] Okay? So in our producer subsystem, we could add another producer thread. There's no reason why we couldn't run more than one, taking from that queue.
[18:35] And when we did that, that worked, Little's Law held up, and we got the throughput that we needed to clear up that queue.
[18:40] So then we thought, let's do the same thing for the sender subsystem. This uh we still had a bottleneck.
[18:46] And actually, when we did that, it didn't work.
[18:48] Okay? So this is kind of confusing because adding capacity should work, right?
[18:55] Well, we were we were trying to figure out what was happening here, and then we started to get a hint once we once we generated for ourselves flame graphs.
[19:03] And so we generated flame graphs, for those of you who don't know, they're a profiling tool, uh made by Brendan Gregg at Netflix.
[19:10] And they help tell us which functions, um, in our applications are using the most CPU, okay? And a flame graph looks like this.
[19:20] And on the X-axis of a flame graph, it shows you the time on CPU per function, and the Y-axis shows us the cost stack of those functions.
[19:30] And so what immediately jumped out to us here was, was this stack here, right? That you you probably can't see it, but what it's showing is that what was using a lot of CPU here was a third-party library called HTTP Kit. We write all our services in Closure, by the way.
[19:47] Um, and this is a, a closure library that, that we were using. And this is the library that we were using to actually send the HTTP requests.
[19:54] Okay, and and why was this weird to us? Well, we were thinking, well, this library only does IO, and IO shouldn't really be using a lot of CPU, especially, it's using non-blocking IO, and non-blocking IO uses, can use a single thread to manage multiple connections, so it shouldn't be using a lot of CPU, right?
[20:12] When we zoomed in, we can see, yeah, the IO wasn't using a lot of CPU, but what was using a lot of CPU was SSL.
[20:21] Okay? So encrypting and decrypting our messages, most of our clients and our partner networks, they, they, they want to encrypt their messages.
[20:28] So this is what was actually, uh, so this is, this was causing a lot of CPU. And why did this, and so this started to give us a hint at what we were missing here, because something was happening in HTTP Kit that we weren't taking into consideration.
[20:41] So we started digging into the, the source code of HTTP Kit, and this is what we found, is that inside HTTP Kit, there's this internal, uh, class called HTTP client.
[20:51] And when we call the request function of HTTP Kit, what does it, what does it do? It create creates a request object and it submits it to this internal queue of HTTP client.
[21:01] And then there's another internal thread within HTTP client that takes those requests and it manages the state of each request. So connect, write, read. And this is where the SSL is happening, it turns out.
[21:14] And then when it's done, it submits the response to a thread pool executor, which is just another queue and another set of threads.
[21:20] And that's what executes our, our asynchronous callback of our HTTP requests.
[21:26] Okay, so what do we have here? We had, we had more subsystems hiding in HTTP kit that we weren't taking into account.
[21:34] And so now with this in mind, we could actually take these subsystems, flatten them into our diagram from before, and it looked like this.
[21:43] And after adding some metrics here, we could see that that internal queue in HTTP client was, was building up all the time.
[21:51] So that means that there was a bottleneck happening there, and that made sense because we saw SSL was taking a lot of CPU.
[21:57] And we saw that actually we were limiting the amount of inflight requests that we could have at a given time, and, and what was happening that was causing back pressure, which was causing the sender queue to build up.
[22:08] Okay?
[22:10] So we know what to do with bottleneck, so we need to add capacity if we can. We still had more CPU we could use.
[22:15] We hadn't reached max max capacity, so we did a minor tweak.
[22:18] We added another HTTP client, and that ended up being the solution, okay?
[22:23] So that cleared up all of our queues.
[22:25] We had an officially running system and they only started filling up once we reached maximum CPU.
[22:30] And so this was great because this, this resulted in a two to three times throughput that each that each machine could do, that each instance of the tentacle could handle.
[22:39] And we were rewarded by these efforts by being able to run with one half to one third the machines that we were running before, okay?
[22:50] And what was especially great about this is that we didn't have to break our development cycle in order to do any of this.
[22:55] All the analysis that we did was all offline and, and the touch and everything we had to do in code was basically handled using touching configurations.
[23:04] There was some minor code touches, but basically we didn't, we didn't affect our business logic much at all.
[23:10] And so this is a great result.
[23:12] But the point of this, of this talk is not to talk about this specific story, but rather to talk about the methodology, because that's, that's the important takeaway.
[23:20] Because, because what do we do here?
[23:21] We, we kind of generated for ourselves a recipe about how we can approach scale optimization in general.
[23:27] The recipe looks like this: you break your system into your lowest level subsystems, you flatten them out, you find the lowest throughput of your subsystems, you solve that by increasing capacity or decreasing latency, and you repeat this until you reach the, the, the maximum capacity that your machine has to offer.
[23:48] And that's it.
[23:48] And I think that this, and this is kind of like a simplified example, right?
[23:52] This is just a data pipeline, like it was, it was really easy to visualize everything.
[23:57] But actually, this recipe is generic enough that you can apply it to any type of application and, and any type of organization, because no matter what type of, of, of application, whether you're talking about web servers or databases or any sorts, or any sort of data structure, abstraction can be modelled using Little's law, right?
[24:17] Because you always have a, a latency and a throughput.
[24:20] So the power of all of this is not necessarily what we were able to do with it, but actually how we're able to think about our systems as a whole and actually how we're able to model them.
[24:31] But there's another important lesson here, and the important lesson here is that what, this is Milton Friedman, he's a prize-winning, prize-winning, Nobel Prize-winning economist.
[24:39] He's not alive anymore.
[24:41] And, and he wrote a book that's called There's No Such Thing as a Free Lunch, and I said this because the solution in, in the tentacle ended up being when we, when we stopped just looking at the code that we wrote and, and we're looking at our dependencies.
[24:54] So we're looking at other things that were happening in our machines besides just the code that we wrote.
[24:59] And so this is important because while everything can be modelled using Little's law, we still need to understand everything that's happening in our machine.
[25:06] So, so it's not just dependencies, but can also be, you know, things like garbage collection or, or other processes running on your machine.
[25:13] It can all be modeled that we have to understand it all.
[25:17] Okay, so, to summarize everything up, the 2018 season, uh, cricket season ended great for AppsFlyer.
[25:25] We were able to save a lot of money and run using half the machines that we were using before, or a third of the machines even.
[25:30] And we were able to use the lessons that we, that we gained in this mantra, everything is little, to to gain elasticity in a lot of our services, and we've, and we've used these techniques throughout the last year through international cricket play and Black Friday and Chinese Singles Day, and all these, these, these events that cause us these massive spikes in traffic, we were able to gain the elasticity that we need, and we did this all by thinking of everything in terms of what Little's Law has to show us.
[25:59] Unfortunately, though, the 2018 season didn't end well for the Mumbai Indians.
[26:05] They only finished in fifth place, they didn't even make the playoffs, very disappointing for all of us at AppsFlyer.
[26:10] Very sad.
[26:11] But fortunately, in 2019, they took the championship for the fourth time, beating their rivals, the Chennai Super Kings, in a thriller, which was not only exciting to watch, but it broke a record worldwide for most simultaneously, so simultaneous live streams.
[26:30] And, as you can imagine, that also broke some records at AppsFlyer.
[26:33] We had some, some massive spikes that day.
[26:35] But I'm happy to report that because of our efforts here, and because of the way we're able to structure our systems, because of Little's Law, that we were able to handle this easily.
[26:44] Now currently, as we speak, uh, the Cricket World Cup is happening, and right now, as we speak, India is facing off against Pakistan.
[26:52] And so, so I should probably finish this, this uh lecture and go check our dashboards, and I also want to check the score.
[27:01] So, to, to sum everything up, um, let's just sum it up like this: Go India.
[27:10] Woo!
