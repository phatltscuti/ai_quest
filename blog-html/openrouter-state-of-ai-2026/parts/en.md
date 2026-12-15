# OpenRouter State of AI 2026: What 3.1 Quadrillion Tokens Tell a Small Software Team

> Tokens grew 25 times in a year, the price per token fell 84 percent, and agents quietly took over. I went through the whole report, recalculated some of the numbers, and asked one question: what should we do differently on Monday morning?

## Introduction

Every week somebody on the internet announces that one AI model has "won" and another one is "finished". Those posts are fun to read, but they do not help me decide which model to put into a project. Benchmarks help a little. What I would really like to see is what people *use* and what they *pay for* when nobody is watching.

That is why the [OpenRouter State of AI 2026 report](https://openrouter.ai/state-of-ai/2026) is interesting. OpenRouter is a service that gives developers one API for models from dozens of AI labs. Because all that traffic goes through one place, the company can see which models are called, how long the requests are, and how much they cost. The report covers December 2025 to November 2026: 3.13 quadrillion tokens and 209 billion requests.

A quadrillion is hard to imagine, so here is an easier picture. According to the report, in every full week since September 28, OpenRouter processed more tokens than in the whole twelve months before December 2025.

In this article I do four things, following the requirements of the quest:

| Quest requirement | Where | What you get |
|---|---|---|
| Write in own words, not a translation or generic summary | Whole article | My selection, my calculations, my charts |
| Extract the key facts and data points | Section 1 | The numbers that matter, grouped by topic |
| Derive original insights about AI trends | Section 2 | Seven insights, with the reasoning behind them |
| Impact on our business and on daily work | Sections 3 and 4 | Concrete consequences, and a plan to follow |

One remark about the numbers. Facts from the report are described as such. When I calculated something myself, I say so and show how, so you can disagree with me. The charts are my own, drawn from the published figures.

### If you only have one minute

- **Agents are now the main users.** API keys that behave like agents sent 79% of tokens in November 2026, up from 19% in December 2025.
- **The price per token fell by 84%, but not because of price cuts.** Caching, the move to open models and longer inputs did most of the work.
- **Open-weight models won the volume, closed models kept the money.** 78% of tokens went to open-weight models in late November, while closed models still took nearly three quarters of spending.
- **Models get old very quickly.** About 85% of November's tokens went to models younger than three months.
- **For us, the skill to build is not "knowing the best model".** It is being able to test and replace a model without drama.

### Who is in this data, and who is not

Before we look at the results, we should ask whose behavior this is. OpenRouter serves developers and companies that call models through an API. People who chat in the ChatGPT app or use Gemini inside Gmail are not what this data describes. Companies that go directly to a lab or a large cloud provider are missing, too. And developers who choose OpenRouter probably like to switch models, because that is exactly what the service makes easy.

The report itself says that OpenRouter is not the whole market. I would go one step further: it shows a part of the market that is experimental, sensitive to prices, and full of developers. That part is often early, which makes it useful as a signal. But "78% of tokens on OpenRouter" does not mean "78% of AI in the world".

OpenRouter is also a business that benefits when people use many models through one platform. That does not make the data wrong, but it is a good reason to look at the numbers and not only at the story around them.

## 1. The key facts from the report

### 1.1 Growth: longer requests, not only more requests

The yearly comparison looks like this:

| Measure | Dec 2024 to Nov 2025 | Dec 2025 to Nov 2026 | Growth |
|---|---|---|---|
| Tokens | 127 trillion | 3.13 quadrillion | about 25 times |
| Requests | 30.1 billion | 209 billion | about 7 times |
| Models with traffic | 489 | 832 | +70% |
| Inference providers | 78 | 131 | +68% |

Tokens grew much faster than requests. This is the first hint that the *type* of work changed. If people had simply asked more questions, both numbers would have grown at a similar speed. Instead, the average request became several times longer. Spending grew about nine times over the same period.

New models also arrived faster than anybody can test them: 579 in one year. The report puts the 2026 pace at about 1.8 per day.

### 1.2 Agents took over in February

The report gives API keys a score based on seven signals, such as how often they call tools and how quickly one request follows the next. Keys with a high score are called agentic, keys with a low score are called human, and the rest are mixed.

February 6, 2026 was the first day on which agents used more tokens than humans. The gap then grew until it reached more than eight to one in late November. The two groups behave in completely different ways:

| October 2026 | Human keys | Agentic keys |
|---|---|---|
| Requests that call a tool | 1% | 80% |
| Average turns per conversation | 6 | 112 |
| Median time between requests | 47 seconds | 8.5 seconds |
| Tokens per request | 3,500 | 86,200 |
| Cache hit rate | 14% | 77% |

In November, agentic keys sent 79% of the tokens and caused 54% of the spending, but they made only 21% of the requests. So the volume does not come from agents calling the model more often than everybody else. It comes from the size of each call, because an agent carries its working history with it: instructions, files, earlier tool results.

Not every lab became "agentic" at the same time. Anthropic reached a majority of agentic tokens in January, DeepSeek in May, and OpenAI in August. By November, Google was the only one of the ten labs shown that was still below 50%, at 42%. The report connects the early start of Anthropic to the launch of Claude Opus 4.5, and the later jump of DeepSeek to its V4 Flash model about five months later.

### 1.3 Open-weight models: most of the volume, about a quarter of the money

An open-weight model is a model whose files are published, so that others can run it on their own hardware. In the week of December 1, 2025, these models handled 31% of tokens. In the week of November 23, 2026, it was 78%.

Spending tells a different story. Closed models still receive nearly three quarters of every dollar.

![Open-weight models handle most tokens, but closed models receive most of the money. The spending split is approximate.](images/open-vs-closed.png)

Inside the open-weight group, DeepSeek leads with 46% of tokens over the period. Seven of the top ten open-weight labs by tokens are based in China. NVIDIA is third by volume but receives less than 1% of the open-weight money, because its Nemotron 3 Ultra model costs less than a cent per million tokens.

Open does not automatically mean cheap. Kimi K3 from Moonshot AI cost $0.66 per million tokens on average in October, more than OpenAI's GPT-6.1 Sol at $0.53. Moonshot AI handled about 4% of open-weight tokens and earned about 21% of open-weight spending.

### 1.4 The race between the closed labs

Among the four big closed labs (Anthropic, OpenAI, Google and xAI), the balance moved several times:

- In June, Anthropic held 68% of their combined spending.
- In September, OpenAI launched GPT-6 Astra, and the two companies were almost equal: 40% Anthropic, 39% OpenAI.
- Three weeks after that launch, Anthropic answered with Claude Opus 5.5 at less than half of Astra's list price, and went back to 52% in October.
- In November, Google returned with Gemini 4 Neon and other releases, and jumped from 19% to 34% of weekly spending within two weeks.

Coding shows the same movement. Fourteen different models were number one in coding tokens for at least one week. Claude models led coding *spending* in 44 of 52 weeks, but the share of the leading model became much smaller: from 74% in mid-January to 17% in late November, when Gemini 4 Neon was on top.

### 1.5 Prices: down 84%

In early January, one million paid tokens cost $0.88 on average. In the week of November 23, they cost $0.14. This is my favorite part of the report, because it does not stop at the headline. It splits the decline, up to the week of November 9, into its causes:

![Where the price decline came from, in percentage points.](images/price-drivers.png)

Caching means that text which was already processed does not have to be processed again at full price. If an agent sends the same 80,000 tokens again and only adds a few lines, the repeated part can be billed at a much lower rate. On average, a normal input token costs nearly 8 times as much as a cached one, and an output token costs about 28 times as much.

The surprising part is what is *not* in the top three. Price cuts on existing models explain about one percentage point. New, cheaper models explain three. The big movement came from the way people use models, not from discounts.

### 1.6 A market of providers

Because open-weight models can be hosted by others, many companies now sell the same model. In November, 50 providers served DeepSeek V4.1 Flash 1017 on OpenRouter. The effective price of the cheapest and the most expensive provider differed by a factor of almost 17, although the model was the same. The average, weighted by tokens, was $0.019 per million tokens.

Why would anybody pay more? Because speed, uptime, capacity and cache hit rates are different. OpenRouter also changed its routing in the fall. The old default ranked providers mainly by input price. The new one looks at the expected cost of getting a good answer, including speed and reliability.

### 1.7 How companies behave

- The average paid account used 4.6 models in November, up from 3.2 in January.
- Accounts that spend at least $10,000 a month used 44 models on average in October.
- About 60% of organizations still have one main model that does most of the work, with other models around it.
- Spend limits are the most common guardrail for organizations and developers, and they are rarely reached. Only 2% of keys with a monthly limit hit it in October.
- Accounts that enforce **zero data retention**, meaning that requests only go to providers that promise not to store prompts and answers, are 3.2% of accounts but 22% of spending.

## 2. What I read between the lines: seven insights

A list of facts is useful, but you can get that from the report itself. This section contains what I think the facts *mean*. Some of these points are interpretation and could be wrong, so I have added the reasoning.

### 2.1 Insight 1: The cheapest tokens belong to the most expensive requests

The report says that agentic tokens became cheaper than human tokens: $0.12 against $0.41 per million in the week of November 9. Reading only this, you might conclude that agents are now cheap.

So I estimated the cost of *one request*, by combining the average size in October with the price in early November:

| | Human key | Agentic key |
|---|---|---|
| Tokens per request | 3,500 | 86,200 |
| Price per million tokens | $0.41 | $0.12 |
| My estimate per request | about $0.0014 | about $0.0103 |

![Agentic tokens are cheaper, but an agentic request costs about seven times as much. Own estimate.](images/agent-vs-human.png)

An agentic request costs about **seven times** as much as a human one, even though its tokens cost less than a third. And an agentic conversation has 112 turns on average, not 6. This is a rough estimate, since it mixes two time windows and uses averages. But the direction is clear.

The lesson for me is that "price per million tokens" is becoming a bad number for planning. It is like comparing cars by the price of one liter of fuel. What I need is the cost per *finished task*: per reviewed pull request, per processed document, per answered support question.

### 2.2 Insight 2: Prompt structure is now a cost factor

It is easy to treat a well-structured prompt as a question of quality only. The caching numbers show that it is also a question of money.

Here is a small calculation with the price ratios from the report. Let one cached input token cost 1 unit. Then a normal input token costs about 8 units, and an output token 28. Assume that an agent sends 94 input tokens for each output token, which is the ratio the report gives for late November.

- With a cache rate of 55%, the level of December 2025, each input token costs about 4.5 units, including its small share of output.
- With a cache rate of 91%, the level of early November 2026, it costs about 1.9 units.

That is a reduction of more than **half**, with the same model and the same work. I cannot think of many optimizations with such an effect that do not cost any quality.

Now the practical part. Prompt caches generally work on the *beginning* of the text: they can reuse it as long as it stays the same. One changing value at the top of a prompt, for example the current time, can therefore make the cached text behind it useless. A detail that looks harmless in a code review can increase the bill. I think the cache hit rate belongs on the same dashboard as response time and error rate.

### 2.3 Insight 3: Open and closed models share the work

Many articles describe open against closed as a fight with one winner. To me, the data looks more like a division of labor.

If open-weight models handle 78% of the tokens and receive about a quarter of the money, a closed-model token earns roughly **ten times** as much as an open-weight token. That is my own rough calculation from rounded shares. Customers know this difference, and they still pay it every day. It is hard to believe that they would do that if the cheap model gave them the same result for every task.

The coding numbers show the pattern clearly. In software implementation, from October to November, DeepSeek V4.1 Flash 1017 handled 33% of tokens. Claude Opus 5.5 handled 3.5% of tokens but received 27% of the spending. My interpretation is that teams use the expensive model where a mistake is expensive, and the cheap model where there is a lot of routine work. The report does not prove this, but it would explain the numbers well.

So "open or closed?" is the wrong question for a project. Better questions are: How much does a mistake cost here? How many times does this step run? Can we check the result automatically? If a step is frequent and easy to check, a cheap model is a good candidate. If it is rare and a mistake is hard to find, I would pay for the strong one.

### 2.4 Insight 4: "Which model is best?" has an expiry date

About 85% of the tokens in November went to models less than three months old. Only around 5% went to models older than six months.

![Age of the models that handled the tokens in November 2026.](images/model-age.png)

Think about what this means for a normal software project. If a project takes six months from the first estimate to the release, there will probably be several newer options before it goes live. A document that says "we use model X" can be outdated before the first release.

But I also see a warning in the same data. New models get a lot of traffic in the first weeks, and then many users leave. For none of the ten labs in the retention table were there more than 41% as many active accounts in month six as in month one. Part of the traffic on new models is curiosity. "Everybody is using it" during launch month does not prove that it is good for production.

I take away two rules that sound contradictory and are not: make it *easy* to change the model, and do not change it just because something new came out.

### 2.5 Insight 5: The benchmark winner is rarely the workhorse

Among the ten models with the highest scores on the Artificial Analysis Intelligence Index, only two took more than 1% of tokens in November. To be fair, six of the ten were launched during that month. Meanwhile, a model in 19th place, with roughly half the score of the top model, handled more than a third of all tokens together with its direct predecessor.

Price explains a large part of this: the difference between that model and Claude Opus 5.5 was about 30 times per token. I would say it like this: for many tasks, "good enough" was reached some time ago. Once a model is good enough for classification, extraction or a simple code change, more intelligence brings little additional value, but a lower price does.

One more detail made me smile. In interactive roleplay, Claude Sonnet 4.5 was still first in spending more than a year after its launch. People seem to like its style. For products where users talk with the AI, "users like it" may be more important than a higher score, and a benchmark will not tell you that.

### 2.6 Insight 6: Cheaper AI does not mean a smaller bill

From January to late November, the price per token fell by 84%, and spending still increased 8.4 times. Cheaper tokens made new uses possible, and the new uses cost more than the savings. Economists call this the Jevons paradox, and the report uses the same term.

But something changed in the fall. I compared the weeks of October 5 and November 16, using the index values in the report. In these six weeks, paid tokens grew by about 42%, while spending *fell* by about 7%. So the price per token must have dropped by about a third in this short time.

There are two possible stories. In the first one, companies became more careful with money. In the second, very cheap models arrived and took over work that would have gone to more expensive ones. The report considers both possible, and reminds us that spending has paused before and then grew again. I would not build a business plan on either story. For a budget, I would plan with a *range*, and I would set a hard limit.

There is an encouraging number for customers, though. The report followed 2,734 enterprise accounts. Of those that used more tokens in November than in June, 31% spent the same or less. Growing usage with a stable budget is possible. It just does not happen by itself.

### 2.7 Insight 7: Data rules became a purchase criterion

Accounts with zero data retention are 3.2% of all accounts, but they spend 22% of the money. A year earlier, it was 9% of the money. Customers with large budgets are clearly willing to choose their providers based on what happens to their data.

There is a related point that is easy to mix up in discussions. "This model was developed in China" and "my data is sent to China" are two different statements. An open-weight model can be hosted by a provider in another country. On the other hand, a model from a company you trust can be served by a provider you have never heard of. For every project, we need to answer three separate questions: who made the model, who runs it, and what do they store?

Interestingly, strict rules about the region of the data are still rare, at 4% of guardrails even in large organizations. The report says that demand has risen recently. My guess is that customers in regulated industries will ask about this more often, and it will be better to have an answer ready.

### 2.8 Where I would be careful with the report

I like the report, but I would not quote every number without context:

- **The classification is automatic.** "Agentic" describes the behavior of a key. A person may be supervising it closely. The report also says that some "human" keys may really be software, because a quarter of their requests ask for structured output.
- **Time windows differ.** Some charts end in the week of November 9, others on November 23. The price decline is 81% or 84%, depending on the window. Both are correct, but they should not be mixed.
- **Counts depend on the definition.** The report mentions 131 providers over the year, and 108 that served traffic in November. These are answers to different questions, not an error.
- **Tokens are not value.** An inefficient agent that reads the same file 50 times looks like "growth" in this data. More tokens may simply mean more waste.
- **The task categories are new.** The automatic task classification started only in late September 2026, so statements about tasks describe the fall, not the whole year.

## 3. What this means for our business

I work at a software company that builds systems for customers. So I asked myself where these trends will touch us. I have kept this section general on purpose, without any customer or project information.

### 3.1 Estimates need a new line: the running cost of AI

For a normal web application, the cost of servers can be estimated quite well. An AI feature is different, since every user action can cost money, and an agentic feature can cost many times more than a simple question and answer.

I would add a small table to each proposal that contains an AI feature:

| Question | Why it matters |
|---|---|
| How many tasks per month? | Volume drives everything |
| How many model calls per task? | An agent may need 5 or 100 |
| How many tokens per call, and how much can be cached? | This can change the cost by half |
| Which steps need a strong model? | Usually only some of them |
| What is the monthly limit, and what happens when it is reached? | Avoids surprises for the customer |
| Who pays for growth? | Success also means a higher bill |

This is not only protection for us. It is a real service to the customer. A price list per token does not tell anybody what a finished task will cost.

### 3.2 Sell the ability to change, not a specific model

If most traffic moves to new models within three months, a system that is tied to one model has technical debt from day one. I see a chance for a company like ours here. We can build systems in which the model is a setting, and we can deliver the tests that show whether a new model is good enough.

That could also become a maintenance service: every quarter, we run the customer's test set on two or three new candidates and recommend to change or to stay. The result "please stay with the current model" is also valuable, if it is based on a measurement.

### 3.3 A simple model policy

The typical enterprise in the report used three models from two labs, and about 60% of organizations follow the pattern "one main model plus some specialists". I find this realistic for a small team. Forty-four models would be chaos. One model for everything would be too expensive or too weak somewhere.

My proposal would be three levels:

| Level | Typical work | Type of model |
|---|---|---|
| **Routine** | Classification, extraction, renaming, simple tests, log summaries | Small and cheap, open or closed |
| **Standard** | Daily coding, documentation, code explanation | One main model for the team |
| **Critical** | Architecture, security review, difficult bugs, unclear requirements | The strongest model that we are allowed to use |

The names of the models should *not* be in the policy itself, but in a separate list with a date. The policy can stay stable for a year. The list will not.

### 3.4 Data questions at the start of the project

The numbers about zero data retention show what customers with large budgets care about. I would therefore clarify these points in the first meeting about an AI feature, not in the last week:

1. Which data will be sent to the model, and is there personal data in it?
2. Who operates the model, and in which country?
3. Are prompts and answers stored, and for how long? Are they used for training?
4. Are there labs or providers that the customer does not allow?
5. Can we prove all this with a document?

Being able to answer these questions well is an advantage when a customer compares several companies. It costs little, and it creates trust before the first line of code is written.

### 3.5 Risks for us

It would be dishonest to list only opportunities.

- **Routine work becomes cheaper for everybody.** Software is the largest task group in the report by spending, at 46%. I expect simple implementation work to come under price pressure. Our value has to move toward understanding requirements, checking quality, and taking responsibility.
- **Agents can burn money silently.** An agent in a loop does not complain. Without a limit, we find out from the invoice.
- **Too many tools.** If everybody in a team tries a different model each week, the team learns little and cannot compare anything.
- **Dependence on very low prices.** If a product only makes sense at today's lowest token price, a price increase will be a problem. The report has examples of successor models that became *more* expensive, such as the step from Kimi K2 to Kimi K3.1 Pro at plus 175%.

## 4. How I want to use this in my own work

This is the part that matters most to me. A report that does not change anything on my desk was just entertainment. So here is my plan.

### 4.1 Measure the cost per task

For my own scripts and agents, I want to log a few values per run: model, input tokens, cached tokens, output tokens, and whether the result was usable. From these, I can calculate the cost per *successful* task. A cheap model that needs three attempts may be more expensive than a good one that needs only one.

A minimal version is a single line in a log file:

```
{"task": "code-review", "model": "model-a", "input": 84000,
 "cached": 76000, "output": 900, "ok": true, "seconds": 41}
```

This is easy to add, and after two weeks it will tell me more about *my* usage than any report can.

### 4.2 Write prompts that are friendly to the cache

My rules for prompts that run often:

1. **Stable text first**: role, rules, output format, examples.
2. **Then the long context**: files or documents that stay the same during the task.
3. **Changing values last**: the date, the user's question, the current error message.
4. **Add to the end** of a conversation instead of rewriting the beginning.
5. **Check the cache rate** after each change of the prompt, like a test result.

And there is a sixth rule that comes before all of them: do not send what is not needed. The cheapest token is the one that I leave out. An agent that reads a whole repository to fix a spelling mistake does not become efficient because of a good cache.

### 4.3 Keep a small personal test set

Since new models arrive every week, I need a way to judge them quickly. My idea is a set of about 15 tasks that are typical for a developer, for example:

- find a known bug in a small piece of code,
- write tests for a function with edge cases,
- turn an unclear request into a list of questions,
- extract fields from a fictional invoice,
- summarize a long log file without inventing anything.

Each task gets an expected result or a short checklist. I would run the set when a new model looks interesting, and write down quality, time and cost. All examples should be fictional or public, so that I can test any provider without a data problem.

This is also protection against hype. If a new model does not beat my current one on my own tasks, I can read the excited posts with a cup of coffee and continue working.

### 4.4 Use two models on purpose

It is tempting to use the strongest model for everything, because it is convenient. I want to try a division of work instead:

- The **strong model** plans the change, writes down the steps, and reviews the result.
- A **cheaper model** carries out the clear, repetitive steps in between.
- **Automatic checks**, such as tests, a linter and a type check, decide whether a step is accepted.

The third point is the most important one. Cheap models are only cheap if mistakes are caught automatically. Without tests, I would become the checker, and my time is more expensive than these tokens.

### 4.5 Set limits before I need them

The spend limits in the report were almost never reached. This sounds as if they were useless, but I see them like a fuse in the electrical box at home. You do not judge a fuse by how often it blows. I would set a daily limit on every key that an agent uses, and one key per project, so that I can see where the money goes and switch off one key without stopping everything else.

### 4.6 My plan for the next four weeks

| Week | Action | Result |
|---|---|---|
| 1 | Add logging to my own scripts, set a daily limit per key | First real numbers |
| 2 | Reorder the most-used prompts for caching | Cost per task before and after |
| 3 | Build the test set with 15 fictional tasks | A repeatable comparison |
| 4 | Test one cheap and one strong model, write a short note for the team | A recommendation with data |

I like this plan because each step is useful on its own. Even if only the first two weeks work out, something has been learned.

## 5. FAQ

### Should we move everything to open-weight models now?

No. The report shows that most *volume* moved, not that all tasks should move. Start with a step that is frequent, simple and easy to check. Compare the result with your current model, and look at hosting and data storage before you use real data.

### Is a token the same for every model?

Not exactly. Models split text in different ways, so the same document can have a different number of tokens. This is another reason to compare the cost per task instead of the price per token.

### Are agents worth the higher cost per request?

It depends on what the task costs without them. If an agent request costs about one cent, as in my estimate, 100 requests cost about one dollar. If that saves half an hour of work, it is a good deal. If a simple script could do the same job, it is not.

### Will prices continue to fall?

Nobody knows, and I do not want to pretend that I do. An important part of the decline came from caching, and the cache rate of agentic keys is already above 90%. There is not much room left in this one factor. So I would not simply extend the line of the last year into the future.

### Can a small team keep up with so many new models?

It does not have to. A fixed date for a review, for example once per quarter, plus a small test set should be enough for most projects. Between these dates, it is fine to ignore the news.

## 6. Conclusion

At first sight, this is a report about models. After working through it, I think it is really a report about *habits*. The biggest changes of the year did not come from one genius model. They came from the way people work: agents that read their own history again and again, teams that put cheap and expensive models next to each other, and engineers who learned to make the cache work for them.

If I had to keep only three sentences, it would be these. Calculate the cost per finished task, not per token. Build systems in which the model can be replaced, and keep a test that tells you when it is worth it. And decide about data and limits at the beginning, because both are cheap at the start and expensive at the end.

The specific model names in this article will probably look old by next spring. If the report is right, that is exactly the point.

## References

- [OpenRouter: State of AI 2026](https://openrouter.ai/state-of-ai/2026), the source of all figures unless marked as my own calculation. Data from December 2025 to November 2026.
- My own calculations: cost per request (section 2.1), effect of the cache rate (section 2.2), price ratio of closed to open-weight tokens (section 2.3), and the comparison of October and November (section 2.6).
