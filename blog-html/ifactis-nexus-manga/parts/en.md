# Where Is Order 47? Making a Promotional Manga and a Narrated Video for iFactiS Nexus with NotebookLM Comics and Gemini Task

> I wrote a short factory story, let NotebookLM draw it as a six-page manga, and asked Gemini Task to turn the pages into a video with voices. It worked. Here is the full process, including the parts that did not go as planned.

## Introduction

Try to explain production management software to somebody in one minute. You will probably say words like "integration", "master data" and "visibility", and after twenty seconds the other person will look at their phone.

Now try this instead: a customer calls and asks, "When will order 47 ship?" The office planner opens three spreadsheets and finds three different answers. So she runs down the stairs to ask the shop floor. Again.

Everybody who has worked with spreadsheets understands the second version. That is the idea behind this article. I wanted to introduce **iFactiS Nexus**, the production management system from our iFactiS series, with a story instead of a feature list. And I wanted to find out how much of the work two new Google features can do: **Comics** in Gemini Notebook (the new name of NotebookLM) and **Task** in Gemini.

| Quest requirement | Where in this article |
|---|---|
| A complete story with defined characters, prepared beforehand | Section 2 |
| Character designs for everyone, generated with AI | Section 3 |
| The manga made with NotebookLM Comics | Section 4 |
| Test whether Gemini Task can add narration, with the real process and results | Section 5 |
| My own thoughts on using this at work | Section 6 |

### The result first

The result of this experiment has two parts. The first part is a six-page manga called "Where Is Order 47?", drawn by NotebookLM Comics from my story and my character designs. You can see every page in section 4. The second part is a narrated version of the same manga: Gemini Task took the six pages and a separate narration script and returned an MP4 file of 1 minute and 47 seconds with several voices. I did not need a video editor for this. Section 5 shows how the task ran, what Gemini claimed at the end, and what I found when I checked those claims myself.

To keep this article light, I show the manga pages and a few screenshots, and I describe the video instead of embedding it. The pages on screen are exactly the pictures that appear in the video, so the reader does not miss any visual content.

### The short version

- **Comics works very well with a good script.** I got six pages, the four characters stayed recognizable on every page, and I found no spelling mistakes in the speech bubbles.
- **Gemini Task can make the narrated video.** I gave it the comic as a PDF and a script. After about four minutes, I had an MP4 with several voices.
- **Task needs a personal Google account.** My work account did not have the button at all.
- **Check the result yourself.** Gemini said that every character had a distinct voice. A second check did not fully agree.

## 1. The product and the two tools

### 1.1 What iFactiS Nexus does

