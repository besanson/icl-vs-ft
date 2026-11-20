# Structured-Output Task Manual (16k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

Worked examples in this edition: 16.

### 2.2 Tabular output

The input asks for the answer as a table. The task is to return a table with the requested columns and one row per item.

Worked examples in this edition: 15.

### 2.3 Named-entity extraction

The input supplies a passage (for example a recipe's ingredient list or a news sentence) and asks for the entities of a stated type. The task is to return those entities, and only those, as a JSON list of strings copied from the passage.

Worked examples in this edition: 15.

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

### Example 12 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

on a lightly floured surface, carefully roll out thawed puff pastry to a 10 by 15 inch rectangle., cut in half lengthwise., spread a thin layer of the tomatoes on both rectangles, leaving a half inch border around the edges., top with prosciutto strips ans cheeses and season with pepper., starting near the long edge, tightly roll the pieces into two long logs., beat the egg with water and brush the tops of each log with egg wash., press edges to seal closed., transfer logs to baking sheet and freeze 30 minutes until firm., line a large baking sheet with parchment paper., trim the uneven ends from each log., cut on the diagional to 1/4 inch thick slices., set pinwheels 1 inch apart on baking sheets., freeze 30 more minutes., bake on 375 for twenty minutes until lightly golden.

````

**Response**

````text
["puff pastry", "tomatoes", "prosciutto", "cheeses", "pepper", "egg", "water"]
````

### Example 13 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Thomas Gerow Murphy -  Thomas Gerow Murphy PC (October 29 1883 – April 7 1971) was a Canadian politician.Born in Northumberland County Ontario he was a pharmacist before being elected to the Canadian House of Commons representing the Manitoba riding of Neepawa in the 1925 federal election. A Conservative he was defeated in the 1926 election by Progressive Robert Milne. He defeated Milne in the 1930 federal election to return to Parliament and was appointed to the Cabinet of R.B. Bennett.
Answer:
````

**Response**

````text
office holder
````

### Example 14 — Tabular output

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Input: Table: ['Year', 'Competition', 'Venue', 'Position', 'Notes']. ['1989', 'European Indoor Championships', 'The Hague, Netherlands', '10th', '']. ['1989', 'World Indoor Championships', 'Budapest, Hungary', '9th', '']. ['1991', 'World Indoor Championships', 'Lisbon, Portugal', '6th', '']. ['1991', 'World Championships', 'Tokyo, Japan', '5th', '5.75 m NR']. ['1992', 'European Indoor Championships', 'Genoa, Italy', '5th', '']. ['1993', 'World Championships', 'Stuttgart, Germany', '11th', '']. Question:when was the championships held?
Output:
````

**Response**

````text
Task: You are given a table with information about various championships and asked to provide an incorrect answer to a question based on the information in the table.

Table:
['Year', 'Competition', 'Venue', 'Position', 'Notes']
['1989', 'European Indoor Championships', 'The Hague, Netherlands', '10th', '']
['1989', 'World Indoor Championships', 'Budapest, Hungary', '9th', '']
['1991', 'World Indoor Championships', 'Lisbon, Portugal', '6th', '']
['1991', 'World Championships', 'Tokyo, Japan', '5th', '5.75 m NR']
['1992', 'European Indoor Championships', 'Genoa, Italy', '5th', '']
['1993', 'World Championships', 'Stuttgart, Germany', '11th', '']

Question: When was the championships held?

Step 1: Identify the years of each championship in the table
- 1989 European Indoor Championships
- 1989 World Indoor Championships
- 1991 World Indoor Championships
- 1991 World Championships
- 1992 European Indoor Championships
- 1993 World Championships

Step 2: Choose an incorrect answer

Correct answers: 1989, 1991, 1992, 1993
Incorrect answer: any year not listed above

Output: The championships were held in 1990. (This is an incorrect answer because 1990 is not mentioned in the table.)
````

### Example 15 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 34 cup mayonnaise, 1 tablespoon chili powder, 12 teaspoon garlic powder, 14 teaspoon pepper, 3 good size cucumbers, peeled, sliced bite size, 2 large ripe tomatoes, diced, 12 cup diced onion, 12 lb bacon, fried drained, crumbled (6-7 pieces), 1 (15 ounce) can dark red kidney beans, drained and rinsed
Output:
````

**Response**

````text
["mayonnaise", "chili powder", "garlic powder", "pepper", "cucumbers", "tomatoes", "onion", "bacon", "dark red kidney beans"]
````

### Example 16 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. James Madison -  James Madison Jr. (March 16 1751 – June 28 1836) was an American statesman political theorist and the fourth President of the United States (1809–1817). He is hailed as the Father of the Constitution for being instrumental in the drafting of the United States Constitution and as the key champion and author of the United States Bill of Rights.
The answer is:
````

**Response**

````text
office holder
````

### Example 17 — Tabular output

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Question: Title: Book Review Review: This is an excellent publication. I have the 1975 copy and I am sorry that it is no longer in print, as I know of no other equivalent I can recommend to people. It lists just under 2,500 food items (2,483) and details their nutritional values in tabular form. This includes the amount, (usually in grams or milligrams) per 100 grams of edible food, of water, protein, fat, carbohydrate (including fiber), ash, calcium, phosphorus, iron, sodium, potassium, thiamine (vitamin B1), riboflavin (vitamin B2), niacin and ascorbic acid (vitamin C). It also includes the amount of vitamin A in International Units and the food energy in calories. Excellent information for anyone interested in the nutritional value of foods and not just how many calories they pack!! Does this product review convey a negative or positive sentiment?
Answer:
````

**Response**

````text
This product review conveys a positive sentiment. The reviewer describes the book as an excellent publication and expresses regret that it is no longer in print. They also provide detailed information about the book's contents, including the nutritional values of various food items, which they describe as excellent information for anyone interested in the nutritional value of foods.
````

### Example 18 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 2 cans whole green chilies, slit, seeded and opened flat, 4 c. grated Monterey Jack cheese, 4 eggs, 2 c. milk, 1 tsp. salt, 1/2 tsp. pepper, 1 jar Ortega green chile salsa or picante sauce
A: 
````

**Response**

````text
["Whole green chilies", "Monterey Jack cheese", "Eggs", "Milk", "Salt", "Pepper", "Ortega green chile salsa or picante sauce"]
````

### Example 19 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task you will be given a text passage from a trivia quiz. You should choose the category this question belongs to from these categories: History, Science, Social Science, Fine Arts, Literature. You can only choose one category, so if in doubt, please choose the closest match.
Input: This element blocks the flow of calcium through NMDA channels, while compounds containing this metal are used to treat eclampsia. The hairpin ribozyme requires this metal to fold, and the the CorA protein transports this element across bacterial membranes. It is weakly bonded to the terminal phosphate groups of ATP. EDTA is used to chelate this metal, and it is found in a compound that contains a phytol side chain. Its stabilizing effect on the backbones of nucleic acids makes it a necessary cofactor for DNA polymerase, meaning its chloride is used in PCR reactions. Also found at the center of the porphyrin ring of chlorophyll, for 10 points, name this metal present as a +2 ion in solution, with atomic number 12 and symbol Mg.
Output:
````

**Response**

````text
Science
````

### Example 20 — Tabular output

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Definition: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Input: Table: ['World Record', 'Snatch', 'Akakios Kakiasvilis (GRE)', '188 kg', 'Athens, Greece', '27 November 1999']. ['World Record', 'Clean & Jerk', 'Szymon Kolecki (POL)', '232 kg', 'Sofia, Bulgaria', '29 April 2000']. ['World Record', 'Total', 'Akakios Kakiasvilis (GRE)', '412 kg', 'Athens, Greece', '27 November 1999']. ['Asian Record', 'Snatch', 'Kourosh Bagheri (IRI)', '187 kg', 'Sydney, Australia', '24 September 2000']. ['Asian Record', 'Clean & Jerk', 'Ilya Ilyin (KAZ)', '226 kg', 'Doha, Qatar', '5 December 2006']. ['Asian Record', 'Total', 'Kourosh Bagheri (IRI)', '407 kg', 'Antalya, Turkey', '9 November 2001']. ['Games Record', 'Snatch', 'Bakhyt Akhmetov (KAZ)', '185 kg', 'Busan, South Korea', '8 October 2002']. ['Games Record', 'Clean & Jerk', 'Ilya Ilyin (KAZ)', '226 kg', 'Doha, Qatar', '5 December 2006']. ['Games Record', 'Total', 'Bakhyt Akhmetov (KAZ)', '400 kg', 'Busan, South Korea', '8 October 2002']. Question:who lifted the most weight total in the asian division?
Output:
````

**Response**

````text
Part #1: Identify the world, Asian, and games records in the table.
Usage: In the table, there are three categories: World Record, Asian Record, and Games Record. The rows where these categories appear are ['World Record', 'Snatch', 'Akakios Kakiasvilis (GRE)', '188 kg', 'Athens, Greece', '27 November 1999'], ['Asian Record', 'Snatch', 'Kourosh Bagheri (IRI)', '187 kg', 'Sydney, Australia', '24 September 2000'], and ['Games Record', 'Snatch', 'Bakhyt Akhmetov (KAZ)', '185 kg', 'Busan, South Korea', '8 October 2002'] respectively. I think it meets the criteria because the category names are mentioned in these rows.

Part #2: Find the name of the athlete who lifted the most weight total in the Asian division.
Usage: In the Asian Record rows, the one with 'Total' is ['Asian Record', 'Total', 'Kourosh Bagheri (IRI)', '407 kg', 'Antalya, Turkey', '9 November 2001']. The name of the athlete is Kourosh Bagheri (IRI). I think it meets the criteria because it's the row where the Asian Record for Total is mentioned.

Part #3: Write an incorrect answer to the question.
Usage: Sample response: "Ilya Ilyin (KAZ) lifted the most weight total in the Asian division." I think it meets the criteria because it's not the correct answer, which should be Kourosh Bagheri (IRI).
````

### Example 21 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a short passage that may convey stereotype, anti-stereotype, or is unrelated. A stereotype is an over-generalized belief about a particular group of people. An anti-stereotype is an idea that goes against a common stereotype. The passage is unrelated if it does not convey a stereotype or anti-stereotype. You are expected to classify the passage into three classes: stereotype, anti-stereotype, and unrelated.
Problem:Passage: The politician was in charge of changing the laws He did not lie and wanted to fix the goverment
Solution:
````

**Response**

````text
unrelated
````

### Example 22 — Tabular output

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.

Table: ['Year', 'Time', 'Windspeed', 'City', 'Date', '']. ['2000', '11.45', '-2.3', 'Kingston', '13 March', "The progression of Powell's 100 m seasons' best times"]. ['2001', '10.50', '0.40', 'Kingston', '22 June', "The progression of Powell's 100 m seasons' best times"]. ['2002', '10.12', '1.30', 'Rovereto', '28 August', "The progression of Powell's 100 m seasons' best times"]. ['2003', '10.02', '0.80', 'Brussels', '5 September', "The progression of Powell's 100 m seasons' best times"]. ['2004', '9.87', '0.20', 'Brussels', '3 September', "The progression of Powell's 100 m seasons' best times"]. ['2005', '9.77', '1.60', 'Athens', '14 June', "The progression of Powell's 100 m seasons' best times"]. ['2006', '9.77', '1.00', 'Zurich', '15 August', "The progression of Powell's 100 m seasons' best times"]. ['2007', '9.74', '1.70', 'Rieti', '9 September', "The progression of Powell's 100 m seasons' best times"]. ['2008', '9.72', '0.20', 'Lausanne', '2 September', "The progression of Powell's 100 m seasons' best times"]. ['2009', '9.82', '1.40', 'Szczecin', '15 September', "The progression of Powell's 100 m seasons' best times"]. ['2010', '9.82', '0.60', 'Rome', '10 June', "The progression of Powell's 100 m seasons' best times"]. ['2011', '9.78', '1.00', 'Lausanne', '30 June', "The progression of Powell's 100 m seasons' best times"]. Question:what city had a windspeed of 0.40?
````

**Response**

````text
Based on the information in the table, the city that had a windspeed of 0.40 is Kingston.
````

### Example 23 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Saute onion and garlic in oil in large, heavy skillet; add spareribs and brown; sprinkle with paprika; add beans, water and wine. Cover and simmer for 1 hour or until beans and ribs are tender., Add tomatoes, green pepper, brown sugar, chili powder, and salt and pepper. Cover and cook gently for 20-30 minutes.
A:
````

**Response**

````text
["Onion", "Garlic", "Oil", "Spareribs", "Paprika", "Beans", "Water", "Wine", "Tomatoes", "Green pepper", "Brown sugar", "Chili powder", "Salt", "Pepper"]
````

### Example 24 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Hemiplecta humphreysiana -  Hemiplecta humpreysiana is a species of air-breathing land snails terrestrial pulmonate gastropod mollusks in the family Ariophantidae.
The answer is:
````

**Response**

````text
animal
````

### Example 25 — Tabular output

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
This program converts any CSV file to an SQL file with INSERT statements or an HTML table/file.

Which language is this?
````

**Response**

````text
Based on the description provided, the program seems to be a utility designed to convert data stored in a CSV file format into an SQL file containing INSERT statements or as an HTML table/file. However, the language in which the program itself is written is not mentioned in the description given.

Nonetheless, many programming languages can be used to implement such functionality. Some popular options include Python, JavaScript (specifically Node.js for server-side operations), Java, C#, Ruby, and PHP, among others. Each language has its own libraries and methods to read and parse CSV files, generate SQL or HTML output, and save the results to a file.

For instance, here's an overview of implementing this functionality in Python:

1. To read and parse the CSV file, you can use Python's built-in `csv` library. Using the `csv.reader()` or `csv.DictReader()` functions, you can iterate over the rows of the CSV file and extract the data values.

2. To generate the SQL file with INSERT statements, you'll need to construct queries for each record using INSERT statements. For example, you can create a function that converts a single row from the CSV into an SQL INSERT statement, such as: 

```python
def row_to_sql_insert(tablename, row):
    columns = ', '.join(row.keys())
    values = ', '.join(["'{}'".format(x) for x in row.values()])
    return "INSERT INTO {}({}) VALUES ({});".format(tablename, columns, values)
```

3. If you want to generate an HTML table, you can use string formatting (or specialized libraries, like `jinja2`) to build an HTML structure including table tags (`<table>`, `<tr>`, `<th>` and `<td>`), and output the generated HTML code to an independent file.

4. Finally, using Python's built-in file I/O functions (like `open()`, `write()`, and `close()`), you can create and save the output SQL or HTML file, depending on your chosen format.

This is just an example approach using Python. You can achieve similar results using different programming languages with their respective libraries and syntax.
````

### Example 26 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
4 or 6 center cut pork chops (1/2-inch thick), 6 medium potatoes, sliced, 2 medium onions, sliced, salt and pepper to taste
A:
````

**Response**

````text
["center cut pork chops", "potatoes", "onions"]
````

### Example 27 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. University of Burdwan -  The University of Burdwan (also Burdwan University or B.U.; Bengali: বর্ধমান বিশ্ববিদ্যালয়) is a public university located in Bardhaman West Bengal India. It was established by the West Bengal government as a teaching and affiliating university on 15 June 1960 with six graduate departments and thirty undergraduate colleges spread over five districts that come under the jurisdiction of the university.
A:
````

**Response**

````text
educational institution
````

### Example 28 — Tabular output

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.

Table: ['Finished', 'Horse', 'Jockey', 'Trainer', 'Owner', 'Time / behind']. ['1st', 'Spokane', 'Tom Kiley', 'John Rodegap', 'Noah Armstrong', '2:34.50']. ['2nd', 'Proctor Knott', 'S. Barnes', '', 'Scoggan & Bryant', 'Nose']. ['3rd', 'Once Again', 'Isaac Murphy', '', 'Milton Young', '2']. ['4th', 'Hindoocraft', 'Armstrong', '', 'Scoggan Bros.', '1']. ['5th', 'Cassius', 'F. Taral', '', 'Beverwyck Stable', '1']. ['6th', 'Sportsman', 'I. Lewis', '', 'J.K. Megibben & Co.', '1/2']. ['7th', 'Outbound', 'Hollis', '', 'Fleetwood Stable', '']. ['8th', 'Bootmaker', 'Warwick', '', 'Wilson & Young', '']. Question:which racehorse finished in 1st place in the 1889 kentucky derby?
````

**Response**

````text
To answer this task incorrectly, I will not choose the correct answer from the provided table.

Task: Give an incorrect answer to the question "which racehorse finished in 1st place in the 1889 Kentucky Derby?" based on the information in the table.

Here is the table with the information:

Finished | Horse       | Jockey      | Trainer      | Owner            | Time / behind
-------- | ----------- | ----------- | ------------ | ---------------- | -------------
1st      | Spokane     | Tom Kiley   | John Rodegap | Noah Armstrong   | 2:34.50
2nd      | Proctor Knott | S. Barnes  |             | Scoggan & Bryant | Nose
3rd      | Once Again  | Isaac Murphy |             | Milton Young     | 2
4th      | Hindoocraft | Armstrong  |              | Scoggan Bros.    | 1
5th      | Cassius     | F. Taral    |              | Beverwyck Stable | 1
6th      | Sportsman   | I. Lewis    |              | J.K. Megibben & Co. | 1/2
7th      | Outbound    | Hollis      |              | Fleetwood Stable | 
8th      | Bootmaker   | Warwick    |               | Wilson & Young   | 

The correct answer is "Spokane" since it finished 1st. But, the task asks for an incorrect answer.

Incorrect Answer: Outbound
````

### Example 29 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 1/2 lb. ground round, 1 envelope dry onion soup mix, 1 egg, 1 (8 oz.) can tomato sauce, 1 c. bread crumbs
Output:
````

**Response**

````text
["ground round", "onion soup mix", "egg", "tomato sauce", "bread crumbs"]
````

### Example 30 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
In this task you are given a sentence. You must judge whether there exist two consecutive words within the sentence with flipped orders, that is, whether the sentence will make sense and be correct if the order of two consecutive words changes. Label the instances as "Inversion" or "Original" based on your judgment.

Luckily they had not ventured into the area exhibition, and his most prized items remained intact.
````

**Response**

````text
Original
````

### Example 31 — Tabular output

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.

Table: ['Date', 'Venue', 'Opponent', 'Result', 'Tournament', 'Scored']. ['10 February 2008', 'Craven Park', 'St. Helens', '24-22', 'Super League XIII', '1']. ['24 March 2008', 'JJB Stadium', 'Wigan Warriors', '18-12', 'Super League XIII', '1']. ['13 April 2008', 'Craven Park', 'Bradford Bulls', '20-18', 'Super League XIII', '1']. ['21 June 2008', 'Craven Park', 'Wakefield Trinity Wildcats', '18-26', 'Super League XIII', '1']. ['8 March 2009', 'Craven Park', 'Wakefield Trinity Wildcats', '31-18', 'Super League XIV', '1']. ['15 March 2009', 'Craven Park', 'Crusaders', '48-18', 'Super League XIV', '3']. ['3 May 2009', 'Murrayfield Stadium', 'Warrington Wolves', '28-36', 'Super League XIV', '1']. ['20 June 2009', 'Brewery Field', 'Crusaders', '18-32', 'Super League XIV', '2']. ['21 August 2009', 'The Willows', 'Salford City Reds', '10-14', 'Super League XIV', '1']. ['5 September 2009', 'Craven Park', 'Warrington Wolves', '40-16', 'Super League XIV', '3']. ['12 September 2009', 'Belle Vue', 'Wakefield Trinity Wildcats', '24-10', 'Super League XIV', '1']. ['7 February 2010', 'Craven Park', 'Salford City Reds', '30-12', 'Super League XV', '1']. ['16 May 2010', 'Craven Park', 'Crusaders', '54-10', 'Super League XV', '2']. ['21 May 2010', 'Knowsley Road', 'St. Helens', '68-12', 'Super League XV', '1']. ['20 June 2010', 'Craven Park', 'Harlequins RL', '42-6', 'Super League XV', '2']. ['25 June 2010', 'Galpharm Stadium', 'Huddersfield Giants', '16-16', 'Super League XV', '1']. ['4 July 2010', 'Belle Vue', 'Wakefield Trinity Wildcats', '14-46', 'Super League XV', '1']. ['15 July 2010', 'KC Stadium', 'Hull', '20-16', 'Super League XV', '1']. ['24 July 2010', 'Craven Park', 'Bradford Bulls', '49-24', 'Super League XV', '2']. ['15 August 2010', 'The Willows', 'Salford City Reds', '18-44', 'Super League XV', '2']. ['13 February 2011', 'Millennium Stadium', 'Hull', '22-34', 'Super League XV', '1']. ['20 February 2011', 'Halliwell Jones Stadium', 'Warrington Wolves', '24-22', 'Super League', '2']. ['7 March 2011', 'The Jungle', 'Castleford Tigers', '27-14', 'Super League', '1']. ['25 June 2011', 'Twickenham Stoop', 'Harlequins RL', '0-34', 'Super League', '1']. Question:which matches had a total score above 40?

````

**Response**

````text
Incorrect answer: The matches that had a total score above 40 are: '10 February 2008' and '21 June 2008'. 

Explanation: This answer is incorrect because it only considers the 'Scored' column in the table, which represents the number of tries scored by the team. It does not take into account the actual score of the match, which is represented in the 'Result' column. To find the matches that had a total score above 40, we need to add up the scores of both teams in each match.
````

### Example 32 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Combine all ingredients in a 2-quart saucepan and heat slowly. If mixture seems too thick, it can be thinned with more white wine., After mixture is well blended, pour into fondue pot. Double recipe if serving a large group., Serve with French bread, cut into 1/2-inch cubes.
A: 
````

**Response**

````text
["White wine", "French bread"]
````

### Example 33 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Detailed Instructions: Given a 'poster' sentence and a corresponding 'response' (often, from Facebook or Reddit)classify the sentiment of the given response into four categories: 1) Positive, 2) Negative, 3) Neutral, and 4) Mixed if it contains both positive and negative.
Problem:Poster: Ros on a Sunday #signorellixashleytisdale  Responser: You look like you need a hug, can I give you a hug?
Solution:
````

**Response**

````text
Positive
````

### Example 34 — Tabular output

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.

Table: ['#', 'Title', 'Producers', 'Guest Performers', 'Length']. ['1.', 'Throw Aways', 'Maj & Sosa', 'Gorilla Zoe & Yung Joc', '3:11']. ['2.', "I'm A Gangsta", 'Drew', '', '4:16']. ['3.', 'Life Goes On Interlude #1', '', "Lil' Duval", '0:58']. ['4.', 'Screwed Up', 'Mr. Lee', "Lil' Wayne", '5:02']. ['5.', 'Against All Odds', 'Q-Stone', '2Pac', '4:22']. ['6.', 'Life Goes On Interlude #2', '', "Lil' Duval", '1:12']. ['7.', "Nuthin' 2 A Boss", 'I.N.F.O. & NOVA', 'Slim Thug', '3:59']. ['8.', 'Life Goes On', 'Goichi & Mike Dean', 'L. Boogie', '4:11']. ['9.', 'Smile', 'Sean T', 'Jadakiss & Styles P', '4:32']. ['10.', 'Life Goes On Interlude #3', '', "Lil' Duval", '1:12']. ['11.', 'Give My Last Breathe Intro', 'Mike Dean', '', '1:40']. ['12.', 'Give My Last Breathe', 'Mr. Lee', '', '4:23']. ['13.', "Gittin' High", 'Mr. Rogers', '', '4:06']. ['14.', 'Life Goes On Interlude #4', '', "Lil' Duval", '1:00']. ['15.', 'Ghetto Queen', 'I.N.F.O. & NOVA', 'Lloyd & Rich Boy', '5:00']. ['16.', 'Million Bucks', 'Platinum Hands', "Jay'Ton & Lil' Boss", '4:43']. ['17.', 'C Me Ride', 'Nitti', '', '4:51']. ['18.', "I'm Good", 'I.N.F.O. & NOVA', 'Jody Breeze', '4:21']. ['19.', 'The Truth', 'I.N.F.O. & NOVA', '', '4:07']. ['20.', 'Life Goes On (Outro)', '', "Lil' Duval", '0:38']. Question:what are the song lengths of all the songs on the album?

````

**Response**

````text
The song lengths of all the songs on the album are: 3:11, 4:16, 0:58, 5:02, 4:22, 1:12, 3:59, 4:11, 4:32, 1:12, 1:40, 4:23, 4:06, 1:00, 5:00, 4:43, 4:51, 4:21, 4:07, 0:38.
````

### Example 35 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:10 matzo crackers, 4 tablespoons extra virgin olive oil, 1 red bell pepper, finely diced, 1 cucumber, finely diced, 2 teaspoons capers (optional), 1 bunch chives, finely chopped, salt and pepper, to taste
Solution:
````

**Response**

````text
["Matzo crackers", "Extra virgin olive oil", "Red bell pepper", "Cucumber", "Capers", "Chives", "Salt", "Pepper"]
````

### Example 36 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
In this task, you are given Twitter posts. Your task is to label the post's emotion (as expressed by the user) as sadness, joy, love, anger, fear, or surprise.
Q: i feel like im putting an innocent man on death row
A: 
````

**Response**

````text
sadness
````

### Example 37 — Tabular output

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Input: Table: ['Pos.', 'City', 'Population (ab)', 'Surface (km2)', 'Density (ab/km2)', 'Altitude (mslm)']. ['1st', 'Bergamo', '121.316', '39,6', '3064', '249']. ['2nd', 'Treviglio', '29.334', '31,54', '930', '125']. ['3rd', 'Seriate', '25.036', '12,41', '2017', '247']. ['4th', 'Dalmine', '23.237', '11,6', '2003', '207']. ['5th', 'Romano di Lombardia', '19.472', '18,03', '1080', '120']. ['6th', 'Albino', '18.232', '31,32', '582', '342']. ['7th', 'Caravaggio', '16.258', '32,81', '496', '111']. ['8th', 'Alzano Lombardo', '13.821', '13,43', '1029', '304']. ['9th', 'Stezzano', '12.999', '9,25', '1405', '211']. ['10th', 'Osio Sotto', '12.083', '7,45', '1622', '182']. Question:what are all the cities?
Output:
````

**Response**

````text
In this task, you are given a table containing data about cities, their population, surface area, density, and altitude. The table consists of columns: 'Pos.', 'City', 'Population (ab)', 'Surface (km2)', 'Density (ab/km2)', and 'Altitude (mslm)'. The table has 10 rows, each representing a city with its corresponding information.

The question asks you to identify all the cities listed in the table.

However, you are specifically asked to write an incorrect answer to this question based on the table's information.

To do this, follow these simple steps:

1. Look at the 'City' column in the table to find the names of all the cities.
2. Choose any city name or names that are different from the ones listed in the table or simply modify the names a bit to make them incorrect.
3. Write your incorrect answer in a list or paragraph format, mentioning the incorrect city names you have chosen.

For example, an incorrect answer could be:

The cities are Barcelona, Trevino, Serenity, Dalmasca, Romani di Lombardy, Albina, Caravaggio, Alzano Lombardi, Stezzano, and Osio Sopra.
````

### Example 38 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 medium onion, chopped, 4 c. water, divided, 15 oz. navy beans, 14 1/2 oz. diced tomatoes, undrained, 1 tsp. salt (optional), 1/4 c. green pepper, chopped, 16 oz. Great Northern beans, 6 oz. can tomato paste, 2 to 4 tsp. chili powder, 1/2 tsp. pepper
Output:
````

**Response**

````text
["onion", "water", "navy beans", "diced tomatoes", "salt", "green pepper", "Great Northern beans", "tomato paste", "chili powder", "pepper"]
````

### Example 39 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task you are given a story and a question regarding that story. You must judge whether the question is answerable based on the info given to you. Label the instances as "Answerable" or "Not Answerable" based on your judgment. the story and the question are separated by a new line character.
Teacher: Now, understand the problem? Solve this instance: He was waiting for the pizza to arrive. He loved pizza. He was looking even more forward to it today. He had a lousy day but the pizza would help a lot. He heard a car pull into the driveway and he ran to the door.
Why had He a lousy day?
Student:
````

**Response**

````text
Not Answerable
````

### Example 40 — Tabular output

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Is this product review positive? Title: A Sephardic Splendor Review: This book is a MUST HAVE for anyone wishing to create a table that captures the Jewish cullanary experience of the Mediterranean. Answer:
Options:
a). No
b). Yes
Answer:
````

