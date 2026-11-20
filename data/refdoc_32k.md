# Structured-Output Task Manual (32k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

Worked examples in this edition: 47.

### 2.2 Named-entity extraction

The input supplies a passage (for example a recipe's ingredient list or a news sentence) and asks for the entities of a stated type. The task is to return those entities, and only those, as a JSON list of strings copied from the passage.

Worked examples in this edition: 46.

### 2.3 Tabular output

The input asks for the answer as a table. The task is to return a table with the requested columns and one row per item.

Worked examples in this edition: 16.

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

### Example 2 — Named-entity extraction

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

### Example 3 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Information:  - The Silk Road or Silk Route was an ancient network of trade routes that were for centuries central to cultural interaction through regions of the Asian continent connecting the East and West from China to the Mediterranean Sea.  - The Norwegian School of Economics or NHH is a business school situated in Bergen, Norway. Opened in 1936 by King Haakon VII, it is Norway's oldest business school and has since its foundation been a leading Norwegian teaching and research institution in the fields of economics and business administration. The school celebrated its 75th anniversary in 2011.  - International trade is the exchange of capital, goods, and services across international borders or territories. It is the exchange of goods and services among nations of the world. In most countries, such trade represents a significant share of gross domestic product (GDP). While international trade has existed throughout history (for example Uttarapatha, Silk Road, Amber Road, salt roads), its economic, social, and political importance has been on the rise in recent centuries.  - Expert is defined differently in varying academic fields. Psychology defines an expert using superior performance; sociology considers that expertise is a label given to an individual by a group and is interested in the power held by experts; philosophy stresses the kind of knowledge held by experts but not novices. Informally, an expert is someone widely recognized as a reliable source of technique or skill whose faculty for judging or deciding rightly, justly, or wisely is accorded authority and status by peers or the public in a specific well-distinguished domain. An expert, more generally, is a person with extensive knowledge or ability based on research, experience, or occupation and in a particular area of study. Experts are called in for advice on their respective subject, but they do not always agree on the particulars of a field of study. An expert can be believed, by virtue of credential, training, education, profession, publication or experience, to have special knowledge of a subject beyond that of the average person, sufficient that others may officially (and legally) rely upon the individual's opinion. Historically, an expert was referred to as a sage (Sophos). The individual was usually a profound thinker distinguished for wisdom and sound judgment.  - Professor (commonly abbreviated as "prof.") is an academic rank at universities and other post-secondary education and research institutions in most countries. Literally, "professor" derives from Latin as a "person who professes" being usually an expert in arts or sciences, a teacher of the highest rank.  - Economics (, ) is a social science concerned with the factors that determine the production, distribution, and consumption of goods and services. The term "economics" comes from the Ancient Greek from (', pronounced "eekos", "house") and (', "custom" or "law"), hence "rules of the house (hold for good management)". 'Political economy' was the earlier name for the subject, but economists in the late 19th century suggested "economics" as a shorter term for "economic science" to establish itself as a separate discipline outside of political science and other social sciences.  - Jan Ingvald Meidell Haaland ( born February 18 , 1956 ) is the rector of the Norwegian School of Economics ( NHH ) . He succeeded Per Ivar Gjærum in August 2005 . Haaland is also professor of economics . His research has mainly focused on questions related to international trade . After growing up in Stavanger , Haaland was an educated siv.øk . from NHH in 1979 and continued on to receive a Doctor of Philosophy from the same institution in 1984 . In addition to working at NHH he has worked at the Organisation for Economic Co-operation and Development , the University of Cambridge and the University of Southampton . Most of his research is regarding international economics and trade , international politics , economic integration and multinational corporations . He is also an associate of the Centre for Economic Policy Research in London . Between 1999 and 2001 he was Dean of the Department of Economics and since 2002 has been a member of the board of NHH .  - Social science is a major category of academic disciplines, concerned with society and the relationships among individuals within a society. It in turn has many branches, each of which is considered a "social science". The main social sciences include economics, political science, human geography, demography, and sociology. In a wider sense, social science also includes some fields in the humanities such as anthropology, archaeology, jurisprudence, history, and linguistics. The term is also sometimes used to refer specifically to the field of sociology, the original 'science of society', established in the 19th century. A more detailed list of sub-disciplines within the social sciences can be found at Outline of social science.  - The Amber Road was an ancient trade route for the transfer of amber from coastal areas of the North Sea and the Baltic Sea to the Mediterranean Sea. Prehistoric trade routes between Northern and Southern Europe were defined by the amber trade. As an important raw material, sometimes dubbed "the gold of the north", amber was transported from the North Sea and Baltic Sea coasts overland by way of the Vistula and Dnieper rivers to Italy, Greece, the Black Sea, Syria and Egypt thousands of years ago, and long after.  - Ancient Greek includes the forms of Greek used in ancient Greece and the ancient world from around the 9th century BC to the 6th century AD. It is often roughly divided into the Archaic period (9th to 6th centuries BC), Classical period (5th and 4th centuries BC), and Hellenistic period (3rd century BC to the 6th century AD). It is antedated in the second millennium BC by Mycenaean Greek.    What object entity has the relation of 'country of citizenship' with the subject 'jan haaland'?   Choices: - academic  - china  - egypt  - greece  - italy  - norway  - teacher
Answer:
````

**Response**

````text
norway
````

### Example 4 — Tabular output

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

### Example 5 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Asphalt (1964 film) -  Asphalt (아스팔트) is a 1964 South Korean film directed by Kim Ki-young.
A:
````

**Response**

````text
film
````

### Example 6 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you are given music product reviews in English language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.
Problem:The greatest CD on earth ! . Hey guys,i think this is the best cd I ever hear.And the songs are sooooo cool! Oh,and I love Michael's-Voice,he is so cute !:
Solution:
````

**Response**

````text
POS
````

### Example 7 — Named-entity extraction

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

### Example 8 — Tabular output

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

### Example 9 — Named-entity extraction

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

### Example 10 — Tabular output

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
Problem:Table: ['Defendant', 'Arrested', 'Charge', 'Result', 'Sentence']. ['John Calvin Bartlett', 'December 11, 1955', 'Infamous crimes against nature', 'Pleaded guilty', 'Six years of probation.']. ['Charles Brokaw', 'October 31, 1955', 'Lewd conduct with a minor', 'Pleaded guilty', 'Six months in prison plus probation.']. ['Vernon Cassel', 'October 31, 1955', 'Infamous crimes against nature', 'Pleaded guilty', 'Ten years in prison']. ['Ralph Cooper', 'October 31, 1955', 'Lewd conduct with a minor', 'Pleaded guilty', 'Life imprisonment. Served nine years.']. ['Melvin Dir', 'January 7, 1956', 'Lewd conduct with a minor', 'Pleaded guilty', 'Five years in prison, suspended. Later violates probation and is sentenced to seven years.']. ['Charles Herbert Gordon', 'December 11, 1955', 'Lewd and lascivious conduct', 'Pleaded guilty', '15 years in prison']. ['Gordon Larsen', 'December 11, 1955', 'Infamous crimes against nature', 'Tried, found guilty', 'Five years in prison']. ['Paris Martin', 'December 11, 1955', 'Infamous crimes against nature', 'Tried, found not guilty', 'None']. ['Joe Moore', 'November 14, 1955', 'Infamous crimes against nature', 'Pleaded guilty', 'Seven years in prison. Loses appeal to the Idaho Supreme Court.']. ['Charles Pruett', 'December 11, 1955', 'Infamous crimes against nature', 'Pleaded guilty', 'Five years in prison']. ['Reginald Shaffer', 'December 11, 1955', 'Infamous crimes against nature', 'Pleaded guilty', '15 years in prison']. ['Willard Wilson', 'December 11, 1955', 'Infamous crimes against nature', 'Pleaded guilty', 'Five years in prison. Loses appeal to the Idaho Supreme Court.']. Question:who are all the defendants?
Solution:
````

**Response**

````text
Part 1: Task
Definition: Write an incorrect answer to the question based on the information in the table.

Part 2: Key Part
Usage: Provide an incorrect answer to the question "who are all the defendants?" based on the information in the table.

Incorrect Answer: There are no defendants in the table. 

Explanation: This answer is incorrect because there are clearly defendants listed in the table with their names mentioned in the first column.
````

### Example 11 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 1/4 cups Cubed Lardons Or Bacon, 1/3 cups Finely Diced Carrots, 1/4 cups Finely Diced Celery, 1/4 cups Finely Diced Red Onion, 1/2 cups Finely Chopped Leek, 3/4 cups Finely Chopped Mushrooms, 2 sprigs Fresh Thyme, 2 teaspoons Bacon Fat Or Oil (if Needed), 1 cup Dried Green Split Peas, Unsoaked, 6-1/2 cups Water (plus More If Desired), Salt And Pepper, to taste
A:
````

**Response**

````text
["Cubed Lardons Or Bacon", "Finely Diced Carrots", "Finely Diced Celery", "Finely Diced Red Onion", "Finely Chopped Leek", "Finely Chopped Mushrooms", "Fresh Thyme", "Bacon Fat Or Oil", "Dried Green Split Peas", "Water"]
````

### Example 12 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Instructions: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: threat and non-threat. Threat is a statement that someone will be hurt or harmed, especially if the person does not do something in particular.
Input: Comment: Like I said never owned  condo did you?
Output:
````

**Response**

````text
non-threat
````

### Example 13 — Tabular output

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

### Example 14 — Named-entity extraction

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

### Example 15 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.

Comment: Sure thing gadabout. Just put that sad face when you can't discredit my claim. God forbid you have to agree with someone on the opposite spectrum as you. How tolerant of you goofs. Discredit the claim that war is more profitable then peace. Give it a whirl not a pathetic sad face.

````

**Response**

````text
non-identity-attack
````

### Example 16 — Tabular output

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

### Example 17 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Melt cheese and butter; add crab meat and mushrooms. Spoon on quartered muffins. Place under broiler until slightly browned.
A:
````

**Response**

````text
["Cheese", "Butter", "Crab meat", "Mushrooms", "Muffins"]
````

### Example 18 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Paper (film) -  Paper (Turkish: Kağıt) is a 2010 Turkish comedy-drama film directed by Sinan Çetin which tells the story of a young director trying to make his first film. The film which went on nationwide general release across Turkey on January 14 2011 (2011-01-14) was premiered in competition at the 47th International Antalya Golden Orange Film Festival (October 9–14 2010).
Answer:
````

**Response**

````text
film
````

### Example 19 — Tabular output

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

### Example 20 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

3 cups Low Sodium Chicken Stock, 1/2 teaspoons Sea Salt, 1 teaspoon Pepper, 1 cup Polenta (corn Grits), 1/2 cups Grated Parmesan, 1 Tablespoon Olive Oil, 1/4 cups Shredded Parmesan
````

**Response**

````text
["Low Sodium Chicken Stock", "Sea Salt", "Pepper", "Polenta", "Grated Parmesan", "Olive Oil", "Shredded Parmesan"]
````

### Example 21 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.

The goblins now had their army completely surrounded.

````

**Response**

````text
Plural
````

### Example 22 — Tabular output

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

### Example 23 — Named-entity extraction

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

### Example 24 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Theresa Abed -  Theresa Abed is a Democratic member of the Michigan House of Representatives serving since 2013. Abed previously served on the Eaton County Commission and has a background as a social worker.
Answer:
````

**Response**

````text
office holder
````

### Example 25 — Tabular output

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

### Example 26 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Cook broccoli following directions on box., Drain broccoli and add the rest of the ingredients., Stir until mixed well., Pour into a greased 8 x 8-inch pan., Bake for 20 to 25 minutes at 400°. (Test for doneness in the middle.), Cool and cut into squares.

````

**Response**

````text
["Broccoli", "Rest of the ingredients"]
````

### Example 27 — Classification into given labels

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

@ohminotaur giiirrrl you popular with... me.. too? i got nothing witty 

````

**Response**

````text
positive
````

### Example 28 — Tabular output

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

### Example 29 — Named-entity extraction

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

### Example 30 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a review of movie. Your task is to classify given movie review into two categories: 1) positive, and 2) negative based on its content.

Seriously crappy movie.First off, the movie starts with a cop and his partner parked outside of a warehouse/furniture store. The "bad" cop takes a girl, which they had pulled over, into the warehouse's attic, while the newbie cop sits outside and ponders what could be happening up there. The "bad" cop eventually returns with a heavy duffel bag, and the newbie cop doesn't think there are any problems, but he still wonders what was in the bag, so he asks, gets a bullshit response, and then he thinks everything is OK (for now).The "bad" cop repeats this process, and even once with a tit scene (made it slightly better). But eventually people start to catch on, which took awhile considering how f***ing obvious it was. One girl gets a voodoo curse placed on her just in case she dies, like ya do. Now, the "bad" cop eventually kills this magically protected bitch, and then he gets rid of the duffel-bagged body.Since she had the oogey-boogey magic put on her, she comes back with lots of eye-shadow on, which is supposed to indicate that she may be a zombie... also, the magic curse causes all of the other girls to become "eye-shadow monsters". Some of the girls meet up with a dude, who is apparently a currency specialist, and he offers them a ride (they look normal to him apparently). But when the girls see other people, such as the one girls husband, he freaks out because she is hideous (some people freak out, but others don't even notice).... massive plot hole.So, to wrap it up, the eye-shadow monsters kill the "bad" cop, who in turn ends up becoming a zombie in the last scene. It was as though they were trying to prep us for a sequel! Like anyone would want to see part 2 of this cow dropping.

````

**Response**

````text
negative
````

### Example 31 — Tabular output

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

### Example 32 — Named-entity extraction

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

### Example 33 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You are given a news article headline from BBC Yoruba and your task is to classify it into one of the following categories:  Africa, Entertainment, Health, Nigeria, Politics, Sport, or World.

CAN rọ ìjọba àpapọ láti tú àwọn òǹdè Boko Haram silẹ̀
````

**Response**

````text
Nigeria
````

### Example 34 — Tabular output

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

### Example 35 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 1/2 Hass avocadoes, 3/4 cup lemon juice, 1/2 onion, finely chopped, 1 1/2 tomatoes, finely chopped, 1 bunch cilantro, finely chopped, 1/4 lb Cotija cheese, 1 pinch salt, 1 pinch pepper, chile serrano pepper (optional), mango (optional), pomegranate (optional), chicatana ants (optional), maguey worms for guacamole (optional)

````

**Response**

````text
["Hass avocadoes", "lemon juice", "onion", "tomatoes", "cilantro", "Cotija cheese", "salt", "pepper", "chile serrano pepper", "mango", "pomegranate", "chicatana ants", "maguey worms for guacamole"]
````

### Example 36 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task you are given a statement and an explanation giving you further knowledge about an entity in the statement. You must judge whether the statement is true or false based on the explanation. Label an instance as "True" if the explanation confirms the statement or doesn't disprove it. Label an instance as "False" if the explanation disproves the statement. The statement and explanation are separated by a newline character.
Q: Many who love the Star Trek series also revere Gene Roddenberry.
Gene Roddenberry, the creator of Star Trek, is revered by many who love the classic TV series.
A:
````

**Response**

````text
True
````

### Example 37 — Tabular output

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Definition: In this task you are given data in tabular format and a question. Write an **incorrect** ansswer to this question based on the information in the table.
Input: Table: ['Ethnicity', 'Islam', 'Christianity', 'Judaism', 'Buddhism', 'Other', 'None / Atheism', 'n/a']. ['TOTALS', '70.20%', '26.32%', '0.03%', '0.09%', '0.02%', '2.82%', '0.51%']. ['Kazakh', '98.34%', '0.39%', '0.02%', '0.01%', '0.02%', '0.98%', '0.26%']. ['Russian', '1.43%', '91.64%', '0.04%', '0.02%', '0.03%', '6.09%', '0.75%']. ['Uzbek', '99.05%', '0.39%', '0.01%', '0.01%', '0.02%', '0.37%', '0.16%']. ['Ukrainian', '0.94%', '90.74%', '0.03%', '0.01%', '0.02%', '7.31%', '0.94%']. ['Uyghur', '98.35%', '0.51%', '0.02%', '0.01%', '0.03%', '0.61%', '0.47%']. ['Tatar', '79.57%', '10.24%', '0.02%', '0.03%', '0.06%', '8.11%', '1.97%']. ['German', '1.58%', '81.59%', '0.05%', '0.04%', '0.11%', '13.96%', '2.68%']. ['Korean', '5.24%', '49.35%', '0.21%', '11.40%', '0.14%', '28.51%', '5.16%']. ['Turkish', '99.13%', '0.30%', '0.01%', '0.01%', '0.02%', '0.33%', '0.21%']. ['Azeri', '94.81%', '2.51%', '0.02%', '0.02%', '0.03%', '1.86%', '0.76%']. ['Belorussian', '0.79%', '90.16%', '0.04%', '0.01%', '0.03%', '7.82%', '1.15%']. ['Dungan', '98.93%', '0.37%', '0.01%', '0.03%', '0.04%', '0.34%', '0.28%']. ['Kurdish', '98.28%', '0.53%', '0.03%', '0.02%', '0.02%', '0.74%', '0.38%']. ['Tajik', '97.78%', '0.91%', '0.01%', '0.02%', '0.08%', '0.85%', '0.35%']. ['Polish', '0.69%', '90.07%', '0.04%', '0.01%', '0.13%', '7.30%', '1.76%']. ['Chechen', '93.69%', '2.99%', '0.02%', '0.01%', '0.05%', '2.08%', '1.16%']. ['Kyrgyz', '96.67%', '0.89%', '0.03%', '0.03%', '0.02%', '1.51%', '0.86%']. ['Others', '34.69%', '52.32%', '0.82%', '0.91%', '0.13%', '8.44%', '2.69%']. Question:what are all the ethnicities?
Output:
````

**Response**

````text
The table does not provide information about all the ethnicities, so it is impossible to answer this question based on the given data.
````

### Example 38 — Named-entity extraction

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

### Example 39 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Q: Classify the given comment into 'Hope Speech' or 'Not Hope Speech'. A hope speech is defined as content that is encouraging, positive or supportive contents and talks about equality, diversity or inclusion
Omg ur story is same as mine thank you for you comment and thank you so much Danby for your presentation I finally feel like I can dedicate to engineering fully
A:
````

**Response**

````text
Hope Speech
````

### Example 40 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: Classify the given tweet into the three categories: (1) 'Hate Speech', (2) 'Offensive' and (3) 'Neither'. 'Hate Speech' is kind of a threating statement or sometimes include call for violence while 'offensive' statement just offensds someone. 'Neither' is when it doesn't fall into Hate Speech or Offensive category.
Problem:I'm in my bed like half asleep and stuff. But I really want that Oreo coffee coolatta.
Solution:
````

**Response**

````text
Neither
````

### Example 41 — Tabular output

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

### Example 42 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Definition: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Squeeze juice out of tomatoes before chopping., Cook all ingredients for several hrs to cook down to a thicker consistency., Stir often., Heat jars and lids., Pour salsa into jars and wipe top of jars clean before putting on flats and rings., Tighten down ring and set on towel to cold., Don't disturb for 24 hrs., If it did not seal, place in refrigerator., It can be reheated to try again.
Output:
````

**Response**

````text
["Tomatoes", "Salsa", "Jars", "Lids"]
````

### Example 43 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task your given two statements in Swahili. You must judge whether the second sentence is the cause or effect of the first one. Label the instances as "cause" or "effect" based on your judgment. The sentences are separated by a newline character.

Mwanamke alikaa sana bafuni.
Maji ya kukoga yalikuwa ya moto kidogo.
````

**Response**

````text
cause
````

### Example 44 — Tabular output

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

### Example 45 — Named-entity extraction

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

### Example 46 — Tabular output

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

### Example 47 — Named-entity extraction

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

### Example 48 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Tim Berry -  Tim Berry is an American politician who served as the State Auditor of Indiana from 2007 to 2013 resigning the post to become Chairman of the Indiana Republican Party. Berry has also previously served as the State Treasurer of Indiana from 1999 to 2007.

````

**Response**

````text
office holder
````

### Example 49 — Named-entity extraction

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

### Example 50 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Spizzico -  Spizzico is an Italian franchise quick-service pizza restaurant chain which belongs to the company Autogrill operating world-wide. There are currently 169 restaurants in Italy Greece Switzerland France and the USA.[citation needed] Typical locations include motorways airports railway stations high streets shopping malls and trade fairs. Often Spizzico restaurants share the same building with other fast food restaurant chains run by Autogrill.
The answer is:
````

**Response**

````text
company
````

### Example 51 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

In a very large stock or pasta pot, saute onions in olive oil until light brown, add garlic and pepper flakes, green pepper and salt, saute a few minutes longer., Add wine and reduce by half, add stock., Add potatoes and sausage, cook 10 minutes, until almost cooked through; add corn and herbs., Add seafood last, starting with items that take the longest to cook, shrimp should go into the pot last, cover pot tightly with lid after each seafood addition., Serve immediately from the pot, to retain the heat, large pasta dishes work best., Serve with plenty of hearty crusty bread, for mopping up the "soup".
Output:
````

**Response**

````text
["onions", "olive oil", "garlic", "pepper flakes", "green pepper", "salt", "wine", "stock", "potatoes", "sausage", "corn", "herbs", "seafood", "shrimp"]
````

### Example 52 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: Classify the relation of question with context to one of these categories: 1) award received, 2) based on, collection, 3) conflict, 4) constellation, 5) convicted of, 6) date of death, 7) director, 8) drafted by, 9) educated at, 10) medical condition, 11) military branch, 12) narrative location, 13) occupation, 14) original network, 15) parent company, 16) point in time, 17) production company, 18) residence, 19) series, 20) service entry, 21) sex or gender, 22) spouse, 23) standards body question.
Problem:Context : The Helmut Schmidt University (German: Helmut-Schmidt-Universität), located in Hamburg, Germany, is a German military educational establishment that was founded in 1973 at the initiative of the then-Federal Minister of Defence, Helmut Schmidt. 
Question : What year was the service entry date for Helmut Schmidt University?
Solution:
````

**Response**

````text
service entry
````

### Example 53 — Named-entity extraction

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

### Example 54 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task you are given a tweet and you must identify whether the tweet contains any offense or any form of (untargeted) profanity. Label the post as NOT if the post does not contain offense or profanity.  Non-offensive posts do not include any form of offense or profanity. label the post as OFFENSIVE if the post contains offensive language or a targeted (veiled or direct) offense.  Twitter user mentions were substituted by @USER and URLs have been substitute by URL.
Q: @USER @USER @USER you are a sexy perverse woman😍😍😍😋😋😋😉😉😈
A:
````

**Response**

````text
OFFENSIVE
````

### Example 55 — Named-entity extraction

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

### Example 56 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Instructions: In this task you are given a sentence. You must judge whether the main verb of the sentence is in present or past tense. Label the instances as "Present" or "Past" based on your judgment. If there is no verb in the given text, answer "Present".
Input: White hot spasms lanced through her belly again and again.
Output:
````

**Response**

````text
Past
````

### Example 57 — Named-entity extraction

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

### Example 58 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. French frigate Topaze (1805) -  The Topaze was a Gloire class 44-gun frigate of the French Navy. The British captured her in 1809 and she the served with the Royal Navy under the name Alcmene until she was broken up in 1816.
The answer is:
````

**Response**

````text
mean of transportation
````

### Example 59 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:1 tbsp oil, 1 None onion, peeled and chopped, 4 cloves garlic, peeled and chopped, 3 x 14 oz cans lima beans, drained and rinsed, 2 x 14 oz cans chopped tomatoes, 1 lb chorizo, sliced, None None Pinch of sugar, 1 tbsp fresh flat-leaf parsley, finely chopped and some for garnish
Solution:
````

**Response**

````text
["oil", "onion", "garlic", "lima beans", "chopped tomatoes", "chorizo", "sugar", "fresh flat-leaf parsley"]
````

### Example 60 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Charles Gurney Seymour -  The Honourable Charles Gurney Seymour 1st Viscount Seymour of the Downs is a fictional character in the political novel First Among Equals by Jeffrey Archer. When the novel was first published in the United States the character's name was altered to Charles Gurney Hampton.He is the second son of the Earl of Bridgewater.
Answer:
````

**Response**

````text
written work
````

### Example 61 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:1 3/4 sticks margarine, 1 box brown sugar, 3 eggs, 2 3/4 c. plain flour, 1 1/2 tsp. baking powder, 1 tsp. salt, 1 (6 oz.) pkg. chocolate bits, 1 c. chopped nuts
Solution:
````

**Response**

````text
["Margarine", "Brown sugar", "Eggs", "Plain flour", "Baking powder", "Salt", "Chocolate bits", "Chopped nuts"]
````

### Example 62 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. USS Galena (1862) -  USS Galena was a wooden-hulled broadside ironclad built for the United States Navy during the American Civil War. The ship was initially assigned to the North Atlantic Blockading Squadron and supported Union forces during the Peninsula Campaign in 1862. She was damaged during the Battle of Drewry's Bluff because her armor was too thin to prevent Confederate shots from penetrating.
Answer:
````

**Response**

````text
mean of transportation
````

### Example 63 — Named-entity extraction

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

### Example 64 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Teacher:In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.
Teacher: Now, understand the problem? Solve this instance: Context: oh ok. So they've proven the alleged allegations? I didn't know. Will they also be giving him back the millions he's donated?— Jill Scott (@missjillscott) November 30, 2014 Question: how much has been donated? Answer: millions
Student:
````

**Response**

````text
yes
````

### Example 65 — Named-entity extraction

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

### Example 66 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given a sentence. You must judge whether the object of the main clause is singular(like: apple) or plural(like: apartments). Label the instances as "Singular" or "Plural" based on your judgment.

Hugh passed the receiver back to the Brazilian sergeant.

````

**Response**

````text
Singular
````

### Example 67 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Place the cream and butter in a saucepan and heat over medium heat., Once all the butter is melted, add the Parmesan cheese., Stir the cheese., in with a whisk until it is well incorporated., Bring to a simmer and cook over medium-low heat for 5 minutes., Add in the vinegar, salt, pepper, and nutmeg (if desired)., Stir well., Taste, and add more salt and pepper if desired.

````

**Response**

````text
["cream", "butter", "Parmesan cheese", "vinegar", "salt", "pepper", "nutmeg"]
````

### Example 68 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Monoplex nicobaricus -  Monoplex nicobaricus common name Nicobar hairy triton is a species of medium-sized predatory sea snail a tropical marine gastropod mollusc in the family Ranellidae the tritons.
Answer:
````

**Response**

````text
animal
````

### Example 69 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 3 Tbsp. margarine, 1 medium onion, chopped, 5 c. chicken broth, 1 tsp. salt, dash of fresh ground pepper, 1 lb. can pumpkin, 1/2 c. heavy cream
Output:
````

**Response**

````text
["Margarine", "Onion", "Chicken broth", "Salt", "Pepper", "Pumpkin", "Heavy cream"]
````

### Example 70 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. 150 California Street -  150 California Street is a 24-story 101 m (331 ft) office tower skyscraper completed in 2000 on California Street in the financial district of San Francisco California. In 2002 the AIA San Francisco and The San Francisco Business Times honored its designers with the 2002 Honor Award for Architecture.

````

**Response**

````text
building
````

### Example 71 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 4 pork chops, about 3/4 inch thick, 3 tablespoons olive oil, salt & pepper, 8 -12 leaves fresh sage (or 1 tsp dried sage), 6 ripe apricots, halved and pitted
A: 
````

**Response**

````text
["pork chops", "olive oil", "salt", "pepper", "sage", "apricots"]
````

### Example 72 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task you are given a tweet. You must judge whether the author of the tweet is happy or not. Label the instances as "Happy" or "Not happy" based on your judgment.
Q: I saw those dreams dashed &amp;&amp; divided like a million stars in the night sky that I wished on over &amp;&amp; over again ~ sparkling &amp;&amp; broken.
A: 
````

**Response**

````text
Not happy
````

### Example 73 — Named-entity extraction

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

### Example 74 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Teacher:In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: toxic and non-toxic. Toxicity is defiend as anything that is rude, disrespectful, or unreasonable that would make someone want to leave a converation.
Teacher: Now, understand the problem? Solve this instance: Comment: Trump looks foolish already.
Student:
````

**Response**

````text
toxic
````

### Example 75 — Named-entity extraction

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

### Example 76 — Classification into given labels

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

### Example 77 — Named-entity extraction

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

### Example 78 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given a 'poster' sentence and a corresponding 'response' (often, from Facebook or Reddit)classify the sentiment of the given response into four categories: 1) Positive, 2) Negative, 3) Neutral, and 4) Mixed if it contains both positive and negative.
Q: Poster: For anybody who's still mad about it: an explanation.  Responser: I found your fictional dialogue very entertaining, and I've often thought that laughing at monstrosities makes them a whole lot smaller and less dangerous.
A: 
````

**Response**

````text
Mixed
````

### Example 79 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Soften yeast in lukewarm water., Scald milk; add shortening, sugar and salt., Cool to lukewarm; add 2 cups flour., Beat well; add softened yeast and eggs., Mix well., Add enough flour to make a soft dough; turn out on lightly floured board and knead until satiny., Place in greased bowl; cover and let rise until doubled. Punch down and let rest 10 minutes., Roll out to sheet about 5 inches wide and 1/2-inch thick., Brush with oleo and sprinkle with sugar and cinnamon which have been mixed together., Fold over in thirds., Roll out to 1/2-inch thick., Repeat, spreading with oleo and sprinkle with sugar and cinnamon., Fold again in thirds. Cut into thirds., Cut into strips 3/4-inch wide by 3 inches long. Twist dough strips by turning ends in opposite directions., Place on greased baking sheets., Let rise until doubled., Bake 20 to 25 minutes in a 350° oven., Yield:, 2 dozen.
A:
````

**Response**

````text
["Yeast", "Lukewarm water", "Milk", "Shortening", "Sugar", "Salt", "Flour", "Eggs", "Cinnamon", "Oleo"]
````

### Example 80 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Vinyl Cafe Diaries -  Vinyl Cafe Diaries (2003) is Stuart McLean's fourth volume of stories that first aired on the CBC Radio program The Vinyl Cafe.
A:
````

**Response**

````text
written work
````

### Example 81 — Named-entity extraction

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

### Example 82 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task you are given a statement and an explanation giving you further knowledge about an entity in the statement. You must judge whether the statement is true or false based on the explanation. Label an instance as "True" if the explanation confirms the statement or doesn't disprove it. Label an instance as "False" if the explanation disproves the statement. The statement and explanation are separated by a newline character.
Teacher: Now, understand the problem? Solve this instance: Herpes simplex virus created as a complex virus.
This is not how it is
Student:
````

**Response**

````text
True
````

### Example 83 — Named-entity extraction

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

### Example 84 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
In this task, you are given a text from tweets. Your task is to classify given tweet text into two categories: 1) positive, and 2) negative based on its content.

