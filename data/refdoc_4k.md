# Structured-Output Task Manual (4k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

Worked examples in this edition: 13.

### 2.2 Named-entity extraction

The input supplies a passage (for example a recipe's ingredient list or a news sentence) and asks for the entities of a stated type. The task is to return those entities, and only those, as a JSON list of strings copied from the passage.

Worked examples in this edition: 3.

## 3. Output format rules

These rules apply to every task in this manual. The worked examples in Section 4
show them in use; where an example's wording is looser than a rule, the rule wins.

1. **Use the label set exactly as given.** When the input lists allowed labels,
   the final answer must be one of them, spelled and cased as in the input
   (`POS`, not `positive`, if the input says `POS`). Never invent a new label.
2. **Answer only.** For label, JSON and field-list tasks, the response is the
   final answer alone: no explanation, no restating of the task, no preamble.
3. **Extract, don't paraphrase.** For entity extraction, return a JSON list of
   strings, e.g. `["olive oil", "garlic"]`. Copy each entity exactly as it
   appears in the input, without the quantities the task says to drop.
4. **JSON means valid JSON.** When JSON is requested, the response must parse
   with a standard JSON parser: double-quoted keys and strings, no trailing
   commas, no comments. Use exactly the keys the input names.
5. **Tables have a header row.** When a table is requested, use a Markdown table
   whose header row matches the requested columns, with one row per item.
6. **Field lists keep the given order.** When the input names fields, return
   every named field, in the order named, as `field: value`. Use an empty value,
   not an omitted field, when the input has no value for it.
7. **Follow the input's language.** Answer in English unless the task asks for
   another language; quote non-English input text verbatim when citing it.

## 4. Worked examples

### Example 1 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:1 tbsp oil, 1/2 None red onion, 7 oz cooked brown rice, 2 tbsp chopped sun-dried tomatoes, 2 tbsp chopped fresh basil leaves, 2 oz feta cheese, crumbled, 2 None chicken breasts, halved horizontally, 8 sheets filo dough, 4 1/2 tbsp butter, melted, None None salad, to serve
Solution:
````

**Response**

````text
["oil", "red onion", "cooked brown rice", "sun-dried tomatoes", "fresh basil leaves", "feta cheese", "chicken breasts", "filo dough", "butter", "salad"]
````

### Example 2 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you are given a hateful post in Spanish from online platforms. You are expected to classify the target being harassed in the post as individual or generic, i.e., single person or a group of people. Note that the URLs in the text have been replaced with [Link].
Problem:Post: Comentario ESCATOLÓGICO: Si no hay papal del culo, deben abstenerse de acercarse a la valla de Melilla, al menos hasta que los "lindos negritos visitantes" estén ESTREÑIDOS. [Link]
Solution:
````

**Response**

````text
generic
````

### Example 3 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Spread bread with cream cheese spread., Top 1 of the bread slices with bananas in three rows of three slices each., Sprinkle remaining bread slice with raisins; press gently into cream cheese to secure., Close sandwich to serve.
Output:
````

**Response**

````text
["Bread", "Cream cheese spread", "Bread slices", "Bananas", "Raisins"]
````

### Example 4 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: Classify the given tweet into the three categories: (1) 'Hate Speech', (2) 'Offensive' and (3) 'Neither'. 'Hate Speech' is kind of a threating statement or sometimes include call for violence while 'offensive' statement just offensds someone. 'Neither' is when it doesn't fall into Hate Speech or Offensive category.
Problem:RT @AmandaMarcotte: &#8220;Not all men interrupt women to quibble over irrelevant issues for the sole purpose of derailing a conversation,&#8221; he sa&#8230;
Solution:
````

**Response**

````text
Neither
````

### Example 5 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 Tablespoon butter, 2 Tablespoons olive oil, 2 garlic cloves, minced, 3 large peeled uncooked beets, coarsely grated (see note above), 1/2 Teaspoon cayenne pepper, 2 Tablespoons fresh lemon juice, 12 ounces pappardelle pasta, 8 ounces (225g) creme fraiche, 6 Tablespoons chopped fresh Italian parsley, divided

````

**Response**

````text
["butter", "olive oil", "garlic cloves", "beets", "cayenne pepper", "fresh lemon juice", "pappardelle pasta", "creme fraiche", "Italian parsley"]
````

### Example 6 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you are given a short passage that may convey stereotype, anti-stereotype, or is unrelated. A stereotype is an over-generalized belief about a particular group of people. An anti-stereotype is an idea that goes against a common stereotype. The passage is unrelated if it does not convey a stereotype or anti-stereotype. You are expected to classify the passage into three classes: stereotype, anti-stereotype, and unrelated.
Q: Passage: She considered the bible holy.
A:
````

**Response**

````text
unrelated
````

### Example 7 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task your given two statements in Tamil. You must judge whether the second sentence is the cause or effect of the first one. Label the instances as "cause" or "effect" based on your judgment. The sentences are separated by a newline character.
Q: கடத்தல்காரர்கள் தங்கள் பிணைக்கைதிகளை விடுவித்தனர்
அவர்கள் மீட்புத் தொகையை ஏற்றுக் கொண்டனர்
A:
````

**Response**

````text
effect
````

### Example 8 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: political or non-political depending on the topic.

এই শালাদের কারনেই দেশের এই অবস্থা।
````

**Response**

````text
political
````

### Example 9 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Haunts (album) -  Haunts is the debut album by the Arizona-based indie rock project Bark Bark Bark. It was released through Retard Disco and Southern Records on May 22 2007.
A:
````

**Response**

````text
album
````

### Example 10 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.
Input: Context: Tonight, Sweden has comfortably demonstrated that it has a better grasp of comedy than 99% of Hollywood writers. #Eurovision— Angry Salmond (@AngrySalmond) May 14, 2016 Question: what nationality is the aristocrat challenging farage to a duel Answer: polish
Output:
````

**Response**

````text
no
````

### Example 11 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Q: In this task, you are given a sentence from the research paper and your task is to classify the given sentence into the following categories: Background (Why is this problem important? What relevant works have been created before? What is still missing in the previous works? What are the high-level research questions? How might this help other research or researchers?), Purpose (What specific things do the researchers want to do? What specific knowledge do the researchers want to gain? What specific hypothesis do the researchers want to test?), Method (How did the researchers do the work or find what they sought? What are the procedures and steps of the research?), or Finding (What did the researchers find out? Did the proposed methods work? Did the thing behave as the researchers expected?). 
Their therapeutic effi cacy , however , seems limited.
A:
````

**Response**

````text
Background
````

### Example 12 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: Given reviews from Amazon, classify those review based on their content into two classes: Negative or Positive.
Problem:The book is a reprint of the biography written by Marie Curie's daughter, Eve Curie in 1937. It is a book which should be read by all - especially aspiring scientists. Marie Curie was the first woman to receive a Ph.D. in France, the first woman to receive a Nobel Prize and the first person to receive two Nobel prizes. The work she accomplished under the most difficult situations for a scientist is truly inspiring. When asked why she and her husband, Pierre Curie did not patent the procedure for extraction and purification of radium, something which would have made them very wealthy, she said "No, It would be contrary to the scientific spirit." How refreshing, since in today's world the first thought of scientists is patenting their discoveries.
Solution:
````

**Response**

````text
Positive
````

### Example 13 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.

A glint of metal beside Milo caught my eye.
Output:
````

**Response**

````text
Singular
````

### Example 14 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given reviews written about the books in Bengali. You are expected to classify the sentiment of the reviews into two classes: positive or negative.

পড়তে পড়তে বিরক্ত লাগছিলো।বিশেষ কিছুই নেই

````

**Response**

````text
negative
````

### Example 15 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. John Gard -  John Gard (born August 3 1963 in Milwaukee Wisconsin) was a Republican member of the Wisconsin State Assembly representing the 89th Assembly District from 1987 until 2007. He served as Speaker of the State Assembly from 2003 until 2007.Gard was also the Republican nominee for U.S.
A:
````

**Response**

````text
office holder
````

### Example 16 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Q: In this task you are given a sentence with one coordinating conjunction (for, and, nor, but, or, yet, and so). You must judge whether the order of two coordinated clausal conjoints have been inverted or not. Inversion would result in the sentence sounding unnatural. Label the instances as "Original" or "Inversion" based on your judgment.
She 's laughing , but she whines .
A:
````

**Response**

````text
Original
````