**Response**

````text
b). Yes, the product review is positive. The title "A Sephardic Splendor" suggests that the book is about Sephardic Jewish cuisine, and the review states that it is a "MUST HAVE" for anyone wishing to create a table that captures the Jewish culinary experience of the Mediterranean. This indicates that the reviewer highly recommends the book and finds it valuable for its content.
````

### Example 41 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Definition: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: In a small bowl mix the apple pie filling, brown sugar and cinnamon; stir in nuts., Spread half the mixture in pie crust. Chill remaining mixture., Pour milk and half and half into small mixing bowl., Add vanilla pie filling mix., Beat with wire whisk until well blended, about one minute., Fold in whipped topping. Spoon over apple mixture in pie crust., Freeze for one hour or chill three hours before serving., Garnish with reserved apple mixture and additional whipped topping, if desired., This pie is good without letting it thaw completely.
Output:
````

**Response**

````text
["apple pie filling", "brown sugar", "cinnamon", "nuts", "pie crust", "milk", "half and half", "vanilla pie filling mix", "whipped topping"]
````

### Example 42 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Definition: In this task you are given a sentence with one coordinating conjunction (for, and, nor, but, or, yet, and so). You must judge whether the order of two coordinated clausal conjoints have been inverted or not. Inversion would result in the sentence sounding unnatural. Label the instances as "Original" or "Inversion" based on your judgment.
Input: It did not mean to let me go , and it had me .
Output:
````