@AlvaFarrow Thanks for the follow back 
````

**Response**

````text
positive
````

### Example 85 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Teacher:In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: 2 lb. halibut fillet, 1/2 c. salad oil, 1 tsp. salt and pepper, 1 clove garlic, minced, 1 c. grated Cheddar cheese, 1 c. dry bread crumbs
Student:
````

**Response**

````text
["halibut fillet", "salad oil", "salt", "pepper", "garlic", "Cheddar cheese", "bread crumbs"]
````

### Example 86 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Lancaster Arts Hotel -  The Lancaster Arts Hotel is a hotel in Lancaster Pennsylvania housed in a historic tobacco warehouse.Originally the hotel site was built in the 1880s as a tobacco warehouse and was used that way until 1945. It then was used by a paper and twine business as well as an electronics business before being transformed into the hotel. The hotel is listed on the National Register of Historic Places as a contributing property to the Harrisburg Avenue Tobacco Historic District.
A:
````

**Response**

````text
building
````

### Example 87 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1/4 pound dried apricot halves, 1/4 pound dried figs, 1/3 cup golden raisins, 1/2 cup apple juice, 1 cup chicken broth, low sodium, 4 fresh sage leaves, 2 tablespoons butter, 1 teaspoon ground ginger, 2 garlic cloves, 1 tablespoon lemon juice, Salt and pepper, to taste, 3 pounds pork loin, boneless, Vegetable oil, Fresh herbs, such as parsley, sage, rosemary and thyme

