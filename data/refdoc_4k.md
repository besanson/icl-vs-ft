# Structured-Output Task Manual (4k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Tabular output

The input asks for the answer as a table. The task is to return a table with the requested columns and one row per item.

Worked examples in this edition: 4.

### 2.2 Named-entity extraction

The input supplies a passage (for example a recipe's ingredient list or a news sentence) and asks for the entities of a stated type. The task is to return those entities, and only those, as a JSON list of strings copied from the passage.

Worked examples in this edition: 4.

### 2.3 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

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

### Example 1 — Tabular output

**System instruction**

````text
You are an AI assistant. You should describe the task and explain your answer. While answering a multiple choice question, first output the correct answer(s). Then explain why other answers are wrong. You might need to use additional knowledge to answer the question.
````

**Input**

````text
What happens next in this paragraph?

How to serve sangria 
Serve sangria from a pitcher or punch bowl. 
Choose a clear pitcher or punch bowl to showcase the beauty of the sangria. Choose a pitcher or bowl large enough fit an entire bottle of wine and to serve 8 drinks.
Select from the following.
 (A). Fill glasses by pouring them from the pitcher or use a ladle to fill glasses from a punch bowl. A dispenser is not a good choice for serving sangria, as the fruit can clog the spout.;
 (B). Serve sangria in the following locations : At parties, so-called " space cosmos " concentrate the juice in the pitcher and water in the punch bowl. Here are some locations that serve sangria: margaritas, apple blend, rainforest, gewurz, maple creek, flagpole and multiple other bars.;
 (C). Store the pitchers in individual individual holders or set aside for the sake of the guests. Position the pitcher in the exact center of a living or dining room table or in the middle of the table for presentation purposes.;
 (D). Choose an open spout, with rounded sides for maximum fermentation. Draw up a table of sangria.;
````

**Response**

````text
(A). Fill glasses by pouring them from the pitcher or use a ladle to fill glasses from a punch bowl. A dispenser is not a good choice for serving sangria, as the fruit can clog the spout.

This is the correct answer because it explains the appropriate way to serve sangria and why a dispenser would not be suitable for serving sangria due to the potential clogging of the spout by the fruit.

(B) is incorrect because it discusses irrelevant information about the locations where sangria is served and does not explain what happens next in the process of serving sangria.

(C) is incorrect because storing pitchers and choosing their position is not related to how to serve sangria. The main focus of the paragraph is serving, not storing or presentation.

(D) is incorrect because it talks about choosing an open spout and discusses fermentation, which is not relevant to the process of serving sangria. The paragraph focuses on the actual act of serving the drink, not the preparation or fermentation process.
````

### Example 2 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1/2 lb. butter or margarine, 1/2 c. Crisco, 2 3/4 c. sugar, 5 eggs, 1 c. sweet milk, 3 c. flour, 1 tsp. lemon

````

**Response**

````text
["butter or margarine", "Crisco", "sugar", "eggs", "sweet milk", "flour", "lemon"]
````

### Example 3 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. The Arlington Institute -  The Arlington Institute (or TAI) is a 501(c)(3) non-profit think tank specializing in predictive modeling of future events that is futures studies. It was founded in 1989 by former naval officer and military expert John L. Petersen in Arlington Virginia.
The answer is:
````

**Response**

````text
company
````

### Example 4 — Tabular output

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.

Table: ['Rank', 'Nation', 'Gold', 'Silver', 'Bronze', 'Total']. ['1', 'India', '102', '58', '37', '197']. ['2', 'Nepal', '32', '10', '24', '65']. ['3', 'Sri Lanka', '16', '42', '62', '120']. ['4', 'Pakistan', '10', '36', '30', '76']. ['5', 'Bangladesh', '2', '10', '35', '47']. ['6', 'Bhutan', '1', '6', '7', '14']. ['7', 'Maldives', '0', '0', '4', '4']. Question:which countries won medals?

````

**Response**

````text
Output: Bhutan and Maldives won medals.

Part 1: Identify the question being asked.
Usage: The question being asked is "which countries won medals?"

Part 2: Identify the data needed to answer the question.
Usage: The data needed to answer the question is the list of countries that won medals.

Part 3: Analyze the data and come up with an answer.
Usage: The incorrect answer given is "Bhutan and Maldives won medals." This is incorrect because the table clearly shows that all countries listed won medals, not just Bhutan and Maldives.
````

### Example 5 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Mix flour, shortening and brown sugar., Save 1 cup of crumbs for top., Add soda to boiling water., Add table syrup., Mix with flour, shortening and sugar mixture., Pour in greased and floured 13 x 9 x 2-inch pan., Bake at 350° for 40 to 45 minutes.
Student:
````

**Response**

````text
["flour", "shortening", "brown sugar", "crumbs", "soda", "water", "table syrup"]
````

### Example 6 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Cantillon Brewery -  Cantillon Brewery (Brasserie-Brouwerij Cantillon) is a small Belgian traditional family brewery based in Anderlecht Brussels and founded in 1900 notable for its lambic beers.
Answer:
````

**Response**

````text
company
````

### Example 7 — Tabular output

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Detailed Instructions: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Q: Table: ['Year', 'Film', 'Role', 'Language', 'Notes']. ['2009', 'Toss: A Flip of Destiny', 'Sherry', 'Hindi', '']. ['2009', 'Aa Okkadu', 'Dr. Pavitra', 'Telugu', '']. ['2010', 'Mouna Ragam', 'Sandhya', 'Telugu', '']. ['2010', 'Saradaga Kasepu', 'Manimala', 'Telugu', '']. ['2010', 'Orange', 'Madhu', 'Telugu', 'Special appearance']. ['2012', 'Kamaal Dhamaal Malamaal', 'Maria', 'Hindi', '']. ['2013', 'Mahankali', 'Tanisha', 'Telugu', '']. ['2013', 'Shadow', '', 'Telugu', '']. ['2013', 'Eepeeko', '', 'Tamil', 'Filming']. ['2013', 'Black Coffee', '', 'Malayalam', 'Filming']. ['2014', 'Koothara', 'Shaista', 'Malayalam', 'Filming']. ['2014', 'Kotha Janta', '', 'Telugu', 'Filming']. ['2013', 'Serndhu Polama', '', 'Tamil', 'Filming']. Question:what are all of the movies madhuurima has acted in?
A:
````

**Response**

````text
Part 1: Misinterpret the question.
Usage: Madhuurima has acted in all the movies.
Explanation: This answer is incorrect because the question asks for a list of movies that Madhuurima has acted in, not all the movies.
````

### Example 8 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Problem:Thaw potatoes., Combine margarine, salt, pepper, onion, sour cream, soup and cheese., Blend together with potatoes., Pour into 3-quart casserole dish or 2 (1 1/2-quart) dishes., Mix crushed corn flakes and margarine together., Sprinkle over potato mixture. Bake at 350° for 45 minutes.
Solution:
````

**Response**

````text
["Potatoes", "Margarine", "Salt", "Pepper", "Onion", "Sour cream", "Soup", "Cheese", "Crushed corn flakes"]
````

### Example 9 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task you are given a sentence. You must judge whether the object of the main clause is singular(like: apple) or plural(like: apartments). Label the instances as "Singular" or "Plural" based on your judgment.
Problem:Through his cruelty and misdeeds, the king had bred his ten thousand wolves : each one living in the heart of a courtier.
Solution:
````

**Response**

````text
Plural
````

### Example 10 — Tabular output

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.

Table: ['Institution', 'Location', 'Nickname', 'Founded', 'Type', 'Enrollment', 'Joined']. ['AIB College of Business', 'Des Moines, Iowa', 'Eagles', '1921', 'Private', '1,000', '2010']. ['Clarke University', 'Dubuque, Iowa', 'Crusaders', '1843', 'Private/Roman Catholic', '1,230', '19881']. ['Grand View University2', 'Des Moines, Iowa', 'Vikings', '1896', 'Private/Lutheran (ELCA)', '1,750', '1989']. ['Mount Mercy University', 'Cedar Rapids, Iowa', 'Mustangs', '1928', 'Private/Roman Catholic', '1,490', '1988']. ['Saint Ambrose University', 'Davenport, Iowa', "Fighting Bees (men's) Queen Bees (women's)", '1882', 'Private/Roman Catholic', '3,623', '1990']. ['Viterbo University', 'La Crosse, Wisconsin', 'V-Hawks', '1923', 'Private/Roman Catholic', '2,991', '1988']. ['William Penn University2', 'Oskaloosa, Iowa', "Statesmen (men's) Lady Statesmen (women's)", '1873', 'Private/Quaker', '1,550', '2001']. Question:which institutions are part of the midwest collegiate conference?
````

**Response**

````text
According to the table, AIB College of Business, Clarke University, Grand View University, Mount Mercy University, Saint Ambrose University, Viterbo University, and William Penn University are all part of the Midwest Collegiate Conference.
````

### Example 11 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Mix dry ingredients thoroughly in large bowl (6 to 8-quart cup capacity). Cut in Crisco with pastry blender or mixer until fine crumbs are obtained and Crisco is evenly dispersed. Store, tightly covered, in refrigerator. Use within 3 months. Use for biscuits, muffins, pancakes and more.
Output:
````

**Response**

````text
["dry ingredients", "Crisco"]
````