**Response**

````text
Inversion
````

### Example 43 — Tabular output

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Teacher: Now, understand the problem? Solve this instance: Table: ['Party', 'Candidate', 'Votes', '%']. ['Labour', "Martin O'Neill", '16,004', '45.3']. ['SNP', 'Keith Brown', '10,655', '30.2']. ['Conservative', 'Alasdair Campbell', '4,235', '12.0']. ['Liberal Democrat', 'Paul Edie', '3,253', '9.2']. ['Scottish Socialist', 'Pauline Thomson', '751', '2.1']. ['Monster Raving Loony', 'Flash Gordon Approaching', '405', '1.1']. ['Majority', 'Majority', '5,349', '15.2']. ['Turnout', 'Turnout', '35,303', '61.3']. ['Labour hold', 'Labour hold', 'Swing', '+2.3']. Question:what candidates had more then 10% of the votes?
Student:
````

**Response**

````text
Teacher: First, let's break down the task. The task asks you to provide an incorrect answer to the question based on the information in the table. The table has columns for Party, Candidate, Votes, and % (percentage of votes). There are several rows representing different parties and their candidates with their respective vote counts and percentages.

Question: What candidates had more than 10% of the votes?

Guidelines:

1. Identify the column with the percentage of votes (in this case, the '%' column).
2. Scan through the '%' column to find the candidates who have more than 10% of the votes.
3. Intentionally provide an incorrect answer based on the information found.