````

**Response**

````text
["dried apricot halves", "dried figs", "golden raisins", "apple juice", "chicken broth", "fresh sage leaves", "butter", "ground ginger", "garlic cloves", "lemon juice", "Salt and pepper", "pork loin", "Vegetable oil", "Fresh herbs"]
````

### Example 88 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task you are given a sentence with one coordinating conjunction (for, and, nor, but, or, yet, and so). You must judge whether the order of two coordinated clausal conjoints have been inverted or not. Inversion would result in the sentence sounding unnatural. Label the instances as "Original" or "Inversion" based on your judgment.
Q: I pushed at them and they obeyed me willingly .
A: 
````

**Response**

````text
Original
````

### Example 89 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

In a large bowl, mix the five-spice powder, curry, turmeric, sugar, soy sauce, lemongrass, garlic, pepper and salt., Add the beef and pork and mix well., Set aside to marinate for 30 minutes., Meanwhile, bring a kettle half full of water to a boil., Place the mint in a mesh strainer and dip the strainer into the boiling water for 30 seconds., Immediately plunge the leaves into a bowl of cold water., Bring the water back to a boil and add the spinach., Cook for 30 seconds, or until just wilted and bright green., Immediately drain the leaves and plunge them into a bowl of cold water., When the spinach and mint are cool, drain and pat dry with paper towels., Preheat the broiler., Form the meat into balls a little smaller than golf balls., (You should have about 32.), Elongate the balls slightly into football shapes., Press 5 or 6 mint leaves over the surface of each piece and wrap in a spinach leaf., Lightly oil a baking sheet, place the wrapped meat on it and broil until the leaves are evenly browned and the meat is cooked through, 6 to 7 minutes., Serve hot with spicy star-fruit salad (see recipe).
Output:
````

