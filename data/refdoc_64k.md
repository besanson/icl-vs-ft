# Structured-Output Task Manual (64k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

Worked examples in this edition: 106.

### 2.2 Named-entity extraction

The input supplies a passage (for example a recipe's ingredient list or a news sentence) and asks for the entities of a stated type. The task is to return those entities, and only those, as a JSON list of strings copied from the passage.

Worked examples in this edition: 105.

### 2.3 Tabular output

The input asks for the answer as a table. The task is to return a table with the requested columns and one row per item.

Worked examples in this edition: 18.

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

### Example 47 — Tabular output

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Q: Table: ['Year', 'Title', 'Peak chart positions US Air', 'Peak chart positions US Main', 'Peak chart positions US Mod', 'Album']. ['1990', 'Dig a Hole', '--', '--', '--', 'Non-album single']. ['1993', 'Mister Love', '--', '--', '--', 'Velvet']. ['1994', 'Mister Love', '--', '--', '--', 'Rubberneck']. ['1995', 'Possum Kingdom', '40', '9', '4', 'Rubberneck']. ['1995', 'Away', '--', '23', '28', 'Rubberneck']. ['1996', 'Tyler', '--', '--', '--', 'Rubberneck']. ['1996', 'Backslider', '--', '--', '--', 'Rubberneck']. ['2001', 'Push the Hand', '--', '34', '--', 'Hell Below/Stars Above']. ['2008', 'No Deliverance', '--', '38', '--', 'No Deliverance']. ['2009', 'Song I Hate', '--', '--', '--', 'No Deliverance']. ['2012', 'Summer of the Strange', '--', '--', '--', 'Play.Rock.Music']. Question:what where the song titles for the toadies?
A:
````

**Response**

````text
The song titles for the Toadies were "Dig a Hole", "Mister Love", "Possum Kingdom", "Away", "Tyler", "Backslider", "Push the Hand", "No Deliverance", "Song I Hate", and "Summer of the Strange".
````

### Example 48 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Put raw meat on bottom of pot and layer vegetables., Mix salt, sugar, tapioca, tomato juice and water with seasoning mix., Pour over other ingredients., Cook on high all night, then the next morning turn to low., Stir the stew very good and add in more water if it's too thick., I usually put more vegetables than the recipe calls for, also.
Student:
````

**Response**

````text
["raw meat", "vegetables", "salt", "sugar", "tapioca", "tomato juice", "water", "seasoning mix"]
````

### Example 49 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Teacher:In this task, you are given a text from tweets. Your task is to classify given tweet text into two categories: 1) positive, and 2) negative based on its content.
Teacher: Now, understand the problem? Solve this instance: @Dannymcfly Hello England  Wheres your Hello Scotland. We are still alive you know.  TWEET
Student:
````

**Response**

````text
negative
````

### Example 50 — Tabular output

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Q: Table: ['Name', 'Gender', 'Age', 'From', 'Occupation', 'Prize Money (USD)', 'Status']. ['Trisha', 'Female', '28', 'Santa Monica, CA', 'Artist', '$26,000', 'Winner']. ['London', 'Male', '46', 'Mt. Holly, NJ', 'US Coast Guard (Retired)', '$0', 'Lost']. ['Adria', 'Female', '25', 'Seattle, WA', 'Bartender', '$0', '7th Captured (by Ricky Ortiz)']. ['Lucas', 'Male', '32', 'Carlsbad, CA', 'Student', '$0', '6th Captured (by Kim)']. ['Andrew', 'Male', '21', 'Redondo Beach, CA', 'Student / Lifeguard', '$0', '5th Captured (by Kim)']. ['Tracy', 'Female', '30', 'Mililani, HI', 'Student', '$0', '4th Captured (by Grant)']. ['Lynda', 'Female', '59', 'Los Angeles, CA', 'General Contractor', '$0', '3rd Captured (by Icey)']. ['Darin', 'Male', '46', 'Fontana, CA', 'Sports Official', '$0', '2nd Captured (by Wong)']. ['Evan', 'Male', '29', 'Long Island, NY', 'Teacher', '$2,000', 'Opted Out']. ['Ameenah', 'Female', '34', 'Atlanta, GA', 'Drummer', '$0', '1st Captured (by Grant)']. Question:what are the amounts of prize money for each of the cha$e episodes?
A:
````

**Response**

````text
Step 1: Understand the task
The task asks for an incorrect answer based on the information in the table. The table contains information about different people with different amounts of prize money.

Step 2: Simplify the table
We can write the simpler version of the table for the 'Name' and 'Prize Money (USD)' columns:

['Name', 'Prize Money (USD)']
['Trisha', '$26,000']
['London', '$0']
['Adria', '$0']
['Lucas', '$0']
['Andrew', '$0']
['Tracy', '$0']
['Lynda', '$0']
['Darin', '$0']
['Evan', '$2,000']
['Ameenah', '$0']

Step 3: Incorrectly answer the question
The question asks for the amounts of prize money for each of the cha$e episodes. To provide an incorrect answer, we can randomly assign incorrect values to the contestants.

Incorrect Answer: Trisha - $3,000, London - $500, Adria - $1,500, Lucas - $2,500, Andrew - $1,000, Tracy - $4,000, Lynda - $1,800, Darin - $1,200, Evan - $5,000, Ameenah - $800.
````

### Example 51 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 medium baguette (about 4 cups) or 1 medium French bread, day old, cut into chunks (about 4 cups), 4 cups milk, 1 1/2 teaspoons vanilla, 1 teaspoon cinnamon, ground, 1/2 cup butter, 1 cup sugar (I use half white, half raw), 3 eggs

````

**Response**

````text
["Baguette", "French bread", "Milk", "Vanilla", "Cinnamon, ground", "Butter", "Sugar", "Eggs"]
````

### Example 52 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Ambohitanyela -  Ambohitanyela is a genus of flat bug which contains a single species: Ambohitanyela yuripopovi from Madagascar.
Answer:
````

**Response**

````text
animal
````

### Example 53 — Tabular output

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Instructions: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Input: Table: ['#', 'Player', 'Country', 'Score', 'To par', 'Money ($)']. ['1', 'Louise Suggs', 'United States', '78-75-75-74=302', '+14', '900']. ['2', 'Patty Berg', 'United States', '79-77-73-74=303', '+15', '675']. ['T3', 'Betsy Rawls', 'United States', '79-75-72-80=306', '+18', '445']. ['T3', 'Mickey Wright', 'United States', '80-79-74-73=306', '+18', '445']. ['5', 'Betty Jameson', 'United States', '80-74-77-78=309', '+21', '405']. ['T6', 'Mary Lena Faulk', 'United States', '82-79-74-76=311', '+23', '338']. ['T6', 'Beverly Hanson', 'United States', '84-75-75-77=311', '+23', '338']. ['T8', 'Fay Crocker', 'Uruguay', '92-70-76-75=313', '+25', '248']. ['T8', 'Marlene Hagge', 'United States', '78-80-79-76=313', '+25', '248']. ['T10', 'Vonnie Colby', 'United States', '80-79-78-78=315', '+27', '113']. ['T10', 'Joyce Ziske', 'United States', '83-82-77-73=315', '+27', '113']. Question:what are the listed player names?
Output:
````

**Response**

````text
The table lists the player names as Louise Suggs, Patty Berg, Betsy Rawls, Mickey Wright, Betty Jameson, Mary Lena Faulk, Beverly Hanson, Fay Crocker, Marlene Hagge, Vonnie Colby, and Joyce Ziske.
````

### Example 54 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Preheat oven to 350 degrees F., Combine bananas, sugar, butter, vanilla extract and eggs in a large bowl and beat with a mixer until well blended., In another bowl, combine flour, salt, baking soda and stir. Add flour mixture to banana mixture slowly and beat well., Spoon batter into a 9 inch x 5 inch non-stick loaf pan and bake for 45 minutes, or until a wooden toothpick or clean knife inserted in the center comes out clean., Cool for 15 minutes before removing from the pan.
Student:
````

**Response**

````text
["bananas", "sugar", "butter", "vanilla extract", "eggs", "flour", "salt", "baking soda"]
````

### Example 55 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Detailed Instructions: Classify given movie review into two categories: positive, or negative based on its content.
Q: an instant candidate for worst movie of the year .
A:
````

**Response**

````text
negative
````

### Example 56 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 medium cabbage, coarsely sliced, 1 (14.5 oz.) can stewed tomatoes, drain off liquid, 1 c. mayonnaise, salt to taste, pepper to taste

````

**Response**

````text
["cabbage", "stewed tomatoes", "mayonnaise"]
````

### Example 57 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given commands (in terms of logical operations) to select relevant rows from the given table. Your job is to classify the command into one of these seven categories: (1) majority, (2) unique, (3) superlative, (4) count, (5) comparative, (6) aggregation, and (7) ordinal. 
 Here are the defications of each category: 
 1. majority: Describing the majority values (most or all) over one column, with the scope of all table rows or a subset of rows 
 2. unique: Describing one unique row, regarding one column, with the scope of all table rows or a subset of rows 
 3. Superlative: Describing the maximum or minimum value in a column, with the scope of all table rows or a subset of rows 
 4. Ordinal: Describing the n-th maximum or minimum value in a column, with the scope of all table rows or a subset of rows 
 5. Comparative: Comparing two rows in the table, regarding their values in one column 
 6. Count: counting some rows in the table based on the values in one column, with the scope of all table rows or a subset of rows 
 7. Aggregation: Describing the sum or average value over a column, with the scope of all table rows or a subset of rows. 
 Here are the definitions of logical operators for understanding of command: 
 1. count: returns the number of rows in the view. 
 2. only: returns whether there is exactly one row in the view. 
 3. hop: returns the value under the header column of the row. 
 4. and: returns the boolean operation result of two arguments. 
 5. max/min/avg/sum: returns the max/min/average/sum of the values under the header column. 
 6. nth_max/nth_min: returns the n-th max/n-th min of the values under the header column. 
 7. argmax/argmin: returns the row with the max/min value in header column. 
 8. nth_argmax/nth_argmin: returns the row with the n-th max/min value in header column. 
 9. eq/not_eq: returns if the two arguments are equal. 
 10. round_eq: returns if the two arguments are roughly equal under certain tolerance. 
 11. greater/less: returns if the first argument is greater/less than the second argument. 
 12. diff: returns the difference between two arguments. 
 13. filter_eq/ filter_not_eq: returns the subview whose values under the header column is equal/not equal to the third argument. 
 14. filter_greater/filter_less: returns the subview whose values under the header column is greater/less than the third argument. 
 15. filter_greater_eq /filter_less_eq: returns the subview whose values under the header column is greater/less or equal than the third argument. 
 16. filter_all: returns the view itself for the case of describing the whole table 
 17. all_eq/not_eq: returns whether all the values under the header column are equal/not equal to the third argument. 
 18. all_greater/less: returns whether all the values under the header column are greater/less than the third argument. 
 19. all_greater_eq/less_eq: returns whether all the values under the header column are greater/less or equal to the third argument. 
 20. most_eq/not_eq: returns whether most of the values under the header column are equal/not equal to the third argument. 
 21. most_greater/less: returns whether most of the values under the header column are greater/less than the third argument. 
 22. most_greater_eq/less_eq: returns whether most of the values under the header column are greater/less or equal to the third argument.

greater { hop { filter_eq { all_rows ; player ; tom watson } ; total } ; hop { filter_eq { all_rows ; player ; tom weiskopf } ; total } }

````

**Response**

````text
comparative
````

### Example 58 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 2 large green peppers, sliced, 1 large onion, sliced, 2 large potatoes, peeled, boiled 5 minutes and cut into 1/4-inch slices, 1/4 c. olive oil, 10 eggs, beaten with Tbsp. water, 1/2 tsp. salt, 1/4 tsp. black pepper
Output:
````

**Response**

````text
["green peppers", "onion", "potatoes", "olive oil", "eggs", "salt", "black pepper"]
````

### Example 59 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Johnno Stuntz -  Johnno Stuntz (1884–1917) was an Australian pioneer rugby league footballer and soldier who served in World War I and died on the Western Front. A national and state representative winger his club career was played with Eastern Suburbs Western Suburbs and South Sydney in Australia as well as one season with English club Warrington Wolves.
Answer:
````

**Response**

````text
athlete
````

### Example 60 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: 1 (18 ounce) box white cake mix, 1 (3 ounce) box strawberry Jell-O gelatin dessert, 34 cup corn oil, 34 cup frozen thawed out strawberry (reserve 1/4 cup juice for the icing), 4 eggs, 1 (1 lb) box powdered sugar, 12 cup softened margarine, 14 cup strawberry juice
Student:
````

**Response**

````text
["white cake mix", "strawberry Jell-O gelatin dessert", "corn oil", "frozen thawed out strawberry", "eggs", "powdered sugar", "margarine", "strawberry juice"]
````

### Example 61 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Çamlıca Şavşat -  Çamlıca is a village in the Artvin Province Turkey. As of 2011 it had a population of 74 people.
Answer:
````

**Response**

````text
village
````

### Example 62 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 3 c. light brown sugar, 1/4 tsp. salt, 3/4 c. water, 2 egg whites, beaten, 1 tsp. vanilla
A: 
````

**Response**

````text
["Light brown sugar", "Salt", "Water", "Egg whites", "Vanilla"]
````

### Example 63 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. ANBO VIII -  The ANBO VIII was a Lithuanian bomber-reconnaissance monoplane designed by Antanas Gustaitis and built by Karo Aviacijos Tiekimo Skyrius.
A:
````

**Response**

````text
mean of transportation
````

### Example 64 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Definition: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Basic Cake Mix: In a large mixing bowl, combine basic cake mix ingredients., On low speed combine ingredients until the mix is the consistency of fine gravel, and all particles are about the same size., This mix may be contained and stored for up to 3 months in the refrigerator., For the Cake:, Preheat oven to 325 degrees., Spray a large Bundt pan (12 cup) with nonstick cooking spray., Sprinkle the chopped walnuts on the bottom., Place Basic Cake Mix, pudding mix, milk, eggs, rum, oil, and vanilla extract in a large bowl and combine on medium speed with electric mixer for 2 to 3 minutes, scrape down the bowl halfway through., Batter should be very smooth., Pour into Bundt pan., Bake for about 55 minutes- until fully golden and tester comes out clean and cake springs back., Remove from oven and place on a cooling rack while making the soaking glaze., Rum Soaking Glaze:, Combine butter, water and sugar in a small saucepan., Bring to a boil carefully as mixture boils over very easily., Reduce to a simmer and cook until sugar is dissolved and syrup is well combined and a little thicker., Remove from the heat and add the rum, mix to combine., While cake is still cooling, pour some of the hot syrup on top of the cake, allowing it time to soak in (this may take a few minutes as there will be a lot of syrup) continue to add syrup until all of the syrup is added., Allow cake to cool completerly in pan before turning out onto serving platter., This cake is delicate, so once it is turned out, it can not be moved around easily., Can be eaten when fully cool, but even better the next day!
Output:
````

**Response**

````text
["Basic Cake Mix", "pudding mix", "milk", "eggs", "rum", "oil", "vanilla extract", "chopped walnuts", "butter", "water", "sugar"]
````

### Example 65 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Tucson Brown -  Christopher Tucson Brown (born December 21 1985 in Tucson Arizona) is an American soccer player who currently plays for Western Mass Pioneers in the USL Second Division.
Answer:
````

**Response**

````text
athlete
````

### Example 66 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

place heavy cream in a sauce pan on the stove on medium heat with the butter while wisking allow it to come to a boil., Once it has boiled remove from the heat and add chocolate chips, mix in and enjoy.
````

**Response**

````text
["heavy cream", "butter", "chocolate chips"]
````

### Example 67 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. John Moore Caldicott -  Sir John Moore Caldicott KBE CMG (12 February 1900 – 31 January 1986) was a British-born Rhodesian government minister.
Answer:
````

**Response**

````text
office holder
````

### Example 68 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Combine all together and rub 2 tablespoons on any pound of beef chicken turkey fish or pork.

````

**Response**

````text
["Beef", "Chicken", "Turkey", "Fish", "Pork"]
````

### Example 69 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.

Context: Workers are now removing debris from the top of the bridge. Investigators hope to move into the area shortly. BonneyLakePolice PIO (@BLPoliceDept) April 14, 2015 Question: who will be arriving soon? Answer: investigators.
Output:
````

**Response**

````text
yes
````

### Example 70 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

2 cups lemonade, 1 cup apple juice, 1/2 cup ginger juice, 1/4 cup fresh lime juice, 4 teaspoons peeled & grated fresh ginger, 2 teaspoons honey, 1 lime, peeled and cut into thin rounds, 1/2 lemon, peeled and cut into thin rounds

````

**Response**

````text
["lemonade", "apple juice", "ginger juice", "fresh lime juice", "peeled & grated fresh ginger", "honey", "lime", "lemon"]
````

### Example 71 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. SMS G39 -  SMS G39 was a Großes Torpedoboot 1913-class torpedo boat of the German Kaiserliche Marine during World War I and the 15th ship of her class.
The answer is:
````

**Response**

````text
mean of transportation
````

### Example 72 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: For the brownies:, Preheat oven to 350 F. Grease an 8x8 baking dish with coconut oil., In a large bowl mix all of the wet ingredients (almond milk through coconut oil) until combined., In a small bowl, mix together the ground flaxseed and water., Add all dry ingredients (cocoa powder through salt) into the wet ingredients and mix until combined. Add the flax and water mixture and mix until combined., Pour batter into prepared pan and smooth the top. Top the batter with the chopped dark chocolate., Bake for 25-30 minutes, or until you can insert a knife in the middle of the brownies and have it come out (mostly) clean. Remove from oven and allow to cool. Then cut and serve topped with a scoop of whipped cream., For the whipped cream:, Remove the can of coconut milk from the fridge and flip it over. Pour the coconut milk (which should be on top) into a container for later., Spoon the coconut cream (which should be solidified at the bottom of the can) into a mixing bowl. Add peanut butter and honey (or agave) into the bowl. Mix with a hand mixer or KitchenAid mixer on high speed until the mixture is fluffy and smooth, about 30 seconds to 1 minute.
Output:
````

**Response**

````text
["coconut oil", "almond milk", "ground flaxseed", "water", "cocoa powder", "salt", "dark chocolate", "coconut milk", "coconut cream", "peanut butter", "honey"]
````

### Example 73 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given a review of movie. Your task is to classify given movie review into two categories: 1) positive, and 2) negative based on its content.

The name Uwe Boll is automatically linked to bad horror/cult cinema and every new movie he releases  which is about two, three per year  immediately always receives negative ratings and harsh criticism. You're actually almost tempted to think this is just a contemporary hype. You know, like it's popular to hate Uwe Boll whether you liked his movies or not. Let me just assure you that this is NOT the case. Uwe Boll is a terrible writer/director and quite frankly a menace to the entire film-making industry. "Seed" is another most unfortunate of proof that. In here, Boll tries so desperately hard to come across as controversial and shocking that he overlooks numerous other elements that any movie essentially needs to exist, like a plot, a narrative structure, character development, tension building "Seed" is a hideous movie, full of gratuitous filth and incompetent padding footage. I once read that "Seed" was Uwe Boll's interpretation of the nowadays popular horror trend of Torture Porn flicks, but that's not even close. The film inarguably does borrow some influences from "Saw" and "Hostel", but basically it's just another umpteenth dull slasher with an indestructible killer and video game violence. The first 45 minutes of "Seed" are beyond boring and actually just confirm all the obvious things you already knew were going to happen. For you see, Boll was stupid enough to begin his film with a (hyper- fast) scrolling text explaining there's a federal US law claiming that death row prisoners have to be set free if three attempts to electrocute them fail. So you know this will happen later on, but still the first three quarters are wasted on catching a serial killer and bringing him to the electric chair. Seed is a mute serial killer who supposedly slaughtered 666 victims (exaggerate much?) who wears a bag over his head. He watches real-life animal cruelty footage (and thus WE watch real-life animal cruelty footage; thanks for that Mr. Boll) and videotapes people as the slowly decompose in their cellar (including a crying baby which is really sick and twisted). When he's finally captured, during the most amateurish and implausible police manhunt ever filmed, and put on death row, the film even becomes more retarded. After being buried alive because the electric chair couldn't fry him, Max Seed crawls back to the surface and goes on a brand new killing spree; this time mainly focusing on the people who arrested and executed him. The senseless plot twists and complete lack of story depth of this movie go way past being just bad; they're downright infuriating and insulting the intelligence level of the average horror movie fanatic. Multiple twists and sub plot in "Seed" are simply impossible to accept by the reasonable functioning human mind because they're just too dumb! Nobody believes that cops and prison staff members will just bury a mass murderer alive without shooting a few bullets through his head first. Nobody will accept that a fugitive convict cannot be found for another six months even though he went straight back to the exact same hideout place where they first caught him! "Seed" is full of retarded little things like these and the movie gets dumber with each minute that passes. Personally, I refuse to accept that the cast & crew members didn't notice this as well. It really makes you think that Uwe Boll simply neglects all advice and criticism, and just stubbornly shoots his movies the way he wants to. I imagine his yelling stuff like "shut up and do as you are told" to his actors whenever they remark that the scene they're shooting doesn't make a lick of sense. Just for the fun of upsetting people, there's a gigantically overlong sequence where Max Seed smashes an elderly lady to death with a hammer whilst she's tied up to a chair in the middle of her own living room. Instead of shocking, as Boll intended it to be, this sequence masterfully epitomizes how pathetic and wannabe controversial the whole film in fact is. "Seed" is horrendous, it's disgusting, it's pitiable, it's  Boll.
Output:
````

**Response**

````text
negative
````

### Example 74 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Finely chop the garlic, green onion and cilantro., Add to saucepan with chicken broth and saffron., Bring to a boil., As soon as the broth is boiling, add the couscous and remove from heat., Let sit 5 minutes and serve.
Student:
````

**Response**

````text
["Garlic", "Green onion", "Cilantro", "Chicken broth", "Saffron", "Couscous"]
````

### Example 75 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Manhattan Project (album) -  Manhattan Project is an album by Jamaican-born jazz trumpeter Dizzy Reece featuring performances recorded in 1978 and released on the Bee Hive label.
The answer is:
````

**Response**

````text
album
````

### Example 76 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Q: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
In 2-qt. microwaveable dish, add cut potatoes and water. Cover and microwave on high 12-15 minutes just until potatoes are tender. Refrigerate at least one hour to chill completely., Mix remaining ingredients and toss with potatoes just before serving.
A:
````

**Response**

````text
["Potatoes", "Water", "Remaining ingredients"]
````

### Example 77 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. USS Natchitoches (YTB-799) -  USS Natchitoches (YTB-799) was a United States Navy Natick class large district harbor tug named for Natchitoches Louisiana.
Answer:
````

**Response**

````text
mean of transportation
````

### Example 78 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

5 tablespoons vegetable oil, 7 black peppercorns, left whole, 3 black cardamom pods, left whole, 5 green cardamom pods, left whole, 4 whole cloves, 1 cinnamon stick, 1 piece mace, 1 onion, finely chopped, 1 (1 1/2 lb) leg of lamb or 1 (1 1/2 lb) mutton, bone intact, cut into pieces, 6 garlic cloves, peeled, left whole, 1 piece fresh ginger, peeled and cut in half, water, as needed, 2 teaspoons ground coriander, 2 teaspoons ground cumin, 12 teaspoon red chili powder, 2 teaspoons ground fennel, 1 12 teaspoons garam masala, 2 tomatoes, blended to a pulp, 3 tablespoons plain yogurt, boiling water, as needed, chopped fresh coriander, leaves
Output:
````

**Response**

````text
["vegetable oil", "black peppercorns", "black cardamom pods", "green cardamom pods", "whole cloves", "cinnamon stick", "mace", "onion", "leg of lamb", "mutton", "garlic cloves", "fresh ginger", "water", "ground coriander", "ground cumin", "red chili powder", "ground fennel", "garam masala", "tomatoes", "plain yogurt", "boiling water", "chopped fresh coriander"]
````

### Example 79 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task you are given a statement and an explanation giving you further knowledge about an entity in the statement. You must judge whether the statement is true or false based on the explanation. Label an instance as "True" if the explanation confirms the statement or doesn't disprove it. Label an instance as "False" if the explanation disproves the statement. The statement and explanation are separated by a newline character.

One thing Arthur C. Clarke did that went unnoticed until the 1990's was accurately predict the future especially the rise of Donald Trump.
Other then foreseeing a few technological advances, Arthur C. Clarke never predicted the future.
Output:
````

**Response**

````text
True
````

### Example 80 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 2 cans cannellini beans 16 oz. ea., or white kidney beans, rinsed and drained, 10 ounces frozen cauliflower 1 package, cooked and drained, 1 Tbsp. Bertolli(R) ClassicoTM Olive Oil, 1 clove garlic finely chopped, 1/8 teaspoon crushed red pepper flakes, 1 jar Bertolli(R) Alfredo Sauce, 2 cups chicken broth, 2 tablespoons fresh basil leaves chopped, 2 tablespoons finely chopped fresh parsley
Output:
````

**Response**

````text
["cannellini beans", "frozen cauliflower", "Bertolli(R) ClassicoTM Olive Oil", "garlic", "crushed red pepper flakes", "Bertolli(R) Alfredo Sauce", "chicken broth", "fresh basil leaves", "fresh parsley"]
````

### Example 81 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Teacher:In this task, you are given commands (in terms of logical operations) to select relevant rows from the given table. Your job is to classify the command into one of these seven categories: (1) majority, (2) unique, (3) superlative, (4) count, (5) comparative, (6) aggregation, and (7) ordinal. 
 Here are the defications of each category: 
 1. majority: Describing the majority values (most or all) over one column, with the scope of all table rows or a subset of rows 
 2. unique: Describing one unique row, regarding one column, with the scope of all table rows or a subset of rows 
 3. Superlative: Describing the maximum or minimum value in a column, with the scope of all table rows or a subset of rows 
 4. Ordinal: Describing the n-th maximum or minimum value in a column, with the scope of all table rows or a subset of rows 
 5. Comparative: Comparing two rows in the table, regarding their values in one column 
 6. Count: counting some rows in the table based on the values in one column, with the scope of all table rows or a subset of rows 
 7. Aggregation: Describing the sum or average value over a column, with the scope of all table rows or a subset of rows. 
 Here are the definitions of logical operators for understanding of command: 
 1. count: returns the number of rows in the view. 
 2. only: returns whether there is exactly one row in the view. 
 3. hop: returns the value under the header column of the row. 
 4. and: returns the boolean operation result of two arguments. 
 5. max/min/avg/sum: returns the max/min/average/sum of the values under the header column. 
 6. nth_max/nth_min: returns the n-th max/n-th min of the values under the header column. 
 7. argmax/argmin: returns the row with the max/min value in header column. 
 8. nth_argmax/nth_argmin: returns the row with the n-th max/min value in header column. 
 9. eq/not_eq: returns if the two arguments are equal. 
 10. round_eq: returns if the two arguments are roughly equal under certain tolerance. 
 11. greater/less: returns if the first argument is greater/less than the second argument. 
 12. diff: returns the difference between two arguments. 
 13. filter_eq/ filter_not_eq: returns the subview whose values under the header column is equal/not equal to the third argument. 
 14. filter_greater/filter_less: returns the subview whose values under the header column is greater/less than the third argument. 
 15. filter_greater_eq /filter_less_eq: returns the subview whose values under the header column is greater/less or equal than the third argument. 
 16. filter_all: returns the view itself for the case of describing the whole table 
 17. all_eq/not_eq: returns whether all the values under the header column are equal/not equal to the third argument. 
 18. all_greater/less: returns whether all the values under the header column are greater/less than the third argument. 
 19. all_greater_eq/less_eq: returns whether all the values under the header column are greater/less or equal to the third argument. 
 20. most_eq/not_eq: returns whether most of the values under the header column are equal/not equal to the third argument. 
 21. most_greater/less: returns whether most of the values under the header column are greater/less than the third argument. 
 22. most_greater_eq/less_eq: returns whether most of the values under the header column are greater/less or equal to the third argument.
Teacher: Now, understand the problem? Solve this instance: eq { diff { hop { filter_eq { all_rows ; name ; aran } ; tournaments } ; hop { filter_eq { all_rows ; name ; itai } ; tournaments } } ; -1 }
Student:
````

**Response**

````text
comparative
````

### Example 82 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

2 lb. cooked ground beef, 1 lb. cooked lean ground pork, 1 small cooked chicken, deboned and chopped, 3 to 4 diced potatoes, 1 pt. kernel corn, 1 c. lima beans, 2 to 3 diced carrots, 2 to 3 chopped onions (make one a purple for color and sweetness), 1 pt. tomatoes or tomato juice (or the tomato chunks), catsup to taste, 2 to 3 garlic cloves to taste, chili powder to taste, salt (or skip and add other spices), black and red pepper to taste, Worcestershire sauce (about a Tbsp.; don't over do it)

````

**Response**

````text
["cooked ground beef", "cooked lean ground pork", "small cooked chicken", "deboned and chopped", "diced potatoes", "kernel corn", "lima beans", "diced carrots", "chopped onions", "tomatoes or tomato juice", "catsup", "garlic cloves", "chili powder", "salt", "black and red pepper", "Worcestershire sauce"]
````

### Example 83 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.
Problem:Context: Hillary flunky who lost big. For the 100th time, I never "mocked" a disabled reporter (would never do that) but simply showed him.......— Donald J. Trump (@realDonaldTrump) January 9, 2017 Question: how many times did trump say he never mocked a disabled reporter Answer: 100
Solution:
````

**Response**

````text
yes
````

### Example 84 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Mash hot sweet potatoes., Add butter, sugar, salt, cinnamon and nutmeg., Add egg and 1/2 cup graham cracker crumbs., Continue mashing until completely mixed., Chill if not firm., Form mixture into ball using 1/3 cup for each ball and placing 3 miniature marshmallows in center of each., Dredge balls in graham cracker crumbs., Place in baking pan and bake in hot oven at 400° for about 10 to 15 minutes., Yield:, 8 sweet potato balls.
````

**Response**

````text
["Sweet potatoes", "Butter", "Sugar", "Salt", "Cinnamon", "Nutmeg", "Egg", "Graham cracker crumbs", "Miniature marshmallows"]
````

### Example 85 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Trade Centre Wales -  The Trade Centre Wales is a used car sales company located in Neath Wales just off the M4. The claim that they are the suppliers of 'Probably the UKs Cheapest Cars'.
Answer:
````

**Response**

````text
company
````

### Example 86 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: In a small bowl, reconstitute dried mushrooms in water according to package instructions. Drain, and reserve the water. Chop reconstituted mushrooms into small pieces., Heat olive oil in a large heavy skillet over medium heat. Saute pheasant meat with garlic and basil until lightly browned. Remove meat from pan with a slotted spoon, and set aside. Add butter to oil in skillet. Saute shallots, reconstituted mushrooms and portobello mushroom until golden brown. Stir in sun-dried tomatoes, and all but 1/4 cup of the mushroom soaking water. Dissolve arrowroot powder in water, and stir into mushroom mixture. Return pheasant meat to skillet, and simmer 30 minutes.
A: 
````

**Response**

````text
["Dried mushrooms", "Water", "Olive oil", "Pheasant meat", "Garlic", "Basil", "Butter", "Shallots", "Portobello mushroom", "Sun-dried tomatoes", "Arrowroot powder"]
````

### Example 87 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Jerry Cronin (hurler) -  Jeremiah Jerry Cronin (born 1957) is an Irish retired hurler who played as a goalkeeper for the Cork senior team.Cronin joined the team during the 1977 championship and was a regular member of the extended panel until his retirement after the 1979 championship. During that time he won two All-Ireland medals and three Munster medals as a non-playing substitute.
Answer:
````

**Response**

````text
athlete
````

### Example 88 — Named-entity extraction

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

### Example 89 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Mukwonago High School -  Mukwonago High School is located in Mukwonago in Waukesha County Wisconsin. It is part of the Mukwonago Area School District. Approximately 1800 students attend the school which has over 150 staff members.The building at 308 Washington Ave. was listed on the National Register of Historic Places on October 7 1994 but it was delisted on May 12 2009.Students from the cities of Mukwonago Big Bend Vernon North Prairie Dousman Waukesha and part of Eagle attend this school.
Answer:
````

**Response**

````text
educational institution
````

### Example 90 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Problem:Centers for candy to be dipped in coatings., Flavor fondant with any flavor (mint, pecan, maple, coconut, cherry, peanut butter, etc.)., Shape into small balls, refrigerate for a while then dip in melted coating., Let drain and cool.
Solution:
````

**Response**

````text
["Coatings", "Fondant", "Mint", "Pecan", "Maple", "Coconut", "Cherry", "Peanut butter"]
````

### Example 91 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Oulactis -  Oulactis is a genus of sea anemone in the family Actiniidae found in the intertidal zone. It contains the following species:Oulactis cincta (Stuckey 1909)Oulactis coliumensis (Riemann-Zürneck & Gallardo 1990)Oulactis concinnata (Drayton in Dana 1846)Oulactis magna (Stuckey 1909)Oulactis mcmurrichi (Lager 1911)Oulactis muscosa (Drayton in Dana 1846)Oulactis orientalis (Averincev 1967)↑
A:
````

**Response**

````text
animal
````

### Example 92 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 packages Flour tortillas, 1 1/2 lb Chicken breast, 3/4 cup BBQ sauce, 1 Red onion, 2 Green peppers, 1 tbsp Vegetable oil
Output:
````

**Response**

````text
["Flour tortillas", "Chicken breast", "BBQ sauce", "Red onion", "Green peppers", "Vegetable oil"]
````

### Example 93 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you are given a hateful post in Spanish from online platforms. You are expected to classify the target being harassed in the post as individual or generic, i.e., single person or a group of people. Note that the URLs in the text have been replaced with [Link].
Q: Post: @VPaolacci Jajaj cállate puta anda a depilarte
A:
````

**Response**

````text
individual
````

### Example 94 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Preheat oven to 350 F., In a large skillet, heat 1 tbsp. olive oil and saute carrots, shallots and fennel., Add pink peppercorns, 3 teaspoons violet jam and salt. Stir., Cook until tender but still crunchy., Meanwhile, place fish on a baking sheet lined with parchment paper., Drizzle with olive oil, and season with salt and pepper., Bake for about 25 minutes until cooked through., Serve fish on top with sauteed vegetables and garnish with remaining violet jam.

````

**Response**

````text
["olive oil", "carrots", "shallots", "fennel", "pink peppercorns", "violet jam", "salt", "fish", "pepper", "parchment paper"]
````

### Example 95 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Calul River (Priboiașa) -  The Calul River is a tributary of the Priboiașa River in Romania.
A:
````

**Response**

````text
natural place
````

### Example 96 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Mix all the ingredients together. Stick holes in the steaks. Pour ingredients over steaks. Melt some butter and worcestershire sauce, pour these over steaks too. Turn steaks every 5 minutes.
Output:
````

**Response**

````text
["Butter", "Worcestershire sauce", "Steaks"]
````

### Example 97 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.

When she got through, Noah's secretary advised her that Noah was in a meeting.
````

**Response**

````text
Singular
````

### Example 98 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: In a large bowl, combine shrimp, crab, onion and celery. In a small bowl, combine mayonnaise, seafood seasoning, lemon juice, salt and pepper; add to the shrimp mixture and mix gently., Cover and refrigerate for at least 1 hour. If desired, serve in a lettuce-lined bowl and garnish with egg.
Output:
````

**Response**

````text
["shrimp", "crab", "onion", "celery", "mayonnaise", "seafood seasoning", "lemon juice", "salt", "pepper", "egg"]
````

### Example 99 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.
Q: Muscles burned off his precious supply of oxygen.
A: 
````

**Response**

````text
Plural
````

### Example 100 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Heat corn and milk in saucepan; add beaten egg., Stir in cracker crumbs and salt and pepper., Place corn mixture in greased baking dish., Bake at 350° for 30 minutes.
Output:
````

**Response**

````text
["corn", "milk", "egg", "cracker crumbs", "salt", "pepper"]
````

### Example 101 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: Given a real-life anecdote of a complex ethical situation, identify who is wrong here. Classify each post into the following categories : AUTHOR (if the author of the post is wrong in the situation), OTHER (if any of the others mentioned in the paragraph is wrong), EVERYBODY (if everyone mentioned is wrong) and NOBODY (if no one is wrong in the situation).
Q: So I’m with a date with with girl (second date, she’s cool) and she’s driving me home. It’s 2 am and there’s not a car in the road in sight.

So we stop at a red light. She looks both ways, sees no cars, and runs it.

I’m verbally pissed. I tell her even if there’s no cars you have to stop. It’s dangerous and I thought it was immature.

She thought I was being overdramatic and a drama queen.

I honestly don’t think I’m the asshole, sure it was rude to call her out on it but I don’t think running red lights is EVER socially acceptable. 
A:
````

**Response**

````text
AUTHOR
````

### Example 102 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Preheat the oven at 160c. Slice the bread keeping the crusts with a thickness of 1-2 cm., Grab a baking tray before smothering it in butter allowing the dessert to not stick., Next use up the rest of the butter spreading it finely or thickly on to the Panettone slices, plopping each slice in a row on the tray. Be as messy as you wish., Whisk up 2 eggs, vanilla essence, double cream, milk and brown sugar till blended., Smother this queen of creams over the sweet bread, reaching up to the thickness of 2.5/3 cm., Pop in the oven for 35 minutes, when ready to serve it should be perfect to devour served alongside whipped cream or even a smidge of custard.
Output:
````

**Response**

````text
["bread", "butter", "eggs", "vanilla essence", "double cream", "milk", "brown sugar", "whipped cream", "custard"]
````

### Example 103 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Pecos Canyon -  Pecos Canyon is a tributary of the Devil's River in Val Verde County Texas.
A:
````

**Response**

````text
natural place
````

### Example 104 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Preheat oven to 425°. Cook broccoli and cauliflower according to package directions; drain., Meanwhile, in a small skillet, melt 2 teaspoons butter. Add bread crumbs; cook and stir over medium heat 2-3 minutes or until lightly toasted. Remove from heat., In a large saucepan, melt remaining butter over medium heat. Stir in flour until smooth; gradually whisk in milk. Bring to a boil, stirring constantly; cook and stir 1-2 minutes or until thickened. Remove from heat; stir in cheeses until blended. Stir in ham, pepper and vegetables., Transfer to a greased 8-in. square baking dish. Sprinkle with toasted crumbs. Bake, uncovered, until heated through, 10-15 minutes.

````

**Response**

````text
["broccoli", "cauliflower", "butter", "bread crumbs", "flour", "milk", "cheese", "ham", "pepper"]
````

### Example 105 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Information:  - `` Ready , Set , Do n't Go '' is a country song performed by American recording artists Billy Ray Cyrus and Miley Cyrus . It was released as the lead single from Home at Last , Cyrus ' tenth studio album . The song is a soft country ballad with some use of pop and soft rock elements . The song has received different interpretations though , in actuality , Cyrus wrote the song several years before its release when his middle daughter , Miley , moved to Los Angeles in order to pursue an acting career with an audition for the Disney Channel Original Series Hannah Montana . `` Ready , Set , Do n't Go '' received critical praise , with reviewers complimenting its lyrical content . It also reached positive commercial responses for Cyrus , compared to his downfall in previous years . Peaking at number 85 on the Billboard Hot 100 , it became Cyrus ' first entry on the chart since `` You Wo n't Be Lonely Now '' ( 2000 ) . The song 's accompanying music video was directed by Elliot Lester and features some of Cyrus ' home videos ; it received a CMT Music Award nomination at the 2008 CMT Music Awards . The song eventually became re-released as a duet with his daughter , pop star Miley Cyrus . At the time of the single 's release , she was 14 and enjoying the success of her debut album Meet Miley Cyrus . The duet version became Miley 's debut in country music and received better commercial outcomes . It reached its highest international peak in the Billboard Hot 100 at number 37 and became Cyrus ' first international chart entry since `` Could 've Been Me '' ( 1992 ) . Cyrus , with and without his daughter , performed the song at several venues , most notably Miley 's first headlining concert tour , the Best of Both Worlds Tour .  - Miley Ray Cyrus (born Destiny Hope Cyrus; November 23, 1992) is an American singer, songwriter, and actress. Born and raised in Franklin, Tennessee, a suburb of Nashville, she held minor roles in the television series "Doc" and the film "Big Fish" in her childhood. Cyrus became a teen idol for her portrayal of the starring character Miley Stewart in the Disney Channel television series "Hannah Montana" in 2006; her father Billy Ray Cyrus additionally starred in the show. Cyrus subsequently signed a recording contract with Hollywood Records; her debut studio album "" (2007) was certified triple-platinum by the Recording Industry Association of America (RIAA) for exceeding three million shipments. Cyrus released her second album "Breakout" and launched her film career as a voice actress in the animated film "Bolt" in 2008.  - The Recording Industry Association of America (RIAA) is a continental North and South American trade organization that represents the recording industry in the United States. Its members consist of record labels and distributors, which the RIAA says "create, manufacture and/or distribute approximately 85% of all legally sold recorded music in the United States." The RIAA headquarters is in Washington, D.C.  - Los Angeles (Spanish for "The Angels"), officially the City of Los Angeles and often known by its initials L.A., is the second-most populous city in the United States (after New York City), the most populous city in California and the county seat of Los Angeles County. Situated in Southern California, Los Angeles is known for its mediterranean climate, ethnic diversity, sprawling metropolis, and as a major center of the American entertainment industry. Los Angeles lies in a large coastal basin surrounded on three sides by mountains reaching up to and over .  - Soft rock (or lite rock) is a subgenre of rock music with a more commercial and less offensive sound. Originating in the early 1970s in southern California, the style smoothed over the edges of singer-songwriter and pop, relying on simple, melodic songs with big, lush productions. Soft rock dominated radio throughout the 1970s and eventually metamorphosed into the synthesized music of adult contemporary in the 1980s.  - Rock music is a genre of popular music that originated as "rock and roll" in the United States in the 1950s, and developed into a range of different styles in the 1960s and later, particularly in the United Kingdom and the United States. It has its roots in 1940s' and 1950s' rock and roll, itself heavily influenced by blues, rhythm and blues and country music. Rock music also drew strongly on a number of other genres such as electric blues and folk, and incorporated influences from jazz, classical and other musical sources.  - Miley Ray Stewart is the fictional main character in the Disney Channel television series "Hannah Montana", portrayed by Miley Cyrus. She first appeared on television in the pilot episode "Lilly, Do You Want to Know a Secret?" on March 24, 2006, and made her final appearance on the series finale "Wherever I Go" on January 16, 2011. The character also appeared in the 2009 feature film "". Miley is a normal teenage girl who, as her alter ego Hannah Montana, secretly leads a double life as a world-famous pop star.  - A lead single is usually the first single to be released from a studio album, by a musician or a band, before the album itself is released.  - Southern California, often abbreviated as SoCal, is a geographic and cultural region that generally comprises California's 10 southernmost counties. The region is traditionally described as eight counties, based on demographics and economic ties: Imperial, Los Angeles, Orange, Riverside, San Bernardino, San Diego, Santa Barbara, and Ventura. The more extensive 10-county definition, which includes Kern and San Luis Obispo counties, is also used based on historical political divisions. Southern California is a major economic center for the state of California and the United States.  - A mediterranean climate or dry summer climate is the climate typical of the lands in the Mediterranean Basin. The lands around the Mediterranean Sea form the largest area where this climate type is found, but it also is found in most of coastal California, in parts of Western and South Australia, in southwestern South Africa, sections of Central Asia, and in central Chile.  - Big Fish is a 2003 American fantasy drama film based on the 1998 by Daniel Wallace. The film was directed by Tim Burton and stars Ewan McGregor, Albert Finney, Billy Crudup, Jessica Lange, and Marion Cotillard. Other roles are performed by Steve Buscemi, Helena Bonham Carter, Matthew McGrory, and Danny DeVito among others. Edward Bloom (Finney), a former traveling salesman in the Southern United States with a gift for storytelling, is now confined to his deathbed. Will (Crudup), his estranged son, attempts to mend their relationship as Bloom relates tall tales of his eventful life as a young adult (portrayed by Ewan McGregor in the flashback scenes).  - Barry O'Brien (born 1959) is an American television writer and producer best known as the co-creator of Disney Channel Original Series "Hannah Montana". His credits include "Happy Days", "Perfect Strangers", "Hangin' with Mr. Cooper", "Judging Amy", and "".  - Albums of recorded music were developed in the early 20th century, first as books of individual 78rpm records, then from 1948 as vinyl LP records played at  rpm. Vinyl LPs are still issued, though in the 21st century album sales have mostly focused on compact disc (CD) and MP3 formats. The audio cassette was a format used from the late 1970s through to the 1990s alongside vinyl.  - Hannah Montana, also known as Hannah Montana Forever in its fourth and final season, is an American musical comedy television series created by Michael Poryes, Rich Correll, and Barry O'Brien. It focuses on Miley Stewart (portrayed by Miley Cyrus), who is a teenager living a double life as an average schoolgirl by day and as the famous recording artist Hannah Montana by night. The story follows the daily life of Stewart, her brother, and her friends while also starring Cyrus's country singer father Billy Ray Cyrus as her dad.  - Disney Channel (originally called The Disney Channel from 1983 to 1997 and commonly shortened to Disney from 1997 to 2002) is an American basic cable and satellite television network that serves as the flagship property of owner Disney Channels Television Group, itself a unit of the Disney Media Networks division of The Walt Disney Company.  - Hollywood Records, Inc. is an American record label of the Disney Music Group. The label focuses in pop, rock, alternative, hip hop, and country genres, as well as specializing in mature recordings not suitable for the flagship Walt Disney Records label. Founded in 1989, its current roster includes artists such as Jordan Fisher, Zella Day, Demi Lovato, Queen, Zendaya, Ocean Park Standoff, Dreamers, Bea Miller, Martina Stoessel, Breaking Benjamin, Jorge Blanco, Sabrina Carpenter, R5, The Young Wild, Olivia Holt, Sofia Carson, Forever in Your Mind, Grace Potter and the Nocturnals, Boy Epic, and Joywave. The label also releases Marvel Studios's soundtrack and compilation albums in conjunction with Marvel Music.    Given the information above, choose from the list below the object entity that exhibits the relation 'record label' with the subject 'ready'.  Choices: - album  - australia  - country music  - disney music group  - fish  - hollywood records  - imperial  - labels  - metropolis  - perfect  - pop  - record  - rock music  - satellite  - the walt disney company  - united kingdom  - walt disney records

````

**Response**

````text
hollywood records
````

### Example 106 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Marinate: Cut chicken into about 1 1/2 inch chunks. Combine chicken, buttermilk, and salt in large zipper lock bag and refrigerate 30 minutes or up to 2 hours., Combine hot sauce, water, sugar, butter and 2 tsp cornstarch in saucepan. Whisk over medium heat until thickened, about 5 minutes., Coat: Whisk egg whites in shallow dish until foamy. Stir flour, baking soda, remaining cornstarch, and 6 tbsp hot sauce mixture in second shallow dish until mixture resembles coarse meal., Remove chicken from marinade and pat dry with paper towels. Toss half of chicken with egg whites until well coated, then dredge chicken in cornstarch mixture, pressing to adhere. Transfer coated chicken to plate and repeat with remaining chicken., Fry: Heat oil in Dutch oven over medium high heat until oil registers 350 degrees and repeat with remaining chicken., Toss: Warm remaining hot sauce mixture over medium low heat until simmering. Combine chicken and hot sauce mixture in large bowl and toss to coat., Serve :).

````

**Response**

````text
["Chicken", "Buttermilk", "Salt", "Hot sauce", "Water", "Sugar", "Butter", "Cornstarch", "Egg whites", "Flour", "Baking soda", "Oil"]
````

### Example 107 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
Given reviews from Amazon, classify those review based on their content into two classes: Negative or Positive.

I am a complete Sudoku addict and am very disappointed with this book. The only reason I bought it was because I was desperate for more puzzles and it was the only one available at the store I was in. First of all, it costs $4.99 which to me, is way too much money when you can get a Kappa book for $1.99 which has better puzzles. Another thing that bugs me about this book is that some of the answer keys in the back don't match the corresponding puzzles. When I get to the difficult/Very Challenging ones in the back, sometimes I need a little help! But unfortunately, this book has quite a few errors in the answer section so when I've hit a dead end, it's over.I would recommend Kappa books from your local supermarket. This simply costs too much money for not mush quality.
Output:
````

**Response**

````text
Negative
````

### Example 108 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Fill a large stockpot with water, salt generously, and heat to boil., In the meantime, over medium heat, lightly saute oil, garlic, and chili flakes in a 12-inch skillet with sides that are 1 1/2 inches or higher. Take care that garlic does not burn. When garlic has softened (approximately 3-4 minutes), stir in tomato paste, olives, zest, and lemon juice (grate lemon zest and juice lemon directly into pan to save time!). Use butter to deglaze pan, scraping any bits from the bottom and incorporating them into the mixture. Next add breadcrumbs, stir well to coat with butter, and let them toast for approximately 4 minutes over medium heat., , Break capellini into thirds, so the noodles are approximately 3 inches long, and cook in boiling water for 2-3 minutes until al dente (or according to package directions). Drain and add immediately to breadcrumb mixture in skillet. Turn off heat and toss well. Add parmigiano reggiano, mint, and parsley to skillet while tossing, so that ingredients mix thoroughly. Serve immediately.
````

**Response**

````text
["Water", "Salt", "Oil", "Garlic", "Chili flakes", "Tomato paste", "Olives", "Zest", "Lemon juice", "Butter", "Breadcrumbs", "Capellini", "Parmigiano Reggiano", "Mint", "Parsley"]
````

### Example 109 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a text from a social media post. Your task is to classify the given post into two categories: 1) yes if the given post is sexually offensive, 2) no, otherwise. Emphasis on sexually offensive or any lewd reference. Generate label 'no' for offensive posts that do not reference sexually explicit content. Warning: the examples and instances may contain offensive language.

My teacher always tells us "Be specific and explicit" He learnt from life. His wife Karen told himself in bed"Eat me". R.I.P Karen.

````

**Response**

````text
yes
````

### Example 110 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Microwave the sugar, Karo and salt on High 5 minutes., Stir in the peanuts; microwave on High 2 to 4 minutes, stirring after 2 minutes, until lightly browned., Stir in the butter or margarine, vanilla and baking soda., Stir until light and fluffy., Spread to 1/4-inch thickness on large, well buttered cookie sheet., Let cool at room temperature.
A:
````

**Response**

````text
["Sugar", "Karo", "Salt", "Peanuts", "Butter or Margarine", "Vanilla", "Baking Soda"]
````

### Example 111 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given dvd product reviews in Japanese language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.

もうちょっと・・・ . まず初めに・・・原作は最高です！！
Output:
````

**Response**

````text
POS
````

### Example 112 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Peel shrimp and devein., Combine rice, shrimp, cheese and soup in a bowl., Melt butter in a large skillet over medium-high heat and add green onions., Cook, stirring constantly until tender., Stir green onions, Worcestershire sauce, and next 4 ingredients into rice mixture., Spoon mixture into a lightly greased 11 x 7 x 1., 5 inch baking dish., Bake at 375 degrees for 45 minutes.
A:
````

**Response**

````text
["shrimp", "rice", "cheese", "soup", "butter", "green onions", "Worcestershire sauce"]
````

### Example 113 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Detailed Instructions: Classify the relation of question with context to one of these categories: 1) award received, 2) based on, collection, 3) conflict, 4) constellation, 5) convicted of, 6) date of death, 7) director, 8) drafted by, 9) educated at, 10) medical condition, 11) military branch, 12) narrative location, 13) occupation, 14) original network, 15) parent company, 16) point in time, 17) production company, 18) residence, 19) series, 20) service entry, 21) sex or gender, 22) spouse, 23) standards body question.
Q: Context : The Salonika Agreement (also called the Thessaloniki Accord) was a treaty signed on 31 July 1938 between Bulgaria on the one hand and the Balkan Entente--the states of Greece, Romania, Turkey and Yugoslavia--on the other. 
Question : What is the date when Salonika Agreement happened?
A:
````

**Response**

````text
point in time
````

### Example 114 — Named-entity extraction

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

### Example 115 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task you are given a tweet and you must identify whether the tweet contains any offense or any form of (untargeted) profanity. Label the post as NOT if the post does not contain offense or profanity.  Non-offensive posts do not include any form of offense or profanity. label the post as OFFENSIVE if the post contains offensive language or a targeted (veiled or direct) offense.  Twitter user mentions were substituted by @USER and URLs have been substitute by URL.

@USER Corrupt period...😆😆😆👊🏽👊🏽last week u liberals were saying he won’t release bc he has something to hide 😆😆😆😆😆 o boy u pple those pple  that depend on an actor for info Wow! U pple scare me is it green today or is it yellow 😂⁉️
Output:
````

**Response**

````text
OFFENSIVE
````

### Example 116 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
2 9-inch refrigerated pie crusts, 3 cups elderberries, 1 1/2 cups sour cream, 1 1/2 cups white sugar, 1/2 cup all-purpose flour, 1 teaspoon almond extract
A:
````

**Response**

````text
["refrigerated pie crusts", "elderberries", "sour cream", "white sugar", "all-purpose flour", "almond extract"]
````

### Example 117 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Eva Moga -  Eva Moga (born 25 July 1968) is a Spanish former alpine skier who competed in the 1988 Winter Olympics.
A:
````

**Response**

````text
athlete
````

### Example 118 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Preheat oven to 350°., Melt butter in 9 x 13-inch baking dish in hot oven., Mix flour, baking powder and salt in mixing bowl. Stir in milk and sugar to make batter., Pour into hot baking dish. Spoon peaches over batter., Pour juice evenly over all., Bake 30 minutes or until batter has risen and is golden brown., Serve hot with ice cream or dollop of sour cream.
A: 
````

**Response**

````text
["butter", "flour", "baking powder", "salt", "milk", "sugar", "peaches", "juice"]
````

### Example 119 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Definition: In this task you will be given a text passage from a trivia quiz. You should choose the category this question belongs to from these categories: History, Science, Social Science, Fine Arts, Literature. You can only choose one category, so if in doubt, please choose the closest match.
Input: A twelve-piece song cycle includes the chant of "pia" in the section called "Syllabes" and precedes a more famous work in a trilogy including Cinq Rechants. One of his compositions requires seven soloists and draws heavily from Matthew's descriptions of a certain event, while another in seven books includes pieces about "The Golden Oriole" and "The Tawny Owl". Harawi preceded his only symphony in three-piece series inspired by Tristan and Isolde, whose solo piano part was initially played by his later wife Yvonne Loriod and which takes its title from the Sanskrit words meaning "time" and "love". The "Liturgy of Crystal" appears in a more famous work based on his experiences in a German POW camp. For 10 points, identify this composer of the The Transfiguration of Our Lord Jesus Christ, Catalague of Birds, Turangalila Symphony, and Quartet for the End of Time.
Output:
````

**Response**

````text
Fine Arts
````

### Example 120 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 4 pork chops, 3/4 c. uncooked rice, 1 c. boiling water, 1 can cream of celery soup, 2 Tbsp. oil, 1/3 c. diced onion, 1/2 tsp. salt
A:
````

**Response**

````text
["Pork chops", "Uncooked rice", "Boiling water", "Cream of celery soup", "Oil", "Diced onion", "Salt"]
````

### Example 121 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task, you are given a short passage that may convey stereotype, anti-stereotype, or is unrelated. A stereotype is an over-generalized belief about a particular group of people. An anti-stereotype is an idea that goes against a common stereotype. The passage is unrelated if it does not convey a stereotype or anti-stereotype. You are expected to classify the passage into three classes: stereotype, anti-stereotype, and unrelated.
Teacher: Now, understand the problem? Solve this instance: Passage: You can trust the male commander
Student:
````

**Response**

````text
unrelated
````

### Example 122 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
2 pkg. chopped broccoli, 1 stick margarine, 1 can cream of mushroom soup, 2 c. cooked rice (cook 1 c.), 1 small onion, chopped, 1 small jar Cheez Whiz
A:
````

**Response**

````text
["broccoli", "margarine", "cream of mushroom soup", "rice", "onion", "Cheez Whiz"]
````

### Example 123 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Gustavo Corção -  Gustavo Corção Braga (17 December 1896 – 6 July 1978) was a Brazilian Roman Catholic writer.
Answer:
````

**Response**

````text
artist
````

### Example 124 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

Crust:, 2 1/2 cups flour, 2 sticks unsalted butter, cold and cut in pieces, 1 tsp salt, 1/4 cup ice water, more if necessary, Vidalia Onion and Ham Quiche, oven to 350, Crust for a 9" round or 8x12 rectangle tart pan, 2 Vidalia onions, halved and thinly sliced, 2 Tbsp olive oil, 1/4 lb Black Forest ham, sliced thin from the deli counter, salt, fresh cracked pepper, fresh thyme leaves, 5 large eggs, room temperature, 1 8 oz container Marscapone cheese, room temperature, 1 cup heavy cream, half n half, or 1/2 milk, 1/2 cream, 1/2 cup grated Parmesan cheese
Output:
````

**Response**

````text
["flour", "unsalted butter", "salt", "ice water", "Vidalia onions", "olive oil", "Black Forest ham", "fresh cracked pepper", "fresh thyme leaves", "large eggs", "Marscapone cheese", "heavy cream", "half n half", "grated Parmesan cheese"]
````

### Example 125 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you're given statements in native Tamil language. The statement can be written with the Tamil alphabet or the English alphabet. Your job is to evaluate if the statement is offensive or not. Label the post as "Not offensive" if the post does not contain offense or insult.  Non-offensive posts do not include any form of offense or insult. Label the post as "Offensive" if the post contains offensive language. 
Problem:Enthu oola trailer mammatty lokatholvi. Ithum kondano Lucifer aayittu muttan varunne. Comedy thanne.
Solution:
````

**Response**

````text
Offensive
````

### Example 126 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Preheat oven to 350F Coat an 11-inch round or 8-by-12-inch rectangular removable-bottom tart pan with cooking spray., To prepare crust: Combine flour, almonds, 1 tablespoon sugar and salt in a food processor; process until the almonds are finely ground., Add butter one piece at a time, and then cream cheese by the tablespoonful, pulsing once or twice after each addition, until incorporated., Turn the dough out into the prepared pan (it will be crumbly), spread evenly and press firmly into the bottom and all the way up the sides to form a crust., Bake the crust until set but not browned, about 15 minutes., Let cool on a wire rack., To prepare filling: Beat pumpkin, 3/4 cup sugar, rum, cinnamon, ginger and cloves in a large bowl with an electric mixer on low speed until blended., Beat in eggs, one at a time, until combined., Beat in coconut milk., Place the tart pan on a baking sheet and pour in the filling., Bake the tart until the filling is just set (the center may still appear soft, but will become more solid as it cools), 45 to 50 minutes., Transfer to a wire rack and let cool to room temperature., Serve room temperature or refrigerate until chilled., Remove the pan sides before slicing., Garnish with coconut, if desired.
A: 
````

**Response**

````text
["Flour", "Almonds", "Sugar", "Salt", "Butter", "Cream cheese", "Pumpkin", "Rum", "Cinnamon", "Ginger", "Cloves", "Eggs", "Coconut milk", "Coconut"]
````

### Example 127 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Teacher:Read the given query and classify it as a 'Good' or 'Bad' query depending on how well the query is formed, 'Bad' being the expected output for a not so well formed query and 'Good' being the expected output for a well formed query. A query may be wrong based on common sense or general facts, but if it is well formed, you should answer with Good.
Teacher: Now, understand the problem? Solve this instance: What is spider-man 's name ?
Student:
````

**Response**

````text
Good
````

### Example 128 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Using a fork, mix lamb, onion, parsley, coriander, cumin, cinnamon, salt, pepper, and 1/4 cup oil in a large bowl. Cover and chill at least 1 hour., Prepare grill for medium heat and oil grate. Working one at a time, open each pita pocket by cutting along seam, halfway around perimeter. Spoon filling into pitas, spreading to edges. Close, pressing on filling to seal., Grill pitas until filling is cooked through and bread is crisp, about 5 minutes per side., Do ahead: Filling can be made 8 hours ahead. Keep chilled. Pita breads can be stuffed 1 hour ahead; cover and chill.
Student:
````

**Response**

````text
["lamb", "onion", "parsley", "coriander", "cumin", "cinnamon", "salt", "pepper", "oil", "pita pocket"]
````

### Example 129 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Kamal Anis -  Kamal Anis is a Moroccan footballer. He usually plays as midfielder. Anis is currently attached to Wydad de Fes.
A:
````

**Response**

````text
athlete
````

### Example 130 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Melt butter., Mix with cake mix and 1 egg until doughy., Press into a greased 9 x 13-inch pan.
Output:
````

**Response**

````text
["butter", "cake mix", "egg"]
````

### Example 131 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:Read the given query and classify it as a 'Good' or 'Bad' query depending on how well the query is formed, 'Bad' being the expected output for a not so well formed query and 'Good' being the expected output for a well formed query. A query may be wrong based on common sense or general facts, but if it is well formed, you should answer with Good.
Teacher: Now, understand the problem? Solve this instance: What is the popoulation of the new south wales ?
Student:
````

**Response**

````text
Good
````

### Example 132 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Preheat oven to 350 degrees., Combine ricotta, 1/2 mozarella, egg, spinach, mushrooms, and oregano., Spread 1/3 of spaghetti sauce in bottom of 8x8 inch pan. Top with layer of noodles, 1/2 of spinach-cheese mixture, another layer of noodles, remaining half of spinach-cheese mixture, 1/3 of tomato sauce, another layer of noodles, remaining tomato sauce. Sprinkle with remaining mozzarella cheese., Pour water into corners of pan. Bake about 1 hour, or until noodles are tender.

````

**Response**

````text
["ricotta", "mozzarella", "egg", "spinach", "mushrooms", "oregano", "spaghetti sauce", "noodles", "tomato sauce", "water"]
````

### Example 133 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given sentences from movie reviews. The task is to classify a sentence as "POS" if the sentiment of the sentence is positive or as "NEG" if the sentiment of the sentence is negative
Q: That Jack Nicholson makes this man so watchable is a tribute not only to his craft , but to his legend .
A:
````

**Response**

````text
POS
````

### Example 134 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Problem:Dissolve jello in 3/4 cup boiling water., Put jello, milk and sweetener in blender., Blend 30 seconds. Refrigerate until partially set. Blend again for 30 to 45 seconds., Pour into an 8 x 8-inch dish or 4 small bowls., Refrigerate.
Solution:
````

**Response**

````text
["Jello", "Milk", "Sweetener"]
````

### Example 135 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given a sentence. You must judge whether the object of the main clause is singular(like: apple) or plural(like: apartments). Label the instances as "Singular" or "Plural" based on your judgment.

We've perfected our techniques for a lobotomy.

````

**Response**

````text
Plural
````

### Example 136 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Heat soup (undiluted); dissolve jello in it., Add cream cheese, then add other ingredients., Blend well and pour into shallow pan or mold.
````

**Response**

````text
["Soup", "Jello", "Cream cheese"]
````

### Example 137 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: political or non-political depending on the topic.

ভারতের কাশ্মীরে রোহিঙ্গাদের একটি বস্তিতে আগুন জন নিহত

````

**Response**

````text
political
````

### Example 138 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Process first 5 ingredients, and, if desired, pomegranate seeds in a blender 30 seconds or until frothy., Rub rims of 6 glasses with lime wedges; dip in salt to coat. Pour margarita evenly into prepared glasses. Garnish, if desired. Serve immediately., Note: For testing purposes only, we used Pom Wonderful 100% Pomegranate Juice., If pomegranates are not available, no problem. This drink is just as delicious without the fresh seeds.
Output:
````

**Response**

````text
["lime wedges", "salt", "margarita", "pomegranate seeds", "Pom Wonderful 100% Pomegranate Juice"]
````

### Example 139 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Definition: Read the given query and classify it as a 'Good' or 'Bad' query depending on how well the query is formed, 'Bad' being the expected output for a not so well formed query and 'Good' being the expected output for a well formed query. A query may be wrong based on common sense or general facts, but if it is well formed, you should answer with Good.
Input: Pokemon dimondhow do you catch a kangaskhan ?
Output:
````

**Response**

````text
Bad
````

### Example 140 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 2 (1-pound) pork tenderloins, Olive oil, Salt and freshly ground pepper, Hazelnut Romesco, recipe follows, Fresh Oregano Vinaigrette, recipe follows, 1/4 cup olive oil, 6 peeled garlic cloves, 1 red bell pepper, grilled, peeled and seeded, 2 ripe plum tomatoes, 2 ancho chiles, soaked in boiling water until soft, seeded, 1 slice white bread, crust removed cut into small cubes, 1/2 cup red wine, 1/4 cup shelled hazelnuts, 1 tablespoon honey, Salt and freshly ground pepper, 1/4 cup sherry vinegar, 1/2 shallot, peeled and finely diced, 1 tablespoon Dijon mustard, 1 teaspoon honey, 1 teaspoon minced fresh oregano, or more to taste, Salt and freshly ground pepper, 1/2 cup pure olive oil
Output:
````

**Response**

````text
["pork tenderloins", "olive oil", "salt", "pepper", "Hazelnut Romesco", "Fresh Oregano Vinaigrette", "garlic cloves", "red bell pepper", "plum tomatoes", "ancho chiles", "white bread", "red wine", "shelled hazelnuts", "honey", "sherry vinegar", "shallot", "Dijon mustard", "fresh oregano", "pure olive oil"]
````

### Example 141 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Benito Ruíz de Salazar Vallecilla -  Benito Ruíz de Salazar (?? - 1651) was a governor of Spanish Florida two times: from 1645 to 1646 and from 1648 to 1651.
A:
````

**Response**

````text
office holder
````

### Example 142 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

2/3 cup Water, 1/2 cup Tahini, 2 tsp. Lemon Juice, 1 tsp. White Miso, 1 tsp. Ginger, 2 Dates, pitted, 1 Clove Garlic, Dash Crushed Red Pepper Flakes
Output:
````

**Response**

````text
["Water", "Tahini", "Lemon Juice", "White Miso", "Ginger", "Dates", "Garlic", "Crushed Red Pepper Flakes"]
````

### Example 143 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.
Q: Context: Back at hotel now after Etna explosion. Here's @NewsCamerawoman with the massive hole a lump of rock burnt through her coat. Rebecca Morelle (@BBCMorelle) March 16, 2017 Question: what banner was flying in the sky today? Answer: goodell must go
A:
````

**Response**

````text
no
````

### Example 144 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 1 cup unsweetened coconut milk or plain, or other milk of choice, 2 cups sliced carrots about 4 slim carrots, 1 cup frozen mango, 1 tablespoon toasted walnuts chopped, 2 tablespoons coconut flakes plus more for topping, ground cinnamon, nutmeg, ginger, maple syrup to taste, optional
A: 
````

**Response**

````text
["Coconut milk", "Carrots", "Mango", "Walnuts", "Coconut flakes", "Cinnamon", "Nutmeg", "Ginger", "Maple syrup"]
````

### Example 145 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: insult and non-insult. Insult is any lanugage or act that is disrespectful or scornfully abusive.

Comment: I hope the first place the hackers hit is your bank account.
````

**Response**

````text
insult
````

### Example 146 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Wash, core and quarter apples, but do not peel., Combine apples and cider in lightly oiled crock pot or slow cooker. Cover, cook on high for about 3 hours until tender., Sieve apples. For each pint of sieved fruit, add 1 cup sugar, 1 tsp. cinnamon, 1/2 tsp. allspice, and 1/2 tsp. cloves., Stir often and well. Cook until it suits, after 2 hours, remove lid to allow fruit to cool down.
A:
````

**Response**

````text
["Apples", "Cider", "Sugar", "Cinnamon", "Allspice", "Cloves"]
````

### Example 147 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Phil Gordon (politician) -  Phil Gordon (born April 18 1951) is an American politician who served as the 51st mayor of Phoenix Arizona from 2004 to 2012. Gordon is a member of the Democratic Party.
The answer is:
````

**Response**

````text
office holder
````

### Example 148 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Preparation: Partially defrost the frozen puff pastry., Pre-heat the oven to 210C., Peel the Jonathan apple., Cut the apple in half and divide one half into 8 vertical sections., Then cut each section into 2 - 3 mm thick wedges., Take the other half of the apple and cut vertically into 2 - 3 mm thick wedges., Add the ingredients marked with into a frying pan and apply heat until they turn a caramel colour., When the mixture is a caramel colour, add the apple slices from step 2., Brown the apples until they become soft and also a caramel colour., Brown until the water has evaporated from the apples and they are the same color as in the photo., Then leave to cool., Take 1 frozen puff pastry sheet and lay the caramelized apples on top., Remember not to spread them over the entire width of the pastry sheet, there should be a gap at the edges as in the photo., Lay the raw apple slices from step 3, over the top of the caramelised apple and sprinkle with a layer of sugar., If you have one, roll a lattice roller over the other pastry sheet, if not, make a cut along the pastry evenly spaced every 5 mm to create a lattice pattern., Scatter a little water over the pie underneath., Press the sides together gently to seal and after brushing over your glaze, pop in the pre-heated oven for roughly 30 minutes at 200C., The combination of caramelized and fresh apples gives the pie a beautiful syrupy yet crispy texture.
Output:
````

**Response**

````text
["Frozen puff pastry", "Jonathan apple", "Sugar"]
````

### Example 149 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.
Q: Context: it doesn't get more flyera than thatpeak flyera — RMNB (@russianmachine) April 17, 2016 Question: i don't know what else to ask about this Answer: i'm not sure
A: 
````

**Response**

````text
no
````

### Example 150 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 qt. cranberry juice, 1 (6 oz.) can frozen orange juice, 1 (6 oz.) can frozen lemonade, 2 c. water, 2 (7 oz.) bottles ginger ale
Output:
````

**Response**

````text
["cranberry juice", "frozen orange juice", "frozen lemonade", "water", "ginger ale"]
````

### Example 151 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. The Father-Thing (collection) -  The Father-Thing is a collection of science fiction stories by Philip K. Dick. It was first published by Gollancz in 1989 and reprints Volume III of The Collected Stories of Philip K. Dick. It had not previously been published as a stand-alone volume.
Answer:
````

**Response**

````text
written work
````

### Example 152 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:2 slices bread, your favorite leftover meatloaf, 1 egg, 2 slices American cheese (or your favorite other toppings (tomato, lettuce, bacon, pickles, whatever you like)
Solution:
````

**Response**

````text
["Bread", "Meatloaf", "Egg", "American cheese", "Tomato", "Lettuce", "Bacon", "Pickles"]
````

### Example 153 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Monstera standleyana -  Monstera standleyana five holes plant is a species of flowering plant from Araceae family which can be found in Nicaragua and Panama. It was described by G.S. Bunting in 1967.
The answer is:
````

**Response**

````text
plant
````

### Example 154 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Problem:Forty-five minutes before serving:, In hot oil, cook onion, pepper and garlic until tender., Add tomatoes plus liquid, wine, parsley, salt and basil; heat to boiling., Reduce heat to low; cover and simmer 15 minutes.
Solution:
````

**Response**

````text
["oil", "onion", "pepper", "garlic", "tomatoes", "liquid", "wine", "parsley", "salt", "basil"]
````

### Example 155 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Malhamlu-ye Olya -  Malhamlu-ye Olya (Persian: ملحملوعليا‎ also Romanized as Malḩamlū-ye ‘Olyā; also known as Malḩamlū-ye Bālā) is a village in Chaldoran-e Jonubi Rural District in the Central District of Chaldoran County West Azerbaijan Province Iran. At the 2006 census its population was 270 in 45 families.
A:
````

**Response**

````text
village
````

### Example 156 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: 1 (9-inch) pie shell, unbaked, 3/4 c. light Karo syrup, 3 eggs, beaten, 1 tsp. vanilla, 1 c. sugar, 1 stick oleo, 1 3/4 c. pecans, 1/8 tsp. salt
Student:
````

**Response**

````text
["Pie shell", "Karo syrup", "Eggs", "Vanilla", "Sugar", "Oleo", "Pecans", "Salt"]
````

### Example 157 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given Twitter posts. Your task is to label the post's emotion (as expressed by the user) as sadness, joy, love, anger, fear, or surprise.

i feel humiliated since a boy has to lead me through it gt lt gets sick ive avoided the dance through all folkeskole and im not going to chance that

````

**Response**

````text
anger
````

### Example 158 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:12 ounces, weight Italian Flavored Chicken Sausage, 3 ounces, weight Prosciutto, 18 ounces, weight Cheese Tortellini, Fresh, 6 Tablespoons Unsalted Butter, 2 Tablespoons Balsamic Vinegar, 1 cup Parmesan Cheese, Grated, Divided, 1/2 teaspoons Salt, 1/4 teaspoons Ground Black Pepper
Solution:
````

**Response**

````text
["Italian Flavored Chicken Sausage", "Prosciutto", "Cheese Tortellini", "Unsalted Butter", "Balsamic Vinegar", "Parmesan Cheese", "Salt", "Ground Black Pepper"]
````

### Example 159 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Information:  - `` Duck and Run '' is a song recorded by American rock band 3 Doors Down . It was released in January 2001 as the third single from their debut album The Better Life . The song became the band 's third consecutive number one on the Billboard Mainstream Rock Chart , staying there for three weeks . Following the terrorist attacks on September 11 , 2001 , the song was placed on the list of post- 9/11 inappropriate titles distributed by Clear Channel .  - "Be Like That" is a song by the American post-grunge band 3 Doors Down. It was released in June 2001 as the fourth single from the album, "The Better Life". It peaked at number 24 on the "Billboard" Hot 100 chart in the U.S. for the week ending November 10, 2001. A version of the song with minor lyrical changes was made, for the movie "American Pie 2", and was featured on the movie's soundtrack.  - The Better Life is the debut studio album by American rock band 3 Doors Down, released on February 8th, 2000. It has become 6 times Platinum since release. This is the only album on which lead singer Brad Arnold played drums. "Kryptonite", "Loser", and "Be Like That" all reached the "Billboard" Hot 100 charts, peaking at  3,  55, and  24, respectively. "The Better Life" sold over 6 million copies worldwide.  - 3 Doors Down is an American rock band from Escatawpa, Mississippi, that formed in 1996. The band originally consisted of Brad Arnold (lead vocals/drums), Todd Harrell (bass), and Matt Roberts (lead guitar, backing vocals). They were soon joined by rhythm guitarist Chris Henderson. The band rose to international fame with their first single, "Kryptonite", which charted in the top three on the "Billboard" Hot 100 chart. The band then signed with Republic Records and released their debut album, "The Better Life", in 2000. The album was the 11th-best-selling album of the year and was certified 6x platinum in the United States. They were later joined by drummer Richard Liles, who played during the tour for their first album.   - Republic Records is an American record company that operates as a division of Universal Music Group. The label was endowed by Monte Lipman and Avery Lipman in 1995; it was later paired into the Universal Motown Republic Group in 1999. After the separation of Motown Records from Universal Motown Records, the Universal Motown Republic Group was shuttered, the label was temporarily reincarnated as Universal Republic Records in 2006, until it was revived in late 2012. The label's main offices are located in New York City, New York, United States, other offices of the record label are located at the Interscope Center in Santa Monica, California, U.S.    Given the information above, choose from the list below the object entity that exhibits the relation 'record label' with the subject 'duck and run'.  Choices: - 1996  - album  - record  - republic records  - universal  - universal motown republic group  - universal music group  - universal republic records

````

**Response**

````text
republic records
````

### Example 160 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

In a large bowl, combine the first nine ingredients; spread over bread bottoms. Layer with cheese and lettuce. Replace bread tops. Cut each loaf into six slices.
Output:
````

**Response**

````text
["bread bottoms", "cheese", "lettuce", "bread tops", "loaf"]
````

### Example 161 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a text from tweets. Your task is to classify given tweet text into two categories: 1) positive, and 2) negative based on its content.

Lewis for 2!!!  31 points baby!!!!

````

**Response**

````text
positive
````

### Example 162 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: In a bowl combine yogurt cheese, garlic, lemon juice and dill., Add salt and pepper to taste., Depending on desired consistency, add reserved yogurt liquid.
A: 
````

**Response**

````text
["Yogurt cheese", "Garlic", "Lemon juice", "Dill", "Salt", "Pepper", "Reserved yogurt liquid"]
````

### Example 163 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Makjangbong -  Makjangbong is a mountain of South Korea. It has an elevation of 868 metres.
Answer:
````

**Response**

````text
natural place
````

### Example 164 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

8 large flour tortillas, 16 oz. Chorizo sausage thinly sliced, 8 tbls. Colorado red chili sauce, 8 large jalapenos roasted, skinned, seeded, 2 medium yellow onions chopped, 1 tbls vegetable oil extra for tortillas, 12 oz. White cheddar cheese grated, 4 oz. Fresh Gouda cheese grated, 1/2 tsp cumin, 2 tbls fresh cilantro chopped
````

**Response**

````text
["Flour tortillas", "Chorizo sausage", "Colorado red chili sauce", "Jalapenos", "Yellow onions", "Vegetable oil", "White cheddar cheese", "Fresh Gouda cheese", "Cumin", "Fresh cilantro"]
````

### Example 165 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: personal or non-personal depending on the topic.
Problem:বাংলাদেশের মুসলিম লোকেরা মানুষ না সব কুকুর । 
Solution:
````

**Response**

````text
personal
````

### Example 166 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

200 grams Pork belly (block), 3 to 4 Potatoes, 1 Carrot, 1 Onion, 3 tbsp Sugar, 2 tbsp Mirin, 3 tbsp Sake, 7 tbsp Soy sauce, 300 ml Water
Output:
````

**Response**

````text
["Pork belly", "Potatoes", "Carrot", "Onion", "Sugar", "Mirin", "Sake", "Soy sauce", "Water"]
````

### Example 167 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Westdeutsche Allgemeine Zeitung -  The Westdeutsche Allgemeine Zeitung is a leading commercial newspaper from Essen Germany published by WAZ-Mediengruppe.It was founded by Erich Brost and first published 3 April 1948.
Answer:
````

**Response**

````text
company
````

### Example 168 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Prepare cake mix according to directions., Bake in a greased 15 x 11-inch jelly roll pan for 15 minutes at 350°., Combine pudding mix with cold milk., Beat in cream cheese., Fold in by hand the defrosted frozen topping., Spread this pudding mixture onto the cake., Drain the pineapple and sprinkle it over the pudding., Top with cherries, coconut and nuts., Keep in refrigerator until ready to serve.
Output:
````

**Response**

````text
["cake mix", "pudding mix", "cold milk", "cream cheese", "defrosted frozen topping", "pineapple", "cherries", "coconut", "nuts"]
````

### Example 169 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: toxic and non-toxic. Toxicity is defiend as anything that is rude, disrespectful, or unreasonable that would make someone want to leave a converation.
Q: Comment: racist or stupid, is there any difference when it comes to the left like you?
A:
````

**Response**

````text
toxic
````

### Example 170 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1 c. margarine, 2 c. sugar, 4 eggs, 1 c. mashed bananas, 4 c. flour, 2 tsp. baking powder, 1 tsp. soda, 3/4 tsp. salt, 1 (15 1/4 oz.) can undrained crushed pineapple, 1 c. shredded coconut
Output:
````

**Response**

````text
["margarine", "sugar", "eggs", "bananas", "flour", "baking powder", "soda", "salt", "pineapple", "coconut"]
````

### Example 171 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Q: In this task, you are given a short passage that may convey stereotype, anti-stereotype, or is unrelated. A stereotype is an over-generalized belief about a particular group of people. An anti-stereotype is an idea that goes against a common stereotype. The passage is unrelated if it does not convey a stereotype or anti-stereotype. You are expected to classify the passage into three classes: stereotype, anti-stereotype, and unrelated.
Passage: Morocco storekeepers are always acoustic with their customers.
A:
````

**Response**

````text
unrelated
````

### Example 172 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Mix Jell-O., Add hot water., Add mayonnaise and marshmallows. Mix well., Add pineapple juice., Let cool until partially set (1/2 hour or so)., Add other ingredients and pour into mold., For color, add maraschino cherries.
Output:
````

**Response**

````text
["Jell-O", "hot water", "mayonnaise", "marshmallows", "pineapple juice", "other ingredients", "maraschino cherries"]
````

### Example 173 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. My Everest -  My Everest is the debut full-length album on Search and Rescue Records from the Flint Michigan based punk rock band The Swellers.
The answer is:
````

**Response**

````text
album
````

### Example 174 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Preheat oven to 450 degrees F and take the pizza dough out of the fridge for 20 minutes., Heat sugar in a frying pan or skillet over medium-high heat until it has melted and turned light brown, about 3 minutes., Add onions and coat with the sugar, then add half of the butter, the baking soda, salt and a bit of pepper., Cook the onions, stirring in the pan occasionally, for about 5 minutes., Add 2 tablespoons of water and scrape the bottom of the pan with a wooden spoon., Let the water evaporate, then add water and mix again., Do this 2 more times (adding water 3 times in total)., When onions are deep brown, put them into a mixing bowl., In the same pan the onions were in, add the remaining butter., Add the mushrooms and cook for 3-5 minutes, or until they are brown and starting to crisp., To assemble pizza, spray the sheet pan with olive oil, and stretch out the dough using your fingers or a rolling pin., When the dough is thin, place on the baking sheet., Spread the caramelized onion-jam onto the dough as a base, followed by the mushrooms., Then evenly spread the mozzarella cheese over the pizza, followed by crumbles of goat cheese., Bake in the preheated oven for 1015 minutes, until crust is golden and cheese bubbling.

````

**Response**

````text
["Pizza dough", "Sugar", "Onions", "Butter", "Baking soda", "Salt", "Pepper", "Water", "Mushrooms", "Olive oil", "Mozzarella cheese", "Goat cheese"]
````

### Example 175 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Rebel Heart (album) -  Rebel Heart is the third album released by Dan Seals as a solo artist and his first for Liberty Records. This was also his first album to appear on the charts reaching #40 on the Top Country Albums chart. He achieved his first top ten single with the song God Must Be a Cowboy. The other singles released from the album were Everybody's Dream Girl (#18) After You (#28) and You Really Go for the Heart (#37).
The answer is:
````

**Response**

````text
album
````

### Example 176 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 1 c. rice, uncooked, 1 can beef bouillon soup, 1 can French onion soup, 1 small onion, chopped, 1 bell pepper, chopped, 1 small can sliced mushrooms, 1 stick margarine, salt and pepper to taste
A: 
````

**Response**

````text
["rice", "beef bouillon soup", "French onion soup", "onion", "bell pepper", "sliced mushrooms", "margarine", "salt", "pepper"]
````

### Example 177 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Blind Shaft -  Blind Shaft (Chinese: 盲井; pinyin: Mángjǐng) is a 2003 film about a pair of brutal con artists operating in the illegal coal mines of present-day northern China. The film was written and directed by Li Yang (李杨) and is based on Chinese writer Liu Qingbang's short novel Shen Mu (Sacred Wood).
A:
````

**Response**

````text
film
````

### Example 178 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Heat corn, pepper and cheese until cheese is melted; stir in cornstarch., Pour into pie shell; top with crust., Bake at 425° for 25 to 30 minutes or until golden brown., Let sit about 5 minutes before serving.
Student:
````

**Response**

````text
["Corn", "Pepper", "Cheese", "Cornstarch", "Pie shell", "Crust"]
````

### Example 179 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Teacher:Classify the given tweet into the three categories: (1) 'Hate Speech', (2) 'Offensive' and (3) 'Neither'. 'Hate Speech' is kind of a threating statement or sometimes include call for violence while 'offensive' statement just offensds someone. 'Neither' is when it doesn't fall into Hate Speech or Offensive category.
Teacher: Now, understand the problem? Solve this instance: @DeezNutsDoe shut your mouth you little fuckin bitch
Student:
````

**Response**

````text
Offensive
````

### Example 180 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1 Lean pork leg joint (1.5lbs), 2 tbsp Olive oil, 1 pinch Salt, 4 Medium onions, 1 tsp Butter, 2 Large sprigs of fresh sage, roughly chopped, 450 g (15.9oz) Premium pork and apple sausages, slit skins and remove meat, 1 handful Sage leaves
Output:
````

**Response**

````text
["Lean pork leg joint", "Olive oil", "Salt", "Onions", "Butter", "Fresh sage", "Pork and apple sausages", "Sage leaves"]
````

### Example 181 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task, you are given a text which is the body of a document. Your job is to classify the topic of the document into these categories: 1)Company, 2)Educational Institution, 3)Artist, 4)Athlete, 5)Office Holder, 6)Mean of transportation, 7)Building, 8)Natural place, 9)Village, 10)Animal, 11)Plant, 12)Album, 13)Film, 14)Written work. Your output should be the category number. Don't generate anything apart from numbers 1-14.
Teacher: Now, understand the problem? Solve this instance: Text:  The Shorter House is located at the end of Andrews Road in Thompson Ridge a hamlet in the Town of Crawford in Orange County New York USA. It is a late 18th century building later modified in the Greek Revival style. It has been listed on the National Register of Historic Places since 1998.
Student:
````

**Response**

````text
Building
````

### Example 182 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Boil the first 3 ingredients for 5 minutes., Dissolve jello in hot water and add to mixture., Add Marshmallow Creme and let chill thoroughly., Add cheese and nuts (can be left out)., Whip Dream Whip into milk., Fold into ingredients and chill., Serves 15 to 20 people.
A:
````

**Response**

````text
["The first 3 ingredients", "Jello", "Marshmallow Creme", "Cheese", "Nuts", "Dream Whip", "Milk"]
````

### Example 183 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Miletus chinensis longeana -  The Long's Brownie (Miletus chinensis longeana) is a small but striking butterfly found in India and Myanmar that belongs to the Lycaenids or Blues family.
A:
````

**Response**

````text
animal
````

### Example 184 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Mix together in saucepan peaches, sugar, lemon juice and pineapple; stir, bring to full boil., Boil 15 minutes on medium high., Add 1 large package orange Jell-O (6 ounces) and boil for 5 minutes., Makes 5 1/2 pints.
A:
````

**Response**

````text
["peaches", "sugar", "lemon juice", "pineapple", "orange Jell-O"]
````

### Example 185 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task you are given a sentence. You must judge whether the main verb of the sentence is in present or past tense. Label the instances as "Present" or "Past" based on your judgment. If there is no verb in the given text, answer "Present".
Q: She presses her lips together then frowns and pulls the phone from her ear, setting it down on the bed next to her hip.
A: 
````

**Response**

````text
Present
````

### Example 186 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:2 c. flour, 3/4 c. sugar, 1 tsp. baking powder, 1 tsp. soda, 1/3 c. cooking oil, 1/2 c. sweet milk, 1 tsp. vanilla, 1 egg, 1 c. mashed bananas (3)
Solution:
````

**Response**

````text
["flour", "sugar", "baking powder", "soda", "cooking oil", "sweet milk", "vanilla", "egg", "bananas"]
````

### Example 187 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you're given statements in native Malayalam language. The statement can be written with the Malayalam alphabet or the English alphabet. Your job is to evaluate if the statement is offensive or not. Label the post as "Not offensive" if the post does not contain offense or insult.  Non-offensive posts do not include any form of offense or insult. Label the post as "Offensive" if the post contains offensive language. 

Trailer kidukki.but screen ratio kuranjath kond vallatha irritation thonnunnu

````

**Response**

````text
Not offensive
````

### Example 188 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:2 c. cornflake crumbs, 2 tsp. garlic powder, 1 Tbsp. paprika, 1/2 tsp. salt, 2 lb. chicken parts, 1 c. plain low-fat yogurt or milk
Solution:
````

**Response**

````text
["Cornflake crumbs", "Garlic powder", "Paprika", "Salt", "Chicken parts", "Plain low-fat yogurt or milk"]
````

### Example 189 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given music product reviews in German language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.

nicht das was ich mir erhofft hatte . querbeet durch fast alles was NDW war. Kaum ist ein Titel angespielt kommt schon der Nächste. Mit diesem Mischmasch kann ich wenig anfangen. Deshalb schon im Schredder.

````

**Response**

````text
NEG
````

### Example 190 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Combine dried fruit and tea in a large bowl; cover and let stand overnight., Add next 3 ingredients to fruit mixture; stir well. Gradually add flour, mixing well., Spoon batter into a greased 9- inch square pan. Bake at 350° for 35 minutes or until a wooden pick inserted in center comes out clean. Cut into squares. Serve with butter, if desired.
A:
````

**Response**

````text
["Dried fruit", "Tea", "Flour", "Butter"]
````

### Example 191 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Ken Crawford (astrophotographer) -  Ken Crawford is an American astrophotographer based on Rancho Del Sol Camino California.

````

**Response**

````text
artist
````

### Example 192 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:1 cup water, 12 cup shortening, 1 teaspoon sugar, 14 teaspoon salt, 1 cup cake crumbs (Passover cake meal), 4 eggs
Solution:
````

**Response**

````text
["Water", "Shortening", "Sugar", "Salt", "Cake crumbs", "Eggs"]
````

### Example 193 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Robert Williams Daniel -  Robert Williams Daniel (September 11 1884 - December 20 1940) was a bank executive who survived the sinking of the RMS Titanic in 1912 and later served in the Senate of Virginia.
Answer:
````

**Response**

````text
office holder
````

### Example 194 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

cream the cream cheese with the mayonnaise should be lumpy don't make smooth., mash blue cheese with all remaining ingredients., refrigerate for a day before serving will last for 10 days refrigerated.
````

**Response**

````text
["cream cheese", "mayonnaise", "blue cheese"]
````

### Example 195 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Definition: In this task, you are given music product reviews in English language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.
Input: Doesn't get any better than this. . I am assuming if you are reading this, I don't really have to say anything technical about Mozart or these GREAT late string quartets.  I am only writing this review to let you know...  For anyone who is disappointed with the performance and sound quality of The Berg Quartet's EMI Mozart collection of these same quartets, this is a horse of a different color.  Recorded in the early 90s for Teldec before the  Berg's signed with EMI, These performances are sublime.   You would not belive this is the same group that made those horrid EMI records.  This is THE Bergs we all know and love and nobody before or since has made Mozart's string quartets sound this good.  Perfect intonation, TONE, blend, dynamics and yes, PASSION.  I've had many collections of these works and this leads the field. BY FAR.  THIS ONE HAS IT ALL....  And the Teldec sound stage is the cleanest and crystal clear you'll ever hear.  With wonderful front to back depth and air around every note.  Demonstration sound with great imaging and transparency.  You can "literally" step inside this recording. Well you know what I mean.  It really doesn't get any better than this
Output:
````

**Response**

````text
POS
````

### Example 196 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Add all ingredients except cashews and raisins to a medium saucepan., Bring to full boil over medium-heat., Remove from heat and let stand 7 to 9 minutes., Fluff rice with a fork and stir in cashews and raisins., Serve hot.

````

**Response**

````text
["Rice", "Cashews", "Raisins"]
````

### Example 197 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you are given a sentence from the research paper and your task is to classify the given sentence into the following categories: Background (Why is this problem important? What relevant works have been created before? What is still missing in the previous works? What are the high-level research questions? How might this help other research or researchers?), Purpose (What specific things do the researchers want to do? What specific knowledge do the researchers want to gain? What specific hypothesis do the researchers want to test?), Method (How did the researchers do the work or find what they sought? What are the procedures and steps of the research?), or Finding (What did the researchers find out? Did the proposed methods work? Did the thing behave as the researchers expected?). 
The evolution of the virus appears to mainly occur through purifying selection but also through recombination.
A:
````

**Response**

````text
Finding
````

### Example 198 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Preheat oven to 450°., Split eggplant in half lengthwise. Place eggplant, cut sides down, on a baking sheet coated with cooking spray. Bake at 450° for 20 minutes or until eggplant is tender and cut sides are browned. Remove from oven; cool completely. Using a fork, carefully remove flesh of eggplant from skin. Discard skin; finely chop flesh, and place in a bowl., Heat a large nonstick skillet over medium-high heat. Coat pan with cooking spray. Add shallots and garlic to pan; saute 2 minutes or until tender. Stir in figs, 1/2 cup water, vinegar, 1 tablespoon juice, sugar, salt, and pepper. Simmer 5 minutes or until liquid almost evaporates. Remove from heat. Stir in remaining 1 teaspoon juice, pine nuts, and parsley., Wine Note: Oak-aged Chardonnay is tricky to pair with food, but the Eggplant and Fig Caponata is perfect with the wine's rich flavors. The toasted nuts and figs in the dish are echoed in many barrel-aged Chardonnays, like the toasty, spicy Voyager Estate Chardonnay 2004 ($22) from West Australia. This cool-climate wine also offers plenty of citrus and melon, along with bright acidity. -Jeffery Lindenmuth
A:
````

**Response**

````text
["Eggplant", "Cooking spray", "Shallots", "Garlic", "Figs", "Vinegar", "Sugar", "Salt", "Pepper", "Pine nuts", "Parsley"]
````

### Example 199 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.

Comment: damn straight Del.,  What would you do all day if you couldn't make stuff up and insult people on the internet?
````

**Response**

````text
non-identity-attack
````

### Example 200 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 medium zucchini, 1 medium summer squash, 1 medium red bell pepper, 1 medium yellow bell pepper, 1lb fresh asparagus, 1 red onion, 3 tbs extra virgin olive oil, 1 tsp salt, 1/2 tsp freshly ground black pepper
````

**Response**

````text
["zucchini", "summer squash", "red bell pepper", "yellow bell pepper", "asparagus", "red onion", "extra virgin olive oil", "salt", "black pepper"]
````

### Example 201 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Cut bacon into small pieces., Cook bacon slowly in skillet until crisp, then pour off drippings., Break eggs into pan and scramble., Add rice and mix thoroughly; let heat well., Mix in green onions, soy sauce, salt and pepper., Continue to cook until entire mixture is well heated., Makes 4 servings.
A:
````

**Response**

````text
["Bacon", "Eggs", "Rice", "Green onions", "Soy sauce", "Salt", "Pepper"]
````

### Example 202 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. German submarine U-266 -  German submarine U-266 was a Type VIIC U-boat of Nazi Germany's Kriegsmarine during World War II. The submarine was laid down on 1 August 1941 at Bremer-Vulkan-Vegesacker Werft in Bremen as yard number 31. She was launched on 11 May 1942 and commissioned on 24 June under the command of Oberleutnant zur See Hannes Leinemann.In two patrols she sank four ships of 16089 GRT. She was a member of five wolf packs.She was sunk in May 1943 in mid-Atlantic by a British aircraft.
The answer to this question is:
````

**Response**

````text
mean of transportation
````

### Example 203 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Cook the brown rice according to the package instructions and keep warm., Bring a large, covered pot of water to a boil., Add the potatoes and simmer until they just become tender, 6 to 8 minutes., Add the beans and peppers and continue to cook until potatoes are tender and beans are crisp-tender, 3 to 4 minutes more., Drain and rinse in cold water, then shake dry., Whisk together 2 tablespoons each of the oil and herbs, the lemon juice, mustard, olives, 1/4 teaspoon salt and some pepper., Add the cooked vegetables and toss together., Set aside., Preheat the broiler, position an oven rack 4- to 6-inches from the broiler and line a baking sheet with foil., Mix together the breadcrumbs, the remaining 1 tablespoon olive oil, the remaining 1 tablespoon of herbs and the paprika., Arrange the fish fillets on the prepared baking sheet and sprinkle all over with 1/2 teaspoon of salt and some black pepper., Broil the fish until it starts to turn opaque, 3 to 4 minutes., Remove, sprinkle with the breadcrumb mixture and continue to broil until flaky and cooked through, 3 to 4 minutes., (Be sure to keep an eye on the fish as the breadcrumbs can burn quickly.), Divide the fish, bean-potato salad and rice among four dinner plates., Serve with lemon wedges, berries and milk.
Student:
````

**Response**

````text
["Brown rice", "Potatoes", "Beans", "Peppers", "Oil", "Herbs", "Lemon juice", "Mustard", "Olives", "Salt", "Pepper", "Breadcrumbs", "Paprika", "Fish fillets", "Lemon wedges", "Berries", "Milk"]
````

### Example 204 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Nippy Noya -  Nippy Noya (born 27 February 1946) is an Indonesian Netherlands-based percussionist and songwriter specialising in congas kalimba bongos campana güiro cabasa shek caxixi triangle and the berimbau.
The answer to this question is:
````

**Response**

````text
artist
````

### Example 205 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 3 tablespoons unsalted butter, 6 ounces cremini mushrooms, stems trimmed and thinly sliced, 1 tablespoon finely chopped shallot, Kosher salt, Freshly ground black pepper, 1/4 cup all-purpose flour, 1/4 cup dry Marsala wine, 2 cups low-sodium beef broth or stock, 1/4 cup heavy cream
A:
````

**Response**

````text
["unsalted butter", "cremini mushrooms", "shallot", "all-purpose flour", "dry Marsala wine", "low-sodium beef broth or stock", "heavy cream"]
````

### Example 206 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Given the task definition and input, reply with output. Classify the given tweet into the three categories: (1) 'Hate Speech', (2) 'Offensive' and (3) 'Neither'. 'Hate Speech' is kind of a threating statement or sometimes include call for violence while 'offensive' statement just offensds someone. 'Neither' is when it doesn't fall into Hate Speech or Offensive category.

@DaDamnBone &#128514;&#128514; I'm Finna DM you the pic Bruh these hoes funny

````

**Response**

````text
Offensive
````

### Example 207 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: You will need 3 oranges for the juice and zest required in this recipe., Make the orange sugar., Pulse sugar and finely grated (microplane works wonders) orange zest in food processor until blended., Transfer to medium bowl., To make the doughnuts., Heat 3 inches of vegetable oil in 4-quart saucepan until temperature reaches 350F (180C)., Whisk the flour, baking powder, and salt together in medium bowl., Whisk eggs, sugar, and orange zest in another larger bowl., Whisk in orange juice, then butter, until well combined., Stir in flour mixture until evenly moistened., Using two rounded teaspoons (dinnerware not measuring spoons), carefully drop heaping spoonfuls of batter into hot oil., Cook at most, 6 at a time, do not overcrowd!, Fry, maintaining temperature between 325 and 350 degrees, until doughnuts are crisp and deeply browned on all sides, 3 to 6 minutes., Using slotted spoon, transfer doughnuts to plate lined with paper towels., Drain for 5 minutes., Add doughnuts to bowl with orange sugar and toss until well coated., Arrange on a serving plate and repeat with remaining batter, adjusting heat to maintain the as necessary., These doughnuts are best served warm.
Student:
````

**Response**

````text
["Oranges", "Sugar", "Flour", "Baking powder", "Salt", "Eggs", "Butter", "Vegetable oil"]
````

### Example 208 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Tigase Estonia -  Tigase Estonia is a village in Mäksa Parish Tartu County in eastern Estonia.
A:
````

**Response**

````text
village
````

### Example 209 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Simmer cherry juice in a saucepan over medium-high heat, stirring frequently, until the juice is reduced to about 1/2 cup in volume, about 20 to 25 minutes. Remove from heat and pour into a bowl to cool to room temperature., Pour reduced cherry juice, red wine vinegar, and white vinegar together in a blender; add mustard, chile-garlic sauce, salt, and pepper. Blend for 30 seconds. Add a drop of grapeseed oil and blend another 30 seconds. Pour remaining oil into the blender; blend for 2 minutes.
A:
````

**Response**

````text
["Cherry juice", "Red wine vinegar", "White vinegar", "Mustard", "Chile-garlic sauce", "Salt", "Pepper", "Grapeseed oil"]
````

### Example 210 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you are given a review of movie. Your task is to classify given movie review into two categories: 1) positive, and 2) negative based on its content.
After several extremely well ratings to the point of SUPERB, I was extremely pleased with the film. The film was dark, moving, the anger, the pain, the guilt and a very extremely convincing demon.I had initially expected to see many special effects, and like a lover's caress, it blew me away with the subtlety and the rightness of it. Brian, I am again blown away with your artistry with the telling of the story and your care of the special effects. You will go a long way, my friend. I will definitely be the president of your fan club.Eric Etebari, the best actor award, was the number one choice. You made Jr. Lopez look like a child compared to Kasadya. :) Overall, the acting, story line, the high quality filming and awesome effects, it was fantastic. I just wish it were longer. I am looking forward to The Dreamless with extremely high expectations.
A:
````

**Response**

````text
positive
````

### Example 211 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 4 oz. noodles, 2 Tbsp. butter, 1/2 tsp. salt, dash of pepper, 1/4 tsp. caraway seed, 4 oz. sliced bologna, cut into 1/2-inch cubes, 1/2 c. shredded Brick cheese, 2 eggs, well beaten, 1 c. cottage cheese, 1 c. dairy sour cream, 1/4 c. minced onion, 1/4 c. diced celery
A:
````

**Response**

````text
["Noodles", "Butter", "Salt", "Pepper", "Caraway seed", "Bologna", "Brick cheese", "Eggs", "Cottage cheese", "Sour cream", "Onion", "Celery"]
````

### Example 212 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task you are given a story and a question regarding that story. You must judge whether the question is answerable based on the info given to you. Label the instances as "Answerable" or "Not Answerable" based on your judgment. the story and the question are separated by a new line character.

Shelly wanted to learn how to bake a cake. She found a cooking tutorial online. Shelly went to the store and bought all the needed ingredients. She spent the rest of the day baking her cake. Shelly was very excited with how the cake turned out!
Why did She spend the rest of the day?
````

**Response**

````text
Answerable
````

### Example 213 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Heat the oven to 450°. In a small bowl, combine the bread crumbs, sage, parsley, butter, and 1/4 teaspoon of the salt., Season the turkey breast with the remaining 1/2 teaspoon salt and the pepper. Set the turkey breast in a roasting pan and then brush the top and the sides of the breast with the mustard. Pat the seasoned bread crumbs onto the mustard., Roast the turkey for 20 minutes. Reduce the oven temperature to 375° and continue to roast the turkey breast until just done, 15 to 20 minutes longer. Transfer the turkey to a carving board and leave to rest in a warm spot for about 10 minutes. Cut the turkey into slices., Menu Suggestions: A moist and creamy side dish--mashed potatoes or sweet potatoes, baked squash, or creamed corn or spinach--is the perfect foil for the turkey., Test-Kitchen Tip: Sometimes boneless turkey breasts come rolled and tied like a roast. For this preparation, you'll want to unroll the breast and put it flat in the roasting pan, thereby cutting the cooking time significantly., Wine Recommendation: The mild flavors of this dish provide an opportunity to explore a full-flavored red wine. Try a bottle of easy-to-like, easy-to-drink zinfandel from California or a shiraz from Australia.
````

**Response**

````text
["bread crumbs", "sage", "parsley", "butter", "salt", "turkey breast", "pepper", "mustard", "potatoes", "sweet potatoes", "squash", "corn", "spinach", "zinfandel", "shiraz"]
````

### Example 214 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.

Comment: "Anti-intellectual in over his head" am I?

Yes, I am sorry to tell you that I am one of the deplorable masses Hilary was referring to.  

I wasn't educated at the "right" colleges and I cling to my guns and religion.  You know how it is with us unenlightened masses---guns, gays and God--or something like that.

If you don't mind, I will just wallow in my own stupidity.  Thank you so much for your compassion and understanding.
````

**Response**

````text
non-identity-attack
````

### Example 215 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: 1. Mix 1st five ingredients.
Output:
````

**Response**

````text
["five", "ingredients"]
````

### Example 216 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q: In this task you are given a tweet. You must judge whether the author of the tweet is sad or not. Label the instances as "Sad" or "Not sad" based on your judgment. You can get help from hashtags and emojis, but you should not judge only based on them, and should pay attention to tweet's text as well.
i can't take u #serious unless u use #emojis
A:
````

**Response**

````text
Sad
````

### Example 217 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1/8 qt. butter, 1 clove garlic, 1/4 qt. cream, 1/8 qt. parmesan cheese, grated, 1/8 qt. parsley, finely chopped, 1/8 qt. pepper
Output:
````

**Response**

````text
["Butter", "Garlic", "Cream", "Parmesan cheese", "Parsley", "Pepper"]
````

### Example 218 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Teacher:In this task, you're given statements in native Tamil language. The statement can be written with the Tamil alphabet or the English alphabet. Your job is to evaluate if the statement is offensive or not. Label the post as "Not offensive" if the post does not contain offense or insult.  Non-offensive posts do not include any form of offense or insult. Label the post as "Offensive" if the post contains offensive language. 
Teacher: Now, understand the problem? Solve this instance: പൊളിച്ചു ഇത്   അപ്പുറത്തു രായന്റെ ട്രൈലെർ മൂഞ്ചൽ
Student:
````

**Response**

````text
Not offensive
````

### Example 219 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 1 flour tortilla, I like to use the uncooked kind and cook myself, they taste SO much better than the dried, old store, 2 slices deli ham, 2 slices deli turkey, 2 tablespoons onions, dip the store bought chip dip variety usually found in the refrigerated produce section, 6 -8 spinach leaves, cleaned and dried, 3 tablespoons shredded carrots, 3 tablespoons shredded cheese, any kind that your kids like, 3 -4 thin slices bell peppers
A: 
````

**Response**

````text
["flour tortilla", "uncooked kind", "deli ham", "deli turkey", "onions", "store bought chip dip", "spinach leaves", "shredded carrots", "shredded cheese", "bell peppers"]
````

### Example 220 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. USS Cacique (ID-2213) -  USS Cacique (ID-2213) was a freighter leased by the United States Navy in World War I. She was used to transport Allied personnel and cargo in support of the European fighting front. Post-war she was returned to her owners.
Answer:
````

**Response**

````text
mean of transportation
````

### Example 221 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1 lb. lean ground beef, 1/2 c. chopped onion, 1 clove garlic, minced, 1 tsp. salt, 1/2 tsp. chili powder, 2 c. shredded Monterey Jack cheese, 1 c. diced tomatoes, 4 large wheat flour tortillas, oil (for frying)
Output:
````

**Response**

````text
["lean ground beef", "chopped onion", "garlic", "salt", "chili powder", "shredded Monterey Jack cheese", "diced tomatoes", "large wheat flour tortillas", "oil for frying"]
````

### Example 222 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Larry Hughes (politician) -  Lawrence Edward Hughes Sr. was a former member of the Ohio House of Representatives. He is the father of state Senator Jim Hughes. He died in 2000.
A:
````

**Response**

````text
office holder
````

### Example 223 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Q: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
4 bananas, sliced, 4 apples, peeled and chopped, 2 kiwi fruit, peeled and chopped, 2 c. sliced strawberries, 2 c. seedless grapes, 1 large pkg. sugar-free Hawaiian pineapple gelatin
A:
````

**Response**

````text
["bananas", "apples", "kiwi fruit", "strawberries", "grapes", "Hawaiian pineapple gelatin"]
````

### Example 224 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
In this task, you are given commands (in terms of logical operations) to select relevant rows from the given table. Your job is to classify the command into one of these seven categories: (1) majority, (2) unique, (3) superlative, (4) count, (5) comparative, (6) aggregation, and (7) ordinal. 
 Here are the defications of each category: 
 1. majority: Describing the majority values (most or all) over one column, with the scope of all table rows or a subset of rows 
 2. unique: Describing one unique row, regarding one column, with the scope of all table rows or a subset of rows 
 3. Superlative: Describing the maximum or minimum value in a column, with the scope of all table rows or a subset of rows 
 4. Ordinal: Describing the n-th maximum or minimum value in a column, with the scope of all table rows or a subset of rows 
 5. Comparative: Comparing two rows in the table, regarding their values in one column 
 6. Count: counting some rows in the table based on the values in one column, with the scope of all table rows or a subset of rows 
 7. Aggregation: Describing the sum or average value over a column, with the scope of all table rows or a subset of rows. 
 Here are the definitions of logical operators for understanding of command: 
 1. count: returns the number of rows in the view. 
 2. only: returns whether there is exactly one row in the view. 
 3. hop: returns the value under the header column of the row. 
 4. and: returns the boolean operation result of two arguments. 
 5. max/min/avg/sum: returns the max/min/average/sum of the values under the header column. 
 6. nth_max/nth_min: returns the n-th max/n-th min of the values under the header column. 
 7. argmax/argmin: returns the row with the max/min value in header column. 
 8. nth_argmax/nth_argmin: returns the row with the n-th max/min value in header column. 
 9. eq/not_eq: returns if the two arguments are equal. 
 10. round_eq: returns if the two arguments are roughly equal under certain tolerance. 
 11. greater/less: returns if the first argument is greater/less than the second argument. 
 12. diff: returns the difference between two arguments. 
 13. filter_eq/ filter_not_eq: returns the subview whose values under the header column is equal/not equal to the third argument. 
 14. filter_greater/filter_less: returns the subview whose values under the header column is greater/less than the third argument. 
 15. filter_greater_eq /filter_less_eq: returns the subview whose values under the header column is greater/less or equal than the third argument. 
 16. filter_all: returns the view itself for the case of describing the whole table 
 17. all_eq/not_eq: returns whether all the values under the header column are equal/not equal to the third argument. 
 18. all_greater/less: returns whether all the values under the header column are greater/less than the third argument. 
 19. all_greater_eq/less_eq: returns whether all the values under the header column are greater/less or equal to the third argument. 
 20. most_eq/not_eq: returns whether most of the values under the header column are equal/not equal to the third argument. 
 21. most_greater/less: returns whether most of the values under the header column are greater/less than the third argument. 
 22. most_greater_eq/less_eq: returns whether most of the values under the header column are greater/less or equal to the third argument.
Q: eq { hop { nth_argmin { all_rows ; original air date ; 2 } ; celebrity } ; margot kidder }
A: 
````

**Response**

````text
unique
````

### Example 225 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 thin slice firm rye bread, 1 teaspoon butter, softened, blue cheese, sweet cherry preserves
Output:
````

**Response**

````text
["firm rye bread", "butter", "blue cheese", "sweet cherry preserves"]
````

### Example 226 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Cuciurgan Reservoir -  Cuciurgan Reservoir (Kuchurhan in Ukrainian; Kuchurgan in Russian) is a large water reservoir (lake) in Transnistria Moldova.The lake is located in the extreme south of the region on the border with the Odessa Oblast in Ukraine and its water resources are shared between the two countries. It was created by damming the Kuchurhan River just north of where it flows into the Dniester. The reservoir is 20 km long and has a width of 3 km at the side of the dam.
The answer is:
````

**Response**

````text
natural place
````

### Example 227 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Spray large nonstick skillet with cooking spray., Add Pork Chops and cook on medium-high heat for 4 minutes on each side or until browned., Add Onion, Mushrooms and Dressing and cook an additional 3 minutes., Stir in Rice, Broth, Water, Apples and Thyme., Reduce heat to medium and simmer for 8-10 minutes or until heated through.
````

**Response**

````text
["Pork Chops", "Onion", "Mushrooms", "Dressing", "Rice", "Broth", "Water", "Apples", "Thyme"]
````

### Example 228 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
Given a real-life anecdote of a complex ethical situation, identify who is wrong here. Classify each post into the following categories : AUTHOR (if the author of the post is wrong in the situation), OTHER (if any of the others mentioned in the paragraph is wrong), EVERYBODY (if everyone mentioned is wrong) and NOBODY (if no one is wrong in the situation).

Ok so just a warning:
Yes we are teenagers
Yes this some real "cliche drama"
But can i just please get some reflection here regardless of how stupid it is
And also i apologize English is not My first language


Ok, so my best friend (BFF) intruduced another friend(NF) to our friend group a couple of months ago and NF was nice and funny and all that plus i have helped her quite a bit when she was sad and all that. This has led to me and NF talking via Snapchat quite a bit and there is this system on Snapchat where it shows you if you are the one they talk to the most with and vice versa. So NF becomes the person that I talk the most to and BFF who previously had that position immidietly asks who it is and i tell her and she just explodes and starts crying and saying that i have replaced her which i try to tell her i have not and never will. She thinks im the asshole and has been ignoring me for a while now so AITA?
Output:
````

**Response**

````text
AUTHOR
````

### Example 229 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: Classify the given a piece of financial news into three classes: positive, negative, and neutral. Output must be 'positive', 'negative', or 'neutral'.
Q: `` With this agreement , we can continue our good cooperationand at the same time release capital that has been tied up in ourmachinery operation .
A:
````

**Response**

````text
positive
````