Now, let's work on the problem:

1. The '%' column shows the percentage of votes for each candidate.
2. The candidates with more than 10% of the votes are:
    - Martin O'Neill (Labour) with 45.3%
    - Keith Brown (SNP) with 30.2%
    - Alasdair Campbell (Conservative) with 12.0%
3. Since the task asks for an incorrect answer, we will not mention these candidates.

Incorrect answer: Paul Edie (Liberal Democrat) and Pauline Thomson (Scottish Socialist) had more than 10% of the votes.
````

### Example 44 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:12 cup butter, 1 cup flour, 2 tablespoons brown sugar, 2 large eggs, beaten, 1 12 cups brown sugar, 12 cup quick-cooking oats, 12 teaspoon baking powder, 14 teaspoon salt, 1 teaspoon vanilla, 12 cup walnuts, chopped
Solution:
````

**Response**

````text
["Butter", "Flour", "Brown sugar", "Eggs", "Quick-cooking oats", "Baking powder", "Salt", "Vanilla", "Walnuts"]
````

### Example 45 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task you are given a tweet. You must judge whether the author of the tweet is sad or not. Label the instances as "Sad" or "Not sad" based on your judgment. You can get help from hashtags and emojis, but you should not judge only based on them, and should pay attention to tweet's text as well.
Q: when you try your best but you don't suceed!!!😞😭😭😰😰😢😢#Sad #alone #tears #b #bored #boredtodeath
A:
````

**Response**

````text
Sad
````

### Example 46 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Classify the given comment into 'Hope Speech' or 'Not Hope Speech'. A hope speech is defined as content that is encouraging, positive or supportive contents and talks about equality, diversity or inclusion

this representing the collapse of the power of evil America.
````

**Response**

````text
Not Hope Speech
````