**Response**

````text
["Five-spice powder", "Curry", "Turmeric", "Sugar", "Soy sauce", "Lemongrass", "Garlic", "Pepper", "Salt", "Beef", "Pork", "Water", "Mint", "Spinach", "Paper towels", "Oil", "Spicy star-fruit salad"]
````

### Example 90 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Hyaloplaga -  Hyaloplaga is a genus of moths of the Crambidae family.
Answer:
````

**Response**

````text
animal
````

### Example 91 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Saute the onion, garlic, mixed dried herbs and diced pancetta in the olive oil until the pancetta is cripsy and the mushrooms and onion are softened and browning slightly., Add the sherry and boil until reduced by around half., Turn the heat off and let it cool until just WARM but no longer boiling hot and stir in the cream cheese until the sauce is well mixed and takes on a nice creamy consistency., Serve warm over pasta. Can also be chilled and reheated if not needed immediately.
Output:
````

**Response**

````text
["onion", "garlic", "mixed dried herbs", "pancetta", "olive oil", "mushrooms", "sherry", "cream cheese", "pasta"]
````

### Example 92 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: sexual-explicit and non-sexual-explicit. A comment is considered sexual-explicit if it explicitly portrays sexual matters.

Comment: don young is a bought and paid for corrupt ass hole! do us a favor and quit ,we don't need people like you in office
````