I started with the [official product page](https://lp.ifactis.com/en/nexus/), because a promotional story must not promise something the product does not do. In my own words: Nexus is a production management system for manufacturers. It covers the path of a job from the quotation and the order to the production plan, purchasing, inventory, shipping and costs. The office and the shop floor work with the same shared data.

The page describes three typical problems, and I think they are very easy to recognize:

1. The same order is copied from one sheet to the next, and each copy costs time and can contain a mistake.
2. Delays only become visible after somebody has collected the paper records and typed them in.
3. Inventory and costs are in separate spreadsheets, so you have to ask several departments to get one answer.

The answer is also described in three steps: register information in the office, record the work on the shop floor with a tablet or a handheld terminal, and make decisions with shared figures.

That is already a story. There is a problem, a change, and a better day at the end. I only needed people.

### 1.2 NotebookLM Comics

Google [introduced Comics on December 8, 2026](https://blog.google/innovation-and-ai/products/gemini-notebook/comic/). You put your sources into a notebook, and the Studio panel turns them into a comic with several panels per page. The pictures are drawn by the image model Nano Banana 3. You can choose the visual style, the language, the format and the length, and you can change single pages later with **Revise**.

According to the [announcement on X](https://x.com/Gemini_Notebook/status/2130352308068524537), the feature was rolled out to Pro and Ultra users first. My work account has a Pro plan, and the button was there with a small "New!" label.

### 1.3 Gemini Task

Task is a mode in the Gemini app. In a normal chat, you ask a question and get an answer. In a task, you describe a result, and Gemini works through several steps, uses its own remote computer if necessary, and delivers files. The [help page](https://support.google.com/gemini/answer/17094507?hl=en) mentions PDFs, documents, spreadsheets and presentations as examples. It does not mention videos, so I did not know whether my plan would work. That made it a good experiment.

### 1.4 A tip that changed my plan

Before I started, I read a [detailed post by @ai_jitan on X](https://x.com/ai_jitan/status/2131505282295779725) about the Comics feature. One observation was very helpful: when a picture of a character was used as a source, the notebook seemed to turn it into a text description, and the exact drawing style was not copied. The author therefore fixed the look of each character with a written "character settings" document.

I decided to do both. I generated the character pictures, as the quest requires, and I also wrote down every important detail as text. If the picture is ignored, the text is still there.

## 2. Step 1: The story and the characters

### 2.1 Who should read this manga?

My target readers are owners and managers of small and medium-sized factories who still work with spreadsheets and paper. They do not need to learn what software is. They need to recognize their own Monday morning.

So each character stands for one point of view:

| Character | Role in the factory | Daily problem | Role in the story |
|---|---|---|---|
| **Mika** | Office planner | Copies the same order into several files and still cannot answer customers | The main character |
| **Sato** | Shop floor leader | Writes results on paper, and the office sees them days later | The experienced colleague |
| **Mr. Hoshino** | Factory owner | Cannot see progress, stock and costs, so he is afraid of a large order | The person who decides |
| **Khai** | Scuti employee | Wants to help without forcing a huge change | The person who introduces Nexus |

I like that all three customers have the *same* problem in different forms. Mika is missing the current status, Sato is missing a simple way to report it, and Mr. Hoshino is missing the overall picture. A list of features would treat these as three modules. In a story, it becomes clear that they are one problem.

Yes, the Scuti employee has my name. The quest asks for it, and I have to admit that seeing myself as a manga character in an orange hoodie was the most fun part of this project. The character is a fictional drawing, not a portrait.

### 2.2 The plot in six pages

| Page | What happens | What the reader should feel |
|---|---|---|
| 1 | The phone rings: "When will order 47 ship?" Three files, three answers. Mika runs down the stairs. | "I know this." |
| 2 | Sato has the records, but on paper. They are typed in on Friday, and today is Tuesday. The order stopped two days ago. | "Oh no." |
| 3 | In the evening, a large new order arrives. Mr. Hoshino wants to say yes but does not know if the factory can do it. | "What a pity." |
| 4 | Khai visits and asks where the same information is copied. The answer: four times. They start with one production line. | "That makes sense." |
| 5 | The office registers the order, Sato records the work on a tablet, and Mika answers the phone without leaving the chair. | "That would be nice." |
| 6 | Some months later, a second line is running, and the factory accepts the large order. | A smile |

The stairs are a running joke. On page 1, Mika runs down in a panic. On page 5, the empty stairs are visible behind her while she answers the phone. On page 6, she looks at them and says: "I miss the exercise. A little." A small joke like this does more for the memory than another benefit in a bullet list.

### 2.3 Rules for the story

I wrote some rules directly into the story document, because an AI tends to fill gaps with nice-looking inventions:

- No percentages, savings, prices or customer results.
- No realistic product screens, only simple boxes and bars.
- At most 12 words in each speech bubble.
- The names "iFactiS Nexus" and "Scuti" must be written exactly like this.
- A note on the last page: "Fictional story."

The first rule is the most important one for a promotional text. A happy ending with a growing factory is fine in a story. A sentence like "productivity increased by 40%" would be a claim, and I have no data for it.

There is another detail that I chose on purpose. On page 4, Khai does not open the laptop and start a demo. The first sentence is "Show me where you copy the same information." I think this is how a good first meeting should be: ask first, then suggest a small start. The product page says something similar, that adoption begins with the tasks where information stops flowing.

## 3. Step 2: The character designs

### 3.1 The prompt

I generated one design sheet per character in the Gemini app. The first part of the prompt was identical for everyone, so that the style would match:

```
Create an image: a clean manga character design sheet, modern Japanese
business manga style, soft cel shading, plain white background,
landscape 16:9. Show the same fictional adult character three times:
full body front view, full body side view, and a large face close-up
with a friendly expression. No text, no logos, no real person.
Character: Mika, office planner, woman about 30, black hair in a high
ponytail, round red glasses, mustard yellow cardigan over a white
blouse, dark gray trousers, white sneakers, holding a stack of
printed spreadsheets.
```

Each person has one strong color: yellow for Mika, green for Sato, navy blue for Mr. Hoshino and orange for Khai. This is an old trick from comics and animation. Even if a face is small or drawn slightly differently, you know immediately who it is.

![The four character design sheets, generated with Gemini.](images/characters.jpg)

### 3.2 Two of the four failed at first

It did not work perfectly the first time. Mika and Mr. Hoshino appeared as expected. For Sato, Gemini answered that it had encountered an error. For Khai, it claimed that it had no tool for creating images and gave me a prompt for other image generators instead, although it had just created two pictures with the same kind of prompt.

I simply sent the same prompts again in new chats, and both worked. My lesson: when an AI says "I can't do this", that is sometimes a temporary state and not a real limit. One more try is cheap.

### 3.3 Picture plus text

I then prepared three source files for the notebook:

1. `01-story.md` with the plot, page by page, and the rules.
2. `02-characters.md`, the "character bible" with hair, clothes, colors, problem and personality.
3. `03-character-designs.pdf` with the four design sheets, each with the name and a short description on the same page.

I used a PDF for the pictures so that the name and the description are always next to the correct drawing.

## 4. Step 3: The manga with NotebookLM Comics

### 4.1 The settings

I created a new notebook, uploaded the three files, and clicked **Comics** in the Studio panel. The window is simple: style, language, format, length, sources, and a text field.

![The settings window of Comics, with all three sources selected.](images/comics-settings.jpg)

| Setting | My choice | Reason |
|---|---|---|
| Visual style | Default | Watercolor, Kawaii and Fantasy are nice, but a factory story should look serious enough |
| Language | English | One version for readers in different countries |
| Format | Landscape | Fits a 16:9 video without black bars |
| Length | Medium | Should be enough for a six-page story |
| Sources | All three | Story, character text and character pictures |

The format is a decision that you should make with the final product in mind. I already knew that I wanted a video, so landscape was the natural choice. For reading on a phone, portrait would be better.

In the text field, I repeated the most important points: follow the story page by page, keep hair, clothes and colors the same, short speech bubbles, no invented numbers. I also described each character again in a few words. This is a bit redundant, but it costs nothing.

### 4.2 The result: six pages

After about seven minutes, the comic was ready. These are the pages of the final version.

![Page 1: three files, three answers, and a lot of stairs.](images/page-1.jpg)

![Page 2: the records exist, but on paper, and the order stopped two days ago.](images/page-2.jpg)

![Page 3: Mr. Hoshino wants to accept the large order but cannot see whether the factory is ready.](images/page-3.jpg)

![Page 4: Khai asks where the information is copied, then suggests starting with one line.](images/page-4.jpg)

![Page 5: the same phone call as on page 1, but this time Mika stays in the chair.](images/page-5.jpg)

![Page 6: some months later. The factory and its people are fictional.](images/page-6.jpg)

I was honestly surprised. I had expected wrong letters, changing faces and at least one person with six fingers. Instead, the comic follows the script closely.

### 4.3 What I checked

A first impression is not a check, so I compared each page with my documents.

| Check | Result |
|---|---|
| Number and order of pages | Six pages, in the order of the story |
| Characters recognizable on every page | Yes: hair, glasses, clothes and colors stayed the same |
| Spelling in speech bubbles and labels | No mistakes found |
| Product name | "iFactiS Nexus" is correct everywhere |
| Invented numbers or results | None found |
| Realistic product screens | None, only simple boxes and bars, as requested |
| Job title of Khai | **Wrong**: the label said "Scuti Partner" |
| The second production line on page 6 | **Missing in the text**: the picture shows a bigger hall, but nobody says it |

I also noticed some nice additions that were not in my script. On page 3, the comic shows three thought bubbles with question marks for the machine, the shelf and the pile of paper. This is a better picture for "progress, stock and costs are hidden" than anything I had written. On page 5, the stairs are empty in the background. I had described the joke, but the composition was the idea of the tool.

Not everything was an improvement. In my script, page 1 shows three spreadsheets with different contents. In the comic, there are three small windows on one screen, so the contradiction is only explained by the text. That is acceptable, but a human artist might have shown it more clearly.

### 4.4 Correcting two pages with Revise

The two mistakes were a good reason to try **Revise**. You select a page, write what should change, and can collect changes for several pages before you generate the new version.

My instructions were short, and both ended with the same sentence, "Keep everything else on the page exactly the same":

- Page 4: change the label from "Khai: Scuti Partner" to "Khai: Scuti Engineer".
- Page 6: add a caption box with the text "A second line is running."

This took a little more than a minute, and both changes were correct. I then compared the old and the new version. The four pages that I had not touched were practically identical, with a similarity value of 0.999999 or higher. On the two revised pages, I could not see any unwanted change in the drawings.

But there is one thing that you should know before you print anything. The original pages had 2688 × 1512 pixels. The two revised pages had only **1344 × 756 pixels**, half the width and height. The "Gemini Notebook" mark in the corner was also larger and had a gray background. On a screen, you hardly notice it. On a printed flyer, you probably would.

So my recommendation is to put the effort into the script before you generate the comic, and to use Revise only for things that are really wrong.

## 5. Step 4: Can Gemini Task add the narration?

This was the part I was most curious about.

### 5.1 The first obstacle: the account

I opened Gemini with my work account and looked for the Task button. There was none. Below the input field, there was nothing to switch.

The help page explains why: for now, Task needs a **personal** Google account and is not available for work or school accounts. So I signed in with my personal account, and there it was: a small switch with "Chat" and "Task".

Before the first task starts, Google asks for your consent, and I recommend that you really read that screen. It says that Gemini can use information from connected apps and from websites where you are signed in, that it may share information such as your name, contact details and files with third parties while it works, and that the feature is experimental.

For this experiment, I was comfortable with that, because my files contain only a fictional story. For real customer documents, I would not do it. There is also a practical problem here for companies: if a feature is only available on private accounts, employees may be tempted to upload company files to their private accounts. That should be a clear no, and I would say so before somebody tries it.

### 5.2 The task

I attached two files: the manga as a PDF with six pages, and a narration script. I wrote the script separately because a speech bubble and a spoken sentence are not the same thing. In a bubble, "Three files. Three answers." is enough. In a video, somebody has to explain where we are and who is calling.

```
Page 2
Narrator: So Mika runs down the stairs, again.
Mika: Where is order forty-seven?
Sato: It is all here. On paper. We type it in on Friday.
Mika: It is Tuesday!
Narrator: The order stopped two days ago, because a material ran out.
Nobody upstairs knew.
```

The task itself was written like an order to a small studio:

```
Make a narrated manga video from the two attached files.

1. Use the six pages of where-is-order-47.pdf in order, as they are.
   Do not redraw, crop or change the art.
2. Use 05-narration.md as the spoken text, in English. Use clearly
   different voices for the Narrator, Mika, Sato, Mr. Hoshino and Khai.
   Pronounce iFactiS as "eye-FAK-tis" and Scuti as "SKOO-tee".
3. Keep each page on screen until its text has been spoken, plus about
   one second.
4. Output one MP4, 1920x1080, with one audio track, that I can download.
5. Do not publish or share anything, and do not use any other app or
   account data.

If a step is not possible for you, tell me exactly which one and what
you did instead.
```

The last paragraph is my favorite. AI tools like to replace a difficult step with an easier one and then report success. If you ask directly, you have a better chance of hearing about it.

### 5.3 What Gemini did

You can open the list of steps and see how the work was done.

![The step list: Gemini reads the files, renders the pages and creates one audio clip per line.](images/task-steps.jpg)

In short, this is what the list shows:

1. Gemini read the PDF and the script, and checked which media tools were available on its remote computer.
2. It rendered the six pages as images with 1920 × 1080 pixels.
3. It created a separate audio clip for each part of the script, such as "Page 2 Sato audio".
4. It listened to some of its own clips to check the pronunciation of "Scuti" and "iFactiS".
5. It was not satisfied with one clip, and created the narrator's part on page 4 again with a clearer "Scuti".
6. It put everything together, checked the file, and showed it in the chat.

Steps 4 and 5 impressed me the most. I had given a pronunciation, and the tool checked its own work against it and repeated one clip without being asked.

After about four minutes, the video was finished.

![The finished video in the task.](images/task-result.jpg)

So the answer to the question of the quest is: **yes, it is possible**, at least with my account, in December 2026. I did not need any video editor for this step.

### 5.4 Checking the claims

In its final message, Gemini stated that all six pages appear in order without cropping, that each page stays for its text plus one second, and that the characters have distinct voices. That sounds great. I still wanted to check it.

| Claim | How I checked it | Result |
|---|---|---|
| MP4, 1920 × 1080, one audio track | Read the technical data of the file | Correct: 1:47 minutes, 24 frames per second, stereo sound |
| Six pages in order | Looked for picture changes in the video | Correct: five changes, six pages |
| The artwork was not changed | Compared frames with the original pages | No crop or redrawing visible, only small differences from scaling and compression |
| About one second of pause | Measured the silence around each page change | Correct: about 1.3 seconds each time |
| The text was spoken completely | Had the audio transcribed in a new chat without the script | All lines are there, with small differences, see below |
| Distinct voices | Asked the same chat to describe each voice | **Only partly**, see below |

For the last two points, I gave only the audio track to a fresh chat. It did not know the script, so it could not simply repeat what it should have heard. This is not a perfect test, because it is still Gemini listening to Gemini, but it is much better than no test.

It found three interesting details:

- **Sato and Mr. Hoshino were heard as the same voice.** My script has two older men, and the second chat could not tell them apart. They never speak on the same page, so the story still works. But "distinct voices for everyone" was too optimistic.
- **The name of the Scuti character was not clear.** I had given the pronunciation of "iFactiS" and "Scuti", but I had forgotten my own name. That was my mistake and not the tool's.
- **One small word.** "The order stopped" was heard as "The orders stopped". This could be the voice or the listener.

And the listener made mistakes, too. Its time stamps went up to 1:51, although the file ends after 1:47. So please do not treat such a transcript as the truth. It is a hint that tells you which places you should listen to yourself.

### 5.5 What I added myself

The video from Gemini contains only voices, without music. For a real promotional use, I would add quiet background music with clear rights, and I would let the music become softer whenever somebody speaks. This is a small job for any video editor, and it does not change the pictures or the voices.

I decided not to embed the video file in this article. A large video makes the page slow, and the six pages in section 4 already show every picture that the video contains. What the video adds is the voices and the timing, and both are described in the table above. If somebody in the company wants to use the video for a real presentation, I would first fix the two weak points that the check found: give Sato and Mr. Hoshino clearly different voice descriptions, and add the pronunciation of the Scuti character's name to the script. Both are changes in the text files, so the task can simply be run again.

### 5.6 How long did it take?

| Step | Time for the AI part |
|---|---|
| Comic with six pages | About 7 minutes |
| Revision of two pages | A little more than 1 minute |
| Narrated video | About 4 minutes |

These are only the waiting times. The real work was in the story, the character descriptions, the prompts and the checks. I think this is typical for AI tools at the moment: production becomes fast, and the thinking before and the checking after become the main work.

## 6. My thoughts: where can we use this?

### 6.1 First contact with customers

The most obvious use is marketing for our products. A two-minute manga can be the first thing that a visitor sees, before the feature list. It does not replace the product page. It answers the question that comes before it: "Is this about a problem that I have?"

I also see a use in the first meeting. Instead of beginning with a demo, I could show page 1 and page 2 and ask: "Does this happen in your factory, too?" If the answer is no, I have learned something important in one minute. If the answer is yes, the customer will probably continue the story for me, with their own order 47.

And since the manga is based on text sources, a version for another industry would not start from zero. A food factory or a printing company has different machines and different words, but the copied order and the paper record may well be the same. I would change the story document, keep the structure and generate it again.

### 6.2 Onboarding and internal rules

The article by @ai_jitan shows many examples from daily office work: a weekly report, a new rule for expenses, a security lesson. I find the security lesson especially interesting. Nobody remembers page 14 of a guideline. But a short story in which a friendly colleague almost clicks on a wrong link is easier to remember.

For a new team member, I can imagine short episodes such as "How we review code" or "What to do when a release fails". One important rule: the comic is the *introduction*, and the written document stays the source of truth. If the process changes and nobody updates the comic, it will teach the old process in a very charming way.

### 6.3 Explaining requirements

This is the idea that I personally want to try first. In a project, we often write user stories such as "As a planner, I want to see the status of an order". Everybody nods, and everybody imagines something else.

What if we turned an important scenario into one comic page before we build it? One page before the change, one page after it. The customer can look at it and say: "No, in our factory, Sato does not have a tablet, he shares a terminal with four colleagues." That would be a valuable correction, and it would come before the first line of code.

I would mark such pages clearly as drafts. They show a situation and not a screen design.

### 6.4 Who does what: a division of work

After this experiment, I would split the work between people and AI like this:

| Work | Who should lead | Why |
|---|---|---|
| Choosing the problem and the message | Person | Needs real contact with customers |
| Writing the plot | Person, with AI for variations | The order of events carries the message |
| Drawing characters and pages | AI | Fast, and good enough for a first version |
| Checking product names and claims | Person | Responsibility cannot be delegated |
| Voices and editing | AI | A lot of small, repeated steps |
| Final decision to publish | Person | Somebody must be able to answer questions about it |

I also learned to keep the comic script and the narration script in **two separate files**. They look similar, but they do different jobs. The comic has to work without sound, so each bubble must be short, and the picture explains the place. The narration has to work for somebody who is not looking at the screen for a moment, so it needs names and small connecting sentences such as "That evening" or "Some months later". If the product name changes one day, I can correct one file and create only that part again.

One more practical thought: save the prompts together with the results. In this project, the story, the character descriptions, the comic prompt, the narration and the task prompt are five small text files. With them, a colleague could repeat the whole process or make a version in another language without asking me what I typed. The pictures are the visible result, but these files are what makes the result repeatable.

### 6.5 When I would not use it

- **Safety and work instructions.** A wrong detail in a drawing, for example a missing glove, could teach something dangerous. Real photos and checked documents are the better choice.
- **Real customer stories without permission.** Changing the name is not enough if everybody in the industry recognizes the factory.
- **Confidential material.** This applies especially to Task on a personal account, as described above.
- **Claims about results.** A drawn factory that grows is a story. Real numbers need real sources.
- **Printing in high quality** after a revision, because of the smaller image size.

### 6.6 My checklist for the next manga

If I make another one, I will follow this list:

1. Write down the one message that the reader should remember.
2. Give every character one problem, one color and one clear feature.
3. Describe the characters as text, not only as pictures.
4. Plan one event per page, and one small joke for the whole story.
5. Put all rules into the source: no invented numbers, exact product names.
6. Choose the format for the final medium, landscape for video and portrait for phones.
7. Compare every page with the script before using Revise.
8. Write a separate narration script, and add the pronunciation of **all** names.
9. Ask the AI to report what it could not do.
10. Let a person who knows the product, and a person who does not, look at the result.

The last point is something I have not done yet for this manga. Before anybody uses it in real marketing, the colleagues who know Nexus well should check whether the story matches how the product is introduced in reality.

### 6.7 How I will use this in my own daily work

The ideas above are about marketing and onboarding. But the question of the quest is also about my own work, so here is what I plan to do concretely in the next weeks.

**First, a one-page comic for each new requirement that is hard to explain.** When a customer describes a problem in a meeting, I usually write notes and later turn them into a specification. The problem is that the customer only sees the specification, which is long and abstract. Next time, I will write the situation as a short story with two or three characters from the customer's side, generate one page with Comics, and send it together with the meeting notes. The question to the customer is simple: "Is this what happens in your factory?" I expect that this will bring corrections much earlier than a review of a long document. It takes me about thirty minutes, most of it for the story text, which I have to write anyway.

**Second, the script files as a team template.** The five text files from this project (story, character bible, comic prompt, narration, task prompt) are a template. A colleague who wants to make a manga for another product, for example iFactiS Knowledge, can copy the files, change the product page link, the problem and the characters, and keep the rules. The rules are the valuable part: no invented numbers, exact product names, short speech bubbles, and a note that the story is fictional. These rules protect us from the typical mistakes of AI content, and nobody has to rediscover them.

**Third, a check step that I take seriously.** This experiment showed me again that an AI report of "everything is done" is not the same as a check. Gemini said that all voices were distinct, and a simple second test showed that two of them sounded the same. In my development work, I see the same pattern with AI-generated code: the tool says that the tests pass, but sometimes it has changed the test. So I will keep the habit from this project: for every AI result, write down the claims, and check each claim with a method that does not depend on the same tool, or at least on the same conversation.

**Fourth, I will be careful with accounts.** Task only worked on a personal account. That is fine for a fictional story, but in daily work it is a risk. Before I use Task for anything related to customers, I will ask whether a company account will get the feature, and until then I will use it only for public or invented material. I think it is important to say this clearly in the team, because a useful tool on a private account is exactly how company data ends up in the wrong place.

**Fifth, measure the time honestly.** For this article, the AI waiting time was about twelve minutes in total. The real effort was several hours for reading the product page, writing the story, preparing the characters, and checking the results. If I present this workflow to the team, I will show both numbers. Otherwise people will expect a promotional manga in fifteen minutes and will be disappointed, or worse, they will skip the checks to reach that time.

## 7. FAQ

### Do I need a paid plan?

According to Google's announcement, Comics started with Pro and Ultra users, and free users should follow. Both accounts in my test had a Pro plan, so I cannot say how it looks on a free account.

### Can I do everything with one account?

Possibly with a personal account, if it has both features. I used the work account for the comic and the personal account for the task, because the work account did not offer Task. If your files belong to your company, please clarify the rules first.

### Why not use Video Overview in NotebookLM?

Video Overview creates its own explanation video from your sources. I wanted to keep the finished manga pages exactly as they are and only add voices. That is a different job.

### Does the comic really use my character pictures?

I cannot prove which source had more influence, because I used text and pictures together. I can only say that the characters in the comic match my designs well. If you want to know exactly, you could generate the same story twice, once with only the text and once with both.

### Can I choose the voices in Gemini Task?

I only asked for clearly different voices, and Gemini selected them from prebuilt options. Next time, I would describe each voice, for example "an older man with a deep, slow voice" for Sato and "an older man with a soft, warm voice" for Mr. Hoshino.

### What if Task is not available for me?

Then you can still do it by hand. Create the audio with a text-to-speech tool, and combine one page and one audio file at a time in a video editor. It takes longer, but there is no magic in it. The Task simply does these steps for you.

## 8. Conclusion

I started with the question of whether two AI features can turn a product into a story. They can, and better than I expected. NotebookLM Comics kept four characters consistent over six pages, and Gemini Task produced a complete narrated video from a PDF and a script.

But the tools did not invent the reason why Mika runs down the stairs. That came from the problem that the product is supposed to solve. If I had only written "make a manga about a production management system", I would probably have received six pretty pages that nobody remembers.

So, if you want to try this, do not start with the tool. Start with one annoying question that your customer hears every week. For our fictional factory, it was "Where is order 47?" What is it for yours?

## References

- [iFactiS Nexus product page](https://lp.ifactis.com/en/nexus/)
- [Google: Turn notes into comics with Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/comic/)
- [Google Help: Generate comics in Gemini Notebook](https://support.google.com/gemininotebook/answer/19048732?hl=en)
- [Google Help: Manage your tasks and workflows in Gemini Apps](https://support.google.com/gemini/answer/17094507?hl=en)
- [Gemini Notebook on X: Introducing comics](https://x.com/Gemini_Notebook/status/2130352308068524537)
- [@ai_jitan on X: a detailed guide to the Comics feature (Japanese)](https://x.com/ai_jitan/status/2131505282295779725)