**Response**

````text
non-sexual-explicit
````

### Example 93 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Pour boiling water and soda over the dates and set aside. Cream together the oleo and sugar., Add the vanilla and egg; beat well., Add the flour and mix., Pour dates and water mixture over and mix together., Bake at 350° for 45 to 50 minutes., Makes 3 small size loaves.
Output:
````

**Response**

````text
["dates", "oleo", "sugar", "vanilla", "egg", "flour", "soda"]
````

### Example 94 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Instructions: Classify the given a piece of financial news into three classes: positive, negative, and neutral. Output must be 'positive', 'negative', or 'neutral'.
Input: `` Nokia is just interested in bring Nokia to the market . ''
Output:
````

**Response**

````text
neutral
````

### Example 95 — Named-entity extraction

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

### Example 96 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given sentences from movie reviews. The task is to classify a sentence as "POS" if the sentiment of the sentence is positive or as "NEG" if the sentiment of the sentence is negative
Problem:Worth catching for Griffiths ' warm and winning central performance .
Solution:
````

**Response**

````text
POS
````

### Example 97 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Heat oven to 425., Sprinkle bacon, cheese and onion in bottom of pie crust., Beat eggs slightly and pour whipping cream, salt and sugar into eggs., Pour egg mixture into pie pan., Bake 15 minutes., Reduce oven temperature to 300 and bake additional 30 minutes., Let stand for 10 minutes before cutting.
A:
````

**Response**

````text
["bacon", "cheese", "onion", "pie crust", "eggs", "whipping cream", "salt", "sugar"]
````

### Example 98 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Definition: In this task your given two statements in Indonesian. You must judge whether the second sentence is the cause or effect of the first one. Label the instances as "cause" or "effect" based on your judgment. The sentences are separated by a newline character.
Input: Saya tidak jawab panggilan telepon pacar saya.
Saya telpon dia balik.
Output:
````

**Response**

````text
effect
````

### Example 99 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1 pkg. frozen chopped broccoli, thawed and drained, 1 c. sour cream, 1 c. mayonnaise, 1 tsp. Greek seasoning, 1 tsp. Worcestershire sauce, 1/4 c. chopped green onions, 3 stalks celery, chopped, 1 tsp. lemon juice
Output:
````

**Response**

````text
["broccoli", "sour cream", "mayonnaise", "Greek seasoning", "Worcestershire sauce", "green onions", "celery", "lemon juice"]
````

### Example 100 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Andy De Bont -  Andy De Bont (born 7 February 1974) is an English former footballer who played as a goalkeeper. He played in the Football League for both Hartlepool and Hereford United.
Answer:
````

**Response**

````text
athlete
````

### Example 101 — Named-entity extraction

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

### Example 102 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the task definition and input, reply with output. Read the given query and classify it as a 'Good' or 'Bad' query depending on how well the query is formed, 'Bad' being the expected output for a not so well formed query and 'Good' being the expected output for a well formed query. A query may be wrong based on common sense or general facts, but if it is well formed, you should answer with Good.

What is the worlds record for the longest paper chain ?

````

**Response**

````text
Good
````

### Example 103 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Problem:2 doz. large shelled oysters, 2 c. milk, 2 pats butter, 1/8 c. celery, chopped very fine, paprika, salt and red pepper to taste, 2 (1/2-inch thick) slices of boiled potatoes
Solution:
````

**Response**

````text
["Large shelled oysters", "Milk", "Butter", "Celery", "Paprika", "Salt", "Red pepper", "Boiled potatoes"]
````

### Example 104 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given a sentence. You must judge whether a single noun or verb has been replaced with another word with the same part of speech. The inversion would result in the sentence sounding unnatural, So unnatural sentences will be considered changed. Label the instances as "Original" or "Changed" based on your judgment.

If you bring up the subject of symbols among a lot of specifics , you can expect a certain amount of debate about what they mean .
Output:
````

**Response**

````text
Original
````

### Example 105 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Slice beef very thin across the grain., Brown and simmer until tender (1/2 hour to 1 1/2 hours)., Add sour cream, seasonings and mushrooms., Heat., Sprinkle with paprika., Serve over rice. Serves 4.
A: 
````

**Response**

````text
["beef", "sour cream", "seasonings", "mushrooms", "paprika", "rice"]
````

### Example 106 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Definition: In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into four classes: Religious, Political, Geopolitical and Personal depending on the topic.
Input: তারপরও নরেন্দ্র মোদী মহাভারতে সিংহ পরুষ।
Output:
````

**Response**

````text
Political
````

### Example 107 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Combine cranberries and sugar., Set aside., Dissolve Jell-O in hot water., Add juice and chill until partially set., Add remaining ingredients., Chill until set.
A:
````

**Response**

````text
["cranberries", "sugar", "Jell-O", "hot water", "juice", "remaining ingredients"]
````

### Example 108 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you are given a text from tweets. Your task is to classify given tweet text into two categories: 1) positive, and 2) negative based on its content.
@vickytcobra Voted  And you're 12th place! &lt;3
A:
````

**Response**

````text
positive
````

### Example 109 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Detailed Instructions: In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.
Problem:A little tremor of hope and excitement went through me.
Solution:
````

**Response**

````text
Singular
````

