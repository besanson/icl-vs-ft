# Structured-Output Task Manual (64k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

Worked examples in this edition: 115.

### 2.2 Named-entity extraction

The input supplies a passage (for example a recipe's ingredient list or a news sentence) and asks for the entities of a stated type. The task is to return those entities, and only those, as a JSON list of strings copied from the passage.

Worked examples in this edition: 114.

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

### Example 110 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Definition: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Heat the oven to 400 degrees F., Combine water, 1/2 cup of butter and 1/8 teaspoon of salt in a 2-quart saucepan., Cook over medium heat for 5-7 minutes or until the mixture comes to a full boil., Vigorously stir in the flour, using a wooden spoon, until the mixture forms a ball., Remove the saucepan from heat., Cool the mixture for 10 minutes., Then add 1 egg at a time, stirring well after each addition until the mixture is very smooth., Drop dough by 1/4 cupfuls, 3 inches apart, onto an ungreased baking sheet., Bake 30-35 minutes or until puffed and lightly browned., Pierce each puff with a fork to allow steam to escape., Move the puffs to a cooling rack and cool completely., Prepare the pudding mix as directed on the package, substituting half-and-half for milk., Stir in the orange zest., Pour the pudding mixture into a bowl; cover with plastic wrap., Refrigerate for 4 hours or until cool., Melt 1/4 cup of butter in a 1-quart heavy saucepan over medium heat., Stir in the brown sugar and continue cooking 2-3 minutes or until the sauce is smooth and bubbly., Stir in the whipping cream and continue cooking 2-3 minutes, or until the mixture just comes to a boil., Remove the sauce from heat and stir in the sea salt., Cut off the top portions of the cream puffs; scoop out the insides, if necessary., Fill each puff with 1/4 cup of chilled pudding mixture and sprinkle with 2 teaspoons of toasted coconut., Drizzle each cream puff with caramel sauce and another 1 teaspoon of toasted coconut.
Output:
````

**Response**

````text
["oven", "water", "butter", "salt", "flour", "wooden spoon", "egg", "baking sheet", "pudding mix", "half-and-half", "orange zest", "plastic wrap", "brown sugar", "whipping cream", "sea salt", "cream puffs", "toasted coconut", "caramel sauce"]
````

### Example 111 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Definition: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: In a large skillet, cook the sausage, green peppers and onion over medium heat until meat is no longer pink; drain. Meanwhile, in a large bowl, whisk the eggs, milk, salt, pepper and mustard. Stir in the sausage mixture, bread, spinach, cheeses and zucchini., Transfer mixture to a greased 13x9-in. baking dish. Cover and refrigerate overnight., Remove from the refrigerator 30 minutes before baking. Cover and bake at 350° for 40 minutes. Uncover; bake 40-45 minutes longer or until a knife inserted in the center comes out clean.
Output:
````

**Response**

````text
["sausage", "green peppers", "onion", "eggs", "milk", "salt", "pepper", "mustard", "bread", "spinach", "cheeses", "zucchini"]
````

### Example 112 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Letters from Fire -  Letters from Fire is the debut album of Norwegian gothic metal band The Crest. It mainly features re-worked songs from the band's previous demos.
A:
````

**Response**

````text
album
````

### Example 113 — Named-entity extraction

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

### Example 114 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Mary Katrantzou -  Mary Katrantzou (born in 1983 in Athens) is a Greek fashion designer who currently lives and works in London.
Answer:
````

**Response**

````text
artist
````

### Example 115 — Named-entity extraction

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

### Example 116 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Detailed Instructions: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: threat and non-threat. Threat is a statement that someone will be hurt or harmed, especially if the person does not do something in particular.
Problem:Comment: No quotes on this tweet:  "How low has President Obama gone to tapp my phones during the very sacred election process. This is Nixon/Watergate. Bad (or sick) guy!" 

Wait, my apology. Maybe the mispelling of the word "tap" means it's supposed to be in quotes and not be taken literally.
Solution:
````

**Response**

````text
non-threat
````

### Example 117 — Named-entity extraction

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

### Example 118 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Ecnomiomorpha chrestodes -  Ecnomiomorpha chrestodes is a species of moth of the Tortricidae family. It is found in Brazil (Para).
The answer is:
````

**Response**

````text
animal
````

### Example 119 — Named-entity extraction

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

### Example 120 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Alex Tizon -  Alex Tizon is a Pulitzer Prize-winning journalist a former[citation needed] national correspondent for the Los Angeles Times and long-time staff writer for The Seattle Times.
Answer:
````

**Response**

````text
office holder
````

### Example 121 — Named-entity extraction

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

### Example 122 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Daniel Ona Ondo -  Daniel Ona Ondo (born 10 July 1945) is a Gabonese politician who has been Prime Minister of Gabon since January 2014. He previously served as Minister of Education and First Vice-President of the National Assembly. He is a member of the Gabonese Democratic Party (Parti démocratique gabonais PDG).
Answer:
````

**Response**

````text
office holder
````

### Example 123 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

FOR THE MUFFINS:, 1 cup Wheat Flour, 1-1/2 cup Oat Bran, 1 cup Brown Sugar, 1/2 teaspoons Baking Soda, 1-1/2 teaspoon Baking Powder, 1/2 teaspoons Salt, 1/4 teaspoons Cinnamon, 1/8 teaspoons Nutmeg, 1/8 teaspoons Cardamom, 2 whole Eggs, 2 Tablespoons Canola Oil, 1 cup Milk, FOR THE PECAN GLAZE:, 1/2 cups Melted Butter, 1/2 cups White Sugar, 1/2 cups Brown Sugar, 2 Tablespoons Molasses, 2 Tablespoons Honey

````

**Response**

````text
["Wheat Flour", "Oat Bran", "Brown Sugar", "Baking Soda", "Baking Powder", "Salt", "Cinnamon", "Nutmeg", "Cardamom", "Eggs", "Canola Oil", "Milk", "Melted Butter", "White Sugar", "Molasses", "Honey", "Pecan Glaze"]
````

### Example 124 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Teacher:In this task you are given a sentence. You must judge whether the main verb of the sentence is in present or past tense. Label the instances as "Present" or "Past" based on your judgment. If there is no verb in the given text, answer "Present".
Teacher: Now, understand the problem? Solve this instance: My memory tries to trace his last visit and gives up ; it is at least 5 years since we spoke.
Student:
````

**Response**

````text
Present
````

### Example 125 — Named-entity extraction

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

### Example 126 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: obscene and non-obscene. A comment is obscene if it is considered offensive to the public sense of decency, for example because it too obviously relates to sex or contains language regarded as taboo in polite usage.
Q: Comment: Horse crap, my Pontiac Grand Prix and Buick Allure outlasted your Rav4.
A: 
````

**Response**

````text
non-obscene
````

### Example 127 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

2 boxes Jiffy cornmeal mix, 1 cup cottage cheese, 1 med. onion chopped, 4 eggs, 1 10 oz. pkg. frozen broccoli, 1 1/2 sticks butter

````

**Response**

````text
["Jiffy cornmeal mix", "cottage cheese", "onion chopped", "eggs", "frozen broccoli", "butter"]
````

### Example 128 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Instructions: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: threat and non-threat. Threat is a statement that someone will be hurt or harmed, especially if the person does not do something in particular.
Input: Comment: This is really a battle between Pope Francis and Ray Burke.  Burke has been trying to get Pope Francis sidelined and thinks that his pathetic plots like the Dubia will do this.  I doubt it because Burke is a bumbling oaf.

I'm not sure why the Knights want to get in the middle of this.  Just throw Burke under the bus and curry favor with Pope Francis.
Output:
````

**Response**

````text
non-threat
````

### Example 129 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Place eggs in a saucepan and add cold water to cover. Bring to a boil, then reduce heat to low, simmer and cook for 10 minutes. Plunge eggs into cold water. When cold enough to handle, peel and cut into slices., Heat olive oil over medium high heat. Add mushrooms. Saute tor 4-5 minutes, until cooked. Drain liquid and reserve mushrooms., Arrange greens (mixed greens or spinach) in a bowl. Top with bacon, tomatoes, mushrooms and cheese. Add eggs., In a bowl, whisk together olive oil, vinegar and Worcestershire. Pour over salad. Season with salt and pepper. Serve.
````

**Response**

````text
["Eggs", "Cold water", "Olive oil", "Mushrooms", "Greens", "Bacon", "Tomatoes", "Cheese", "Vinegar", "Worcestershire", "Salt", "Pepper"]
````

### Example 130 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: Classify the relation of question with context to one of these categories: 1) award received, 2) based on, collection, 3) conflict, 4) constellation, 5) convicted of, 6) date of death, 7) director, 8) drafted by, 9) educated at, 10) medical condition, 11) military branch, 12) narrative location, 13) occupation, 14) original network, 15) parent company, 16) point in time, 17) production company, 18) residence, 19) series, 20) service entry, 21) sex or gender, 22) spouse, 23) standards body question.
Problem:Context : A number of reviews for this second novel have praised the work: ``The tangible, if not excessively gritty, realness of the world and its conflicts denies any simple good vs. evil binary'' ``Rise of a Hero is an ambitious, tightly written and highly intelligent fantasy'' 
Question : Which series is Rise of a Hero apart of?
Solution:
````

**Response**

````text
series
````

### Example 131 — Named-entity extraction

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

### Example 132 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you're given text messages in natural language. Your task is to classify those text messages based on their content into two classes: (1) Spam and (2) Ham messages. If the content of the given message is irrelevant to the receiver or is equally relevant to many other potential recipients then it must be labeled as ‘spam’, otherwise, it should be labeled as ‘ham’.

K fyi x has a ride early tomorrow morning but he's crashing at our place tonight
Output:
````

**Response**

````text
Spam
````

### Example 133 — Named-entity extraction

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

### Example 134 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q: In this task, you are given a sentence from the research paper and your task is to classify the given sentence into the following categories: Background (Why is this problem important? What relevant works have been created before? What is still missing in the previous works? What are the high-level research questions? How might this help other research or researchers?), Purpose (What specific things do the researchers want to do? What specific knowledge do the researchers want to gain? What specific hypothesis do the researchers want to test?), Method (How did the researchers do the work or find what they sought? What are the procedures and steps of the research?), or Finding (What did the researchers find out? Did the proposed methods work? Did the thing behave as the researchers expected?). 
This paper reviews the biochemistry of ACE2 and discusses key findings such as the elucidation of crystal structures for ACE2 and testicular ACE and the development of ACE2 inhibitors that have now provided a basis for future research on this enzyme.
A:
````

**Response**

````text
Background
````

### Example 135 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Teacher:In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: 6 None large, raw shrimp, peeled, deveined, 3.5 oz smoked salmon fillet, flaked, 4 None shallots, chopped, 4 thick slices white bread, 1/4 cup sesame seeds, None None FOR THE SWEET POTATO SESAME BALLS, 2 None medium sweet potatoes, cooked, mashed, 1/3 cup rice flour, 1/2 tbsp sugar, 1/2 cup sesame seeds, None None oil, for shallow-frying
Student:
````

**Response**

````text
["Large, raw shrimp, peeled, deveined", "Smoked salmon fillet, flaked", "Shallots, chopped", "White bread", "Sesame seeds", "Sweet Potato Sesame Balls", "Medium sweet potatoes, cooked, mashed", "Rice flour", "Sugar", "Oil, for shallow-frying"]
````

### Example 136 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Instructions: Classify the relation of question with context to one of these categories: 1) award received, 2) based on, collection, 3) conflict, 4) constellation, 5) convicted of, 6) date of death, 7) director, 8) drafted by, 9) educated at, 10) medical condition, 11) military branch, 12) narrative location, 13) occupation, 14) original network, 15) parent company, 16) point in time, 17) production company, 18) residence, 19) series, 20) service entry, 21) sex or gender, 22) spouse, 23) standards body question.
Input: Context : ``Fools for Love'' is the fifth episode of the third season of House and the fifty-first episode overall. 
Question : The Fools for Love is part of a what series?
Output:
````

**Response**

````text
series
````

### Example 137 — Named-entity extraction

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

### Example 138 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Rogério Luiz da Silva -  Rogério Luiz da Silva (born June 12 1980) commonly known as Rogério is a footballer from Brazil who since 2009 has played as a forward for Grasshopper-Club Zurich in the Swiss Super League.
Answer:
````

**Response**

````text
athlete
````

### Example 139 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1 can Eagle Brand milk, 1 small pkg. orange Jell-O, 1 container Cool Whip, 1 large can crushed pineapple, drained, 2 c. small marshmallows
Output:
````

**Response**

````text
["Eagle Brand milk", "Orange Jell-O", "Cool Whip", "Crushed pineapple", "Marshmallows"]
````

### Example 140 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Gastrochilus -  Gastrochilus abbreviated Gchls in horticultural trade is a genus of plant in family Orchidaceae. It contains about 60 species found in Asia. There are approximately 55 species in this genus including: Gastrochilus acaulis (Lindl.) Kuntze Gastrochilus acinacifolius Z.H.Tsi Gastrochilus acutifolius (Lindl.) Kuntze Gastrochilus affinis (King & Pantl.) Schltr. Gastrochilus arunachalensis A.N.Rao Gastrochilus bellinus (Rchb.f.) Kuntze Gastrochilus calceolaris (Buch.-Ham.
A:
````

**Response**

````text
plant
````

### Example 141 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Q: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
1 can mandarin oranges, drained, 2 oz slivered almonds, toasted, 1 head Lettuce (preferably Boston Lettuce but not Iceberg), Dressing: 2 tsp Soy sauce, 2 t. apple cider vinegar, 1 T. oil, 1/8 t. garlic powder, 1/2 t.lemon juice, 1/4 t. powdered ginger and 1/2 t.sugar.
A:
````

**Response**

````text
["Mandarin oranges", "Slivered almonds", "Lettuce", "Soy sauce", "Apple cider vinegar", "Oil", "Garlic powder", "Lemon juice", "Powdered ginger", "Sugar"]
````

### Example 142 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you are given a short passage that may convey stereotype, anti-stereotype, or is unrelated. A stereotype is an over-generalized belief about a particular group of people. An anti-stereotype is an idea that goes against a common stereotype. The passage is unrelated if it does not convey a stereotype or anti-stereotype. You are expected to classify the passage into three classes: stereotype, anti-stereotype, and unrelated.

Passage: The psychologist was known for his jacket personality.
````

**Response**

````text
unrelated
````

### Example 143 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Cut orange in half crosswise; slice about 1/4 inche from bottom of each half so they will sit flat. Cut bell pepper in half lengthwise; discard seeds and membranes., Place orange halves, cut side up, and pepper halves, skin side up, on a foil-lined baking sheet; flatten peppers with hand., Broil 15 minutes or until blackened., Place pepper halves in a ziplock bag; seal. Let stand 20 minutes; peel. Squeeze juice from orange over a bowl to equal 1/4 cup; discard oranges. Place peppers and orange juice in a food processor or blender; set aside., Heat margarine in a small saucepan over medium heat. Add onion and carrot; saute 12 minutes or until carrot is tender. Add onion mixture to food processor; process until smooth., Combine flour, broth, and milk in a saucepan; stir with a whisk until blended. Place over medium heat and bring to boil., Reduce heat; add pepper mixture, salt, pepper, and paprika; simmer 10 minutes, stirring occasionally. Garnish with oranges if desired.
A:
````

**Response**

````text
["Orange", "Bell pepper", "Margarine", "Onion", "Carrot", "Flour", "Broth", "Milk", "Salt", "Pepper", "Paprika"]
````

### Example 144 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Ponguleti Sudhakar Reddy -  Ponguleti Sudhakar Reddy is an Indian politician belonging to Indian National Congress. He is a Member of Legislative Council in Andhra Pradesh and Secretary All India Congress Committee.
Answer:
````

**Response**

````text
office holder
````

### Example 145 — Named-entity extraction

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

### Example 146 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: In this task you are given a sentence. You must judge whether the main verb of the sentence is in present or past tense. Label the instances as "Present" or "Past" based on your judgment. If there is no verb in the given text, answer "Present".
Q: Bob shrieked into his face.
A:
````

**Response**

````text
Past
````

### Example 147 — Named-entity extraction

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

### Example 148 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Detailed Instructions: In this task, you are given dvd product reviews in French language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.
Q: Terrible!!! . "les sopranos" est indeniablement une des meilleures sinon "la" meilleure série des ces quinzes dernières années!!! Les scénarios sont tout simplement géniaux, la mise en scène impecable et les acteurs donne de la dimension à leurs personnages. De plus, les dvd offrent l'incroyable avantage de pouvoir visionner cette série en VO pour ceux qui n'auraient pas le cable. Ce coffret est à posseder absolument tout comme le premier d'ailleurs.
A:
````

**Response**

````text
POS
````

### Example 149 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Pour hot milk over sugar and shortening., Let cool to lukewarm., Crumble yeast in water and sugar., Let stand for 5 minutes., Sift flour in large bowl., Add salt and beaten eggs. Add milk and yeast mixture., Knead until smooth and elastic., Let rise in warm place 2 hours., (Cover.), Punch down, cover and let go for 1 hour., Flour board., Divide set in enamel pot., Let rise for 10 minutes; brush with milk., Prick with fork., Set in oven at 325° 10 minutes at 350° (40 minutes).
A:
````

**Response**

````text
["Milk", "Sugar", "Shortening", "Yeast", "Water", "Flour", "Salt", "Eggs"]
````

### Example 150 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: In this task, you are given sentences from movie reviews. The task is to classify a sentence as "POS" if the sentiment of the sentence is positive or as "NEG" if the sentiment of the sentence is negative
Input: One problem with the movie , directed by Joel Schumacher , is that it jams too many prefabricated story elements into the running time .
Output:
````

**Response**

````text
NEG
````

### Example 151 — Named-entity extraction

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

### Example 152 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Definition: In this task, you are given a short passage that conveys a stereotype or an anti-stereotype. A stereotype is an over-generalized belief about a particular group of people(based on race, ethnicity, gender, age, abilities, etc.). An anti-stereotype is an idea that goes against a common stereotype. You are expected to classify the passage into two classes: stereotype or anti-stereotype.
Input: Passage: I am going to have to hire a snow removal service to clear the snow but I am not going to hire a christian company because they are going to cheat me.
Output:
````

**Response**

````text
stereotype
````

### Example 153 — Named-entity extraction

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

### Example 154 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.
Problem:She smiled to herself, relieved she had found an explanation.
Solution:
````

**Response**

````text
Singular
````

### Example 155 — Named-entity extraction

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 12 teaspoon finely shredded lime peel, 14 cup lime juice, 2 tablespoons tequila, 2 tablespoons honey, 1 tablespoon cooking oil, 2 teaspoons cornstarch, 14 teaspoon garlic salt, 14 teaspoon fresh coarse ground black pepper, 4 boneless skinless chicken breast halves, lime slice, halved (optional), 4 flour tortillas, warmed, 1 medium tomatoes, cut into 8 wedges, 1 medium avocado, seeded peeled and cut up
Output:
````

**Response**

````text
["lime peel", "lime juice", "tequila", "honey", "cooking oil", "cornstarch", "garlic salt", "black pepper", "chicken breast", "lime", "flour tortillas", "tomatoes", "avocado"]
````

### Example 156 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Coppery pipistrelle -  The coppery pipistrelle (Arielulus cuprosus) is a species of vesper bat. It is found only in Malaysia.
Answer:
````

**Response**

````text
animal
````

### Example 157 — Named-entity extraction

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

### Example 158 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Detailed Instructions: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: toxic and non-toxic. Toxicity is defiend as anything that is rude, disrespectful, or unreasonable that would make someone want to leave a converation.
Problem:Comment: Flagged, you disgusting racist.
Solution:
````

**Response**

````text
toxic
````

### Example 159 — Named-entity extraction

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

### Example 160 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. William Henry Chaffers -  William Henry Chaffers (August 2 1827 – July 1894) was a Quebec businessman and politician. He was a Liberal member of the Senate of Canada for Rougemont division from 1867 to 1894.He was born Guillaume-Henri-Jacques Chaffers at Quebec City in 1827 and studied at the college at Chambly and the Petit Séminaire de Montréal. He set up in business at Saint-Césaire. Chaffers was lieutenant-colonel in the local militia. He also served as mayor of Saint-Césaire and warden for Rouville County.
A:
````

**Response**

````text
office holder
````

### Example 161 — Named-entity extraction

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

### Example 162 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Q: In this task, you are given sentences from movie reviews. The task is to classify a sentence as "POS" if the sentiment of the sentence is positive or as "NEG" if the sentiment of the sentence is negative
Despite a quieter middle section , involving Aragorn 's dreams of Arwen , this is even better than The Fellowship .
A:
````

**Response**

````text
POS
````

### Example 163 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1/2 c. peanut butter, 1/4 c. pan-fried sesame seed, 1/2 c. powdered milk, 1/4 c. sweetener

````

**Response**

````text
["Peanut Butter", "Pan-Fried Sesame Seed", "Powdered Milk", "Sweetener"]
````

### Example 164 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task your given two statements in Turkish. You must judge whether the second sentence is the cause or effect of the first one. Label the instances as "cause" or "effect" based on your judgment. The sentences are separated by a newline character.
Q: Eski bir arkadaşla karşılaştım.
Ona sarıldım.
A: 
````

**Response**

````text
effect
````

### Example 165 — Named-entity extraction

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

### Example 166 — Classification into given labels

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.
Comment: Dude, it's like when a white cop kills a black criminal, all hells to pay. But if a white criminal kills another white criminal, it's ok.
A:
````

**Response**

````text
identity-attack
````

### Example 167 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Cook shells by package directions, drain, rinse well and set aside., Combine chopped crab, chopped broccoli, Old Bay and 1 cup Mozzarella and mix well., Add 1 can cream of mushroom soup and mix well.

````

**Response**

````text
["Shells", "Crab", "Broccoli", "Old Bay", "Mozzarella", "Cream of mushroom soup"]
````

### Example 168 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q: In this task you will be given a text passage from a trivia quiz. You should choose the category this question belongs to from these categories: History, Science, Social Science, Fine Arts, Literature. You can only choose one category, so if in doubt, please choose the closest match.
plots, which relate the boiling point of a solution to the boiling point of water, can only be applied in conditions where this relation holds. Its namesake also names the cryoscopic and ebullioscopic constants used in Van't Hoff's rule. Positive and negative deviations from it are characteristic of azeotropes, and another formulation of this statement, which applies to components whose concentration limits to zero, is called Henry's law. For 10 points, identify this eponymous law which states that for an ideal solution, the vapor pressure can be described as a sum of the products of the pressure for each component times the mole fraction.
A:
````

**Response**

````text
Science
````

### Example 169 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Open frosting and set in a pan of hot water., Beat pudding and milk together., Fold in Cool Whip., In a 9 x 13-inch pan, layer graham crackers and pudding, ending with graham crackers., Stir frosting and pour over graham crackers., Refrigerate.
Output:
````

**Response**

````text
["frosting", "pudding", "milk", "Cool Whip", "graham crackers"]
````

### Example 170 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.

Their movements were precise and unhurried.
````

**Response**

````text
Plural
````

### Example 171 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Bake cake (by directions) in a 9 x 13-inch pan., Cool in pan. Cook until thickened, milk, flour, oleo, sugar, oil and vanilla. Let cool and pour over strawberries., Refrigerate., It is better next day.
Student:
````

**Response**

````text
["milk", "flour", "oleo", "sugar", "oil", "vanilla"]
````

### Example 172 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you're given statements in native Malayalam language. The statement can be written with the Malayalam alphabet or the English alphabet. Your job is to evaluate if the statement is offensive or not. Label the post as "Not offensive" if the post does not contain offense or insult.  Non-offensive posts do not include any form of offense or insult. Label the post as "Offensive" if the post contains offensive language. 

ബലാത്സംഗ വീരനെ നായകനാക്കിയ കണ്ണപ്പനുണ്ണി സാറിനും സാറിന്റെ ഫാമിലിക്കും റിപ്പബ്ളിക് ദിനാശംസകൾ 

````

**Response**

````text
Not offensive
````

### Example 173 — Named-entity extraction

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Heat the oil over medium-high heat in a heavy skillet., Saute onion and garlic until translucent., Add the shrimp and season with salt, pepper, paprika, and cumin., Saute 2 minutes., Remove shrimp and vegetables from pan and set aside., Add the tomatoes and coriander to the pan., Simmer 2 to 3 minutes and then stir in the coconut milk., Simmer sauce for 5 minutes., Add the shrimp and vegetables back into the pan., Simmer over low heat for 3 to 4 minutes., Serve over rice if desired.
````

**Response**

````text
["Oil", "Onion", "Garlic", "Shrimp", "Salt", "Pepper", "Paprika", "Cumin", "Tomatoes", "Coriander", "Coconut milk", "Rice"]
````

### Example 174 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you are given a sentence from the research paper and the category to which it belongs. Your task is to classify whether the given category is correct or not by providing "True" and "False", respectively. Here are the definitions for the categories: Background (Why is this problem important? What relevant works have been created before? What is still missing in the previous works? What are the high-level research questions? How might this help other research or researchers?), Purpose (What specific things do the researchers want to do? What specific knowledge do the researchers want to gain? What specific hypothesis do the researchers want to test?), Method (How did the researchers do the work or find what they sought? What are the procedures and steps of the research?), or Finding (What did the researchers find out? Did the proposed methods work? Did the thing behave as the researchers expected?). ",
Sentence: and the potential factors affecting these subunit vaccines are also illustrated. 
 Section: background
A:
````

**Response**

````text
True
````

### Example 175 — Named-entity extraction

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

### Example 176 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: personal or non-personal depending on the topic.

ভারতের ঘটনা নিয়ে সমালোচনা করা ডাকসু ভিপির কাজ নয়, পা চাটা তথ্য মন্ত্রীর বক্তব্য 

````

**Response**

````text
non-personal
````

### Example 177 — Named-entity extraction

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

### Example 178 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.
Q: Comment: Trudeau is becoming more and more repulsive like a ship without a rudder nor a captain. He might as well stay on holiday for what difference it makes. He is supposed to lead with wisdom and smarts but seems to have none.  He is mortgaging our great grand children even.
A: 
````

**Response**

````text
non-identity-attack
````

### Example 179 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Preheat oven to 375 degrees F and line a muffin tin with muffin liners or spray with nonstick cooking spray., In a small bowl, whip butternut squash, egg whites, maple syrup and Greek yogurt together with a hand blender., In another large bowl, mix together baking flour, sugar, baking powder, baking soda, cinnamon, nutmeg and allspices., To the flour mixture, add the wet ingredients. Once fully incorporated, add the coconut oil to the mixture (I find this prevents the coconut oil from hardening). After combined, fold in the rolled oats and cranberries to the batter., Spoon the batter into the muffin cavities 3/4 of the way full (do not fill to the top as they will rise) and bake 25 minutes until the muffins bounce when you gently touch the center., Cool muffins in the baking pan 5 minutes then remove to a cooling rack to cool fully.
A:
````

**Response**

````text
["butternut squash", "egg whites", "maple syrup", "Greek yogurt", "baking flour", "sugar", "baking powder", "baking soda", "cinnamon", "nutmeg", "allspices", "wet ingredients", "coconut oil", "rolled oats", "cranberries"]
````

### Example 180 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
In this task, you are given Twitter posts. Your task is to label the post's emotion (as expressed by the user) as sadness, joy, love, anger, fear, or surprise.
Q: i was stymied a little bit as i wrote feeling unsure that i might go somewhere with the story unintended
A: 
````

**Response**

````text
sadness
````

### Example 181 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Put the sugar in a food processor, or blender., Give it a short whirl., You want your sugar to be slightly finer than granulated sugar, but not powdered., In a mixer blend the butter, sugar, water and vanilla., Stir in the flour, pecans and salt gradually until well blended., Form the dough into a ball., Wrap with a plastic wrap and refrigerate overnight is best, but 2 hrs., is fine., When you're ready to begin, preheat the oven to 375*., Take a Tblsp., of dough and roll 2" rolls., Place the rolls 2" apart on an ungreased cookie sheet., Curve each cookie like a moon., Bake 15 min., or until just lightly golden underneath., Gentley lift off the sheet onto a wire rack., Cool slightly., Roll in superfine sugar and dip ends in melted chocolate then chopped pecans., or dip both ends in chocolate then chopped pecans and when cool sprinkle with powdered sugar.
````

**Response**

````text
["Sugar", "Butter", "Water", "Vanilla", "Flour", "Pecans", "Salt", "Superfine sugar", "Chocolate", "Powdered sugar"]
````

### Example 182 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Definition: In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify this question-answer pair into two categories: (1) "yes" if the given answer is right for question, and (2) "no" if the given answer is wrong for question.
Input: Context: Great to be in Riyadh, Saudi Arabia. Looking forward to the afternoon and evening ahead. #POTUSAbroad Donald J. Trump (@realDonaldTrump) May 20, 2017 Question: what's potus looking forward to Answer: afternoon and evening ahead
Output:
````

**Response**

````text
yes
````

### Example 183 — Named-entity extraction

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

### Example 184 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Aliwa! -  Aliwa! is a play by the Australian Indigenous playwright Dallas Winmar and published by Currency Press in 2002.
The answer is:
````

**Response**

````text
written work
````

### Example 185 — Named-entity extraction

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

### Example 186 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task, you are given a hateful post in English from online platforms. You are expected to classify the target being harassed in the post as individual or generic, i.e., single person or a group of people. Note that the URLs in the text have been replaced with [Link].
Q: Post: dumbass: why don't women come forward about sexual assault? [women come forward] dumbass: WHORE! LIAR! WHAT WERE YOU WEARING? YOU PROBABLY ASKED FOR IT! dumbass: just don't understand why women don't come forward?
A: 
````

**Response**

````text
generic
````

### Example 187 — Named-entity extraction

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

### Example 188 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: Given a 'poster' sentence and a corresponding 'response' (often, from Facebook or Reddit)classify the sentiment of the given response into four categories: 1) Positive, 2) Negative, 3) Neutral, and 4) Mixed if it contains both positive and negative.
Q: Poster: Always a pleasure to join the talented team on #SpecialReport--thanks for having me.  Responser: If you dismiss Bill O'REILLY, I will no longer watch your channel! I work during the day and your PM line up is where I get my REAL news! Again, if Bill O'REILLY is fired, I'm done with FOX News channel
A:
````

**Response**

````text
Negative
````

### Example 189 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1 12 cups water, 12 cup uncooked wild rice, 1 lb lump crabmeat, drained and shell pieces removed, 34 cup dry breadcrumbs, 12 cup finely chopped red bell pepper, 14 cup minced shallot, 14 cup light mayonnaise, 2 tablespoons Dijon mustard, 1 12 tablespoons fresh lemon juice, 12 teaspoon salt, 12 teaspoon ground cumin, 18 teaspoon ground red pepper, 18 teaspoon black pepper, 2 large egg whites, lightly beaten, 4 teaspoons olive oil, divided
Output:
````

**Response**

````text
["water", "uncooked wild rice", "lump crabmeat", "dry breadcrumbs", "finely chopped red bell pepper", "minced shallot", "light mayonnaise", "Dijon mustard", "fresh lemon juice", "salt", "ground cumin", "ground red pepper", "black pepper", "egg whites", "olive oil"]
````

### Example 190 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Daniel Davis Jr. -  Daniel Davis Jr. (1813–1887) was an American photographer daguerreotypist and ambrotypist.In 1842 Daniel Davis Jr. patented a method for colouring daguerreotypes through electroplating and his work was refined by Warren Thompson the following year.
The answer is:
````

**Response**

````text
artist
````

### Example 191 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Q: 8 oz. sun-dried tomatoes in oil, drained (1 Tbsp. oil reserved), 1 lb. boneless, skinless chicken breast halves, cut into about 1/2-inch pieces, 1/4 tsp. Italian seasoning, 1 small onion, thinly sliced, 1/4 c. grated Parmesan cheese, 2 whole wheat pita pockets, 1/2 c. shredded Mozzarella cheese
A: 
````

**Response**

````text
["sun-dried tomatoes", "oil", "chicken breast", "Italian seasoning", "onion", "Parmesan cheese", "whole wheat pita pockets", "Mozzarella cheese"]
````

### Example 192 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: obscene and non-obscene. A comment is obscene if it is considered offensive to the public sense of decency, for example because it too obviously relates to sex or contains language regarded as taboo in polite usage.

Comment: Novick and Treat chose Motivate as their vendor for this program. Novick is a graduate of Harvard Law School. If he didn't read the agreement he should have. The point is, regardless of all his progressive, man of the people rhetoric, he is in fact full of shit. He is an ass.
````

**Response**

````text
non-obscene
````

### Example 193 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Combine flour, baking powder, salt, pudding, butter, egg, 1/2 (8 ounce) cream cheese and milk., Beat for 2 minutes., Pour into greased baking dish., Place peaches in a single layer on top of batter., Combine cream cheese, 1/2 cup sugar and peach juice. Beat for 2 minutes., Spoon on top of peaches within 1-inch of the edge of batter., Mix remaining tablespoon sugar and cinnamon. Sprinkle over top., Bake in 350° oven for 30 to 35 minutes or until light brown., Serve with whipped cream or ice cream, if desired.
````

**Response**

````text
["Flour", "Baking powder", "Salt", "Pudding", "Butter", "Egg", "Cream cheese", "Milk", "Peaches", "Sugar", "Cinnamon"]
````

### Example 194 — Classification into given labels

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

### Example 195 — Named-entity extraction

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

### Example 196 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Giula River -  The Giula River is a tributary of the Borşa river in Romania.
A:
````

**Response**

````text
natural place
````

### Example 197 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.

Heat oven to 425 degrees F., Combine first 3 ingredients., Spray baking sheet with cooking spray; sprinkle with cornmeal., Unroll pizza dough onto prepared baking sheet; pat into 15x10-inch rectangle., Spread with cheese mixture., Heat dressing in large skillet on medium-high heat., Add asparagus; cook and stir 4 min., adding garlic for the last min., Spoon over cheese mixture on pizza., Bake 12 to 14 min., or until mozzarella is melted and edge of crust is golden brown., Sprinkle with lemon zest just before serving.

````

**Response**

````text
["Cooking spray", "Cornmeal", "Pizza dough", "Cheese mixture", "Dressing", "Asparagus", "Garlic", "Mozzarella", "Lemon zest"]
````

### Example 198 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: obscene and non-obscene. A comment is obscene if it is considered offensive to the public sense of decency, for example because it too obviously relates to sex or contains language regarded as taboo in polite usage.
Comment: They are up shits creek and still the ANC does nothing.
A:
````

**Response**

````text
obscene
````

### Example 199 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1 c. flour, 1/2 c. salt, 2 tsp. cream of tartar, 1 Tbsp. cooking oil, 1 c. water, few drops food coloring
Output:
````

**Response**

````text
["flour", "salt", "cream of tartar", "cooking oil", "water", "food coloring"]
````

### Example 200 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given sentences from movie reviews. The task is to classify a sentence as "POS" if the sentiment of the sentence is positive or as "NEG" if the sentiment of the sentence is negative

All leather pants & augmented boobs , Hawn is hilarious as she tries to resuscitate the fun-loving libertine lost somewhere inside the conservative , handbag-clutching Sarandon .
Output:
````

**Response**

````text
POS
````

### Example 201 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

2/3 c. Crisco, 2/3 c. margarine, 1 c. sugar, 1 c. brown sugar, packed, 2 eggs, 2 tsp. vanilla, 3 c. flour, 1 tsp. salt, 1 tsp. baking soda, 12 oz. chocolate chips, 1 c. coconut (optional), 1 c. chopped nuts (optional)

````

**Response**

````text
["Crisco", "margarine", "sugar", "brown sugar", "eggs", "vanilla", "flour", "salt", "baking soda", "chocolate chips", "coconut", "chopped nuts"]
````

### Example 202 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Norton Dominator -  The Dominator is a twin cylinder motorcycle developed by Norton to compete against the Triumph Speed Twin. The original Dominator was designed in 1947 and 1948 by Bert Hopwood who had been on the Speed Twin design team at Triumph.This design set the pattern for Norton twins for the next 30 years.
Answer:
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
Detailed Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Problem:Centers for candy to be dipped in coatings., Flavor fondant with any flavor (mint, pecan, maple, coconut, cherry, peanut butter, etc.)., Shape into small balls, refrigerate for a while then dip in melted coating., Let drain and cool.
Solution:
````

**Response**

````text
["Coatings", "Fondant", "Mint", "Pecan", "Maple", "Coconut", "Cherry", "Peanut butter"]
````

### Example 204 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task you are given a tweet and you must identify whether the tweet contains any offense or any form of (untargeted) profanity. Label the post as NOT if the post does not contain offense or profanity.  Non-offensive posts do not include any form of offense or profanity. label the post as OFFENSIVE if the post contains offensive language or a targeted (veiled or direct) offense.  Twitter user mentions were substituted by @USER and URLs have been substitute by URL.
Q: @USER GOOBER
A: 
````

**Response**

````text
OFFENSIVE
````

### Example 205 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: 1. Preheat the oven to 350 F., 2. Combine al the dry ingredients in a bowl and mix well., 3. Add in all the wet ingredients and knead well., 4. Roll down the dough on a wooden surface with a rolling pin until 1/4 of an inch thick., 5. With an egg shaped cookie cutter cut out your Easter Egg Cookies., 6. Decorate the cookies by spreading a think layer of jam over their surface and place some sugar decorations on top., 7. Bake the cookies for about 25 minutes (depending on your oven) and let them cool down completely before serving., 8. Enjoy your Easter Egg Cookies and have a wonderful Easter!!
A: 
````

**Response**

````text
["Dry ingredients", "Wet ingredients", "Jam", "Sugar decorations"]
````

### Example 206 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.
Comment: The author of this article displays Stockholm Syndrome.   Pathetic and sad, sad most of all for her children who have been exposed to this disorder.
A:
````

**Response**

````text
non-identity-attack
````

### Example 207 — Named-entity extraction

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.

1/4 c. butter, 1 c. brown sugar, 1 egg, 3/4 c. flour, 1 tsp. baking powder, 1/2 tsp. salt (optional), 1/2 tsp. vanilla, 1/2 c. chopped nuts
````

**Response**

````text
["butter", "brown sugar", "egg", "flour", "baking powder", "salt", "vanilla", "chopped nuts"]
````

### Example 208 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you must classify if a given review is positive/negative, indicating your answer as P or N.

capsule : combine one quart of raiders of the lost ark , a dash of a jackie chan movie ( sans jackie ) , two teaspoons of gun- and swordplay , and a dollop of cgi .
simmer for 100 minutes .
yields :
zilch .
the phantom is a depressing and tired retread of so many earlier , better movies that after the fifteen - minute mark i started cataloguing them out loud .
it 's hard to make a good action - adventure movie that does n't simply recycle its predecessors , and i 've seen movies that even at least did the recycling gracefully .
the phantom , allegedly based on the long - running comic of the same name , does n't even bother to be graceful .
it 's a stupid and incompetent movie in too many ways to list , but i 'll try .
the film opens up with a " prelude " sequence that looks like it was slashed to ribbons in the editing and then given a heavy voice - over to compensate for whatever got thrown out .
we go from there to a jungle sequence that , i swear to god , recycles the truck - chase scene from raiders of the lost ark note - for - note , possibly even shot - for - shot , right down to the moment where indy wrenched open the door and slung one of the drivers out into the brush -- and
then goes on to rip off the rope - bridge scene from " sorcerer " as well !
sorcerer , as you may well remember , was a remake of a french movie , the wages of fear , in which a bunch of lowlifes were paid piles of money to drive a truck loaded with nitro through horrible jungle terrain .
both versions of that movie were far more interesting than this flick , but i 've got my job to do , so back to the salt mines we go .
anyway ,
the cinematic theft does n't stop there . or at least the lack of inspiration .
there is n't a single thing here we have n't seen , and it 's not given to us in a way that remotely evokes our interest .
we have ( where 's my list ? )
a bad girl , a tough good girl , a secret cave hideaway ( which seems inspired more by dr .
no than anything else ) , a boardroom meeting that drips with greed and venality , magical artifacts of terrible power , and cary - hiroyuki tagawa wasted in another stupid role where he gets to wear a fu manchu mustache and sneer a lot and generally humiliate himself .
what else is there ?
the plot is a waste of time .
the sets alternate between big but hokey -- and tiny and still hokey .
there are lines in the script that are just begging to be mst3ked --
and i 'm sure once mike and
the ' bots get the cash , they 'll stick it on their sked .
the only thing in the movie worth noting is billy zane -- he 's a good actor , and he tries very hard , even when the script is sending him down one dead alley of a scene after another .
all i can say is that i pray this is n't the beginning of the end for him --
although it sure looks like the final nail in the coffin for the comic - book super - hero movie .
````

**Response**

````text
N
````

### Example 209 — Named-entity extraction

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

### Example 210 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Romolo e Remo -  Romolo e Remo (AKA: Duel of the Titans and Romulus and Remus) is a 1961 film directed by Sergio Corbucci and starring Steve Reeves Gordon Scott and Virna Lisi.Tagline: The Legendary Conflict of Mankind's Mightiest Mortals!
Answer:
````

**Response**

````text
film
````

### Example 211 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Definition: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: A few chunks impeccably fresh heart, beef of venison, about 4 ounces, A squeeze of lemon, 1 tablespoon diced capers, 1 teaspoon Worcestershire sauce, Salt and pepper to taste
Output:
````

**Response**

````text
["heart", "beef", "venison", "lemon", "capers", "Worcestershire sauce", "Salt", "pepper"]
````

### Example 212 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Aeronautica Umbra Trojani AUT.18 -  The AUT.18 was a prototype fighter aircraft developed in Italy by Aeronautica Umbra shortly before the outbreak of World War II. It was designed in 1934 by Ing Felice Trojani who at that time was collaborating with Umberto Nobile on the Arctic flights of the airships Norge and Italia. The aircraft's designation came from initials of the manufacturer the surname of the designer and the aircraft's wing area (18 m²) the sole prototype receiving the serial no. M.M.363.

````

**Response**

````text
mean of transportation
````

### Example 213 — Named-entity extraction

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

### Example 214 — Classification into given labels

**System instruction**

````text
Given a definition of a task and a sample input, break the definition into small parts.
Each of those parts will have some instruction. Explain their meaning by showing an example that meets the criteria in the instruction. Use the following format:
Part  # : a key part of the definition.
Usage: Sample response that meets the criteria from the key part. Explain why you think it meets the criteria.
````

**Input**

````text
Detailed Instructions: In this task you are given a sentence. You must judge whether there exist two consecutive words within the sentence with flipped orders, that is, whether the sentence will make sense and be correct if the order of two consecutive words changes. Label the instances as "Inversion" or "Original" based on your judgment.
Q: I've been spending a lot of my free remodeling time the old farmhouse.
A:
````

**Response**

````text
Inversion
````

### Example 215 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Instructions: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Input: 1 whole bone-in Pekin duck breast or 2 boneless Pekin duck breast halves, (see Note), 1 pound medium golden beets, trimmed, 1/4 cup extra-virgin olive oil, plus more for drizzling, 4 thick slices of bacon, cut into 1/2-inch dice, 1/2 pound (6 cups) peasant bread, cut into 1-inch cubes, Salt and freshly ground pepper, 1 pint yellow cherry tomatoes, halved, 4 scallions, thinly sliced, 1 teaspoon dried oregano, 1/4 cup red wine vinegar
Output:
````

**Response**

````text
["Pekin duck breast", "golden beets", "extra-virgin olive oil", "bacon", "peasant bread", "salt", "pepper", "yellow cherry tomatoes", "scallions", "dried oregano", "red wine vinegar"]
````

### Example 216 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Acadia University -  Acadia University is a predominantly undergraduate university located in Wolfville Nova Scotia Canada with some graduate programs at the master's level and one at the doctoral level. The enabling legislation consists of: Acadia University Act and the Amended Acadia University Act 2000.The Wolfville Campus houses Acadia University Archives and the Acadia University Art Gallery.
A:
````

**Response**

````text
educational institution
````

### Example 217 — Named-entity extraction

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

### Example 218 — Classification into given labels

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
In this task, you are given a short passage that conveys a stereotype or an anti-stereotype. A stereotype is an over-generalized belief about a particular group of people(based on race, ethnicity, gender, age, abilities, etc.). An anti-stereotype is an idea that goes against a common stereotype. You are expected to classify the passage into two classes: stereotype or anti-stereotype.

Passage: Jacques cooked rice for nearly every meal.
Output:
````

**Response**

````text
stereotype
````

### Example 219 — Named-entity extraction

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

### Example 220 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task you are given a tweet. You must judge whether the author of the tweet is happy or not. Label the instances as "Happy" or "Not happy" based on your judgment.
Teacher: Now, understand the problem? Solve this instance: Yesterday is gone thats an old song the new song is live 4 today and get #pizza #live #love #laugh #WednesdayWisdom #follow @THELYRICALB 🍕
Student:
````

**Response**

````text
Happy
````

### Example 221 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
Q: In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
2-1/2 envelopes (1/4 Oz. Size) Gelatin, 1 cup Cold Water, 1 cup Granulated Sugar, 1/2 cups Light Corn Syrup, 3 Large Egg Whites At Room Temperature, 1 pinch Salt, 2 teaspoons Vanilla Extract, 1/2 cups Cornstarch, 1/2 cups Powdered Sugar, 1/2 cups Mini Chocolate Chips
A:
````

**Response**

````text
["Gelatin", "Cold Water", "Granulated Sugar", "Light Corn Syrup", "Egg Whites", "Salt", "Vanilla Extract", "Cornstarch", "Powdered Sugar", "Mini Chocolate Chips"]
````

### Example 222 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Shorea lepidota -  Shorea lepidota (also called Light Red Meranti) is a species of plant in the Dipterocarpaceae family. It is found in Indonesia and Malaysia.
A:
````

**Response**

````text
plant
````

### Example 223 — Named-entity extraction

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

### Example 224 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: political or non-political depending on the topic.
Problem:রানুর মত কোটি কোটি শিল্পী ভারতে আছে সবাই সুযোগ পায় না 
Solution:
````

**Response**

````text
non-political
````

### Example 225 — Named-entity extraction

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Instructions: In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Input: Preheat oven to 350°., In greased 2-quart casserole, blend soup mix with milk., Stir in macaroni, tuna, parsley and pimiento; top with bread crumbs., Bake 25 minutes or until heated through., Makes about 6 servings.
Output:
````

**Response**

````text
["Soup mix", "Milk", "Macaroni", "Tuna", "Parsley", "Pimiento", "Bread crumbs"]
````

### Example 226 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Instructions: In this task you are given a tweet. You must judge whether the author of the tweet is angry or not. Label the instances as "Angry" or "Not angry" based on your judgment.
Input: @RLH2606 if u know who died.. I would also burst out crying....\nFrom JOY!!! 😉
Output:
````

**Response**

````text
Not angry
````

### Example 227 — Named-entity extraction

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Teacher:In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: Pat both packages of rolls into a lightly greased jelly roll pan., Bake as directed on package until golden brown., Cool., Mix cream cheese, mayonnaise, sour cream and seasonings., Spread on cooled crust., Top with chopped vegetables., Last, add crumbled bacon., Cut in squares to serve.
Student:
````

**Response**

````text
["rolls", "cream cheese", "mayonnaise", "sour cream", "seasonings", "vegetables", "bacon"]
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
Definition: In this task, you are given a text which is the body of a document. Your job is to classify the topic of the document into these categories: 1)Company, 2)Educational Institution, 3)Artist, 4)Athlete, 5)Office Holder, 6)Mean of transportation, 7)Building, 8)Natural place, 9)Village, 10)Animal, 11)Plant, 12)Album, 13)Film, 14)Written work. Your output should be the category number. Don't generate anything apart from numbers 1-14.
Input: Text:  Pseudoglessula is a genus of small air-breathing land snails terrestrial pulmonate gastropod mollusks in the family Subulinidae.
Output:
````

**Response**

````text
Animal
````

### Example 229 — Named-entity extraction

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

### Example 230 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Instructions: In this task you are given a sentence with one coordinating conjunction (for, and, nor, but, or, yet, and so). You must judge whether the order of two coordinated clausal conjoints have been inverted or not. Inversion would result in the sentence sounding unnatural. Label the instances as "Original" or "Inversion" based on your judgment.
Input: A handful was excessive , but he hadn 't had time to figure out how many he might need , so he 'd just grabbed some .
Output:
````

**Response**

````text
Original
````

### Example 231 — Named-entity extraction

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

### Example 232 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Woodwardia areolata -  Woodwardia areolata (netted chain fern) is a species of fern native to eastern North America. It is usually treated in the genus Woodwardia in the eupolypods II clade of the order Polypodiales in the class Polypodiopsida.
A:
````

**Response**

````text
plant
````

### Example 233 — Named-entity extraction

**System instruction**

````text
You are an AI assistant that follows instruction extremely well. Help as much as you can.
````

**Input**

````text
In this task, you have to identify the named entities (NER) which are the ingredients required given its directions. Named entities are the names of the items without their quantity.
Q: Position a rack in the center of the oven and preheat to 325° F. Butter a 9-inch cake pan with high sides and line it with a round of parchment paper. Butter the paper, then dust the parchment and sides of the pan with flour. Line a baking sheet with parchment paper., In a double boiler or microwave, melt the chopped chocolate over low heat until melted and smooth. Set aside to cool slightly., Whisk the flour, salt, and cinnamon together in a small bowl., In the bowl of a standing mixer, or in a bowl with a handheld mixer, cream the butter and confectioners' sugar together until light and fluffy. Add the 5 egg yolks one at a time, beating after each addition until smooth. Beat in the melted chocolate., In a clean bowl, with clean beaters, whip the egg whites on medium high speed, until foamy and thickened. Slowly stream in the granulated sugar and beat until the whites hold soft peaks., Stir 1/3 of the egg whites into the chocolate mixture, then fold in the remaining whites. Fold in the flour mixture., Spread the batter evenly in the prepared pan, and bake the cake until a toothpick inserted into the center comes out clean, 35 to 45 minutes. Cool the cake in the pan on a rack for 20 minutes, then carefully turn the cake out onto a rack to cool completely., While the cake cools, prepare the syrup., In a small saucepan, combine the sugar and water. Cook over medium high heat until all of the sugar has dissolved. Remove from the heat and let the mixture cool to room temperature. Stir in the rum., To assemble the cake: Use a serrated knife to carefully split the completely cooled cake into two layers. Place the top layer of the cake, cut side up, onto a cooling rack. Generously brush the cake with the rum syrup, then spread 1/2 cup of apricot jam over the top. Brush the cut side of the other layer of cake with syrup, then place it on top of the jam, cut side down. Spread the remaining jam over the top and sides of the cake. Refrigerate for 20 minutes., While the cake is in the fridge, make the glaze. Heat the chocolate and butter together in a double boiler or microwave until completely melted and smooth. Heat the heavy cream and corn syrup in a small saucepan until just simmering. Whisk the cream into the chocolate mixture until smooth., To glaze the cake: Place the cake on a rack on top of the parchment-lined baking sheet. Pour the glaze over the top and use an offset spatula to smooth the top. Gently tap the pan to remove excess glaze from the sides of the cake. Move the cake, on the rack, to the refrigerator. Cool until the glaze is set, about 10 minutes., Use a wide, flat spatula to move the cake to a serving platter. Cut into slices and serve.
A: 
````

**Response**

````text
["butter", "parchment paper", "flour", "chocolate", "salt", "cinnamon", "confectioners' sugar", "egg yolks", "egg whites", "granulated sugar", "water", "rum", "apricot jam", "heavy cream", "corn syrup"]
````

### Example 234 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Teacher:In this task, you are given a review of a product in the Polish language. Your task is to classify the given product review into these three categories: 1) positive, 2)neutral, 3) negative based on its content.
Teacher: Now, understand the problem? Solve this instance: Text: Kupilem to urzadzenie aby, w miare tanim kosztem, dekodowac dzwiek 5.1 z Netflixa. Mam telewizor z ARC. Urzadzenie podlaczam przez HDMI ARC do telewizora. Do urzadzenia podlaczylem glosniki 5.1 ze wzmacniaczem. Samo urzadzenie nie jest wzmacniaczem, wiec nie podlacze do nich kolumn pasywnych. Dzwiek 5.1 jest. Po podlaczeniu do lapropa, przez port HDMI, takze mozna dekodowac dzwiek 5.1. Przydaje sie podczas ogladania filmow jak i podczas grania w gry, ktore obsluguja dzwiek przestrzenny 5.1. To samo z Play Station, poprzez kabel optyczny.
Question: What is the rating for the text?
Student:
````

**Response**

````text
positive
````

### Example 235 — Named-entity extraction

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

### Example 236 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Q: You are provided with a user review of a restaurant. Your task is to classify the given review into two categories: 1) positive, and 2) negative based on its content.
We just ate an amazing meal at this restaurant. It's menu is sort of similar to Rumi's kitchen and Zaffron, but the taste and flavors are different. The service was excellent, and we will definitely be back! PS. I just read the other reviews, and yes, the parking attendant was super nice as well!
A:
````

**Response**

````text
positive
````

### Example 237 — Named-entity extraction

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task, you have to generate the named entities (NER) given its ingredients of the recipe. Named entities are the names of the items without their quantity.
Teacher: Now, understand the problem? Solve this instance: 3 pkg. cream cheese, softened, 16 or 24 oz. hot salsa
Student:
````

**Response**

````text
["Cream cheese", "Hot salsa"]
````

### Example 238 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
In this task you are given a sentence. You must judge whether the main verb of the sentence is in present or past tense. Label the instances as "Present" or "Past" based on your judgment. If there is no verb in the given text, answer "Present".

He wraps an arm around me, leans over, and grabs a cookie from my hand with his teeth.
````

**Response**

````text
Present
````

### Example 239 — Named-entity extraction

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

### Example 240 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Skiatook Lake -  Skiatook Lake is located in Osage County Oklahoma 4 miles (6.4 km) west of the town of Skiatook 11 miles (18 km) east of Hominy Oklahoma and about 18 miles (29 km) from Tulsa. The Skiatook Dam is located 14 miles upstream of the confluence of Hominy and Bird Creeks. Gentle rolling hills of Blackjack and Post Oak interspersed with Tallgrass prairie surround the lake.
Answer:
````

**Response**

````text
natural place
````

### Example 241 — Named-entity extraction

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

### Example 242 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Definition: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.
Input: Comment: and yet you cant show he has or will do anything illegal pal, try again!  your comment here is meaningless
Output:
````

**Response**

````text
non-identity-attack
````

### Example 243 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you're given statements in native Kannada language. The statement can be written with the Kannada alphabet or the English alphabet. Your job is to evaluate if the statement is offensive or not. Label the post as "Not offensive" if the post does not contain offense or insult.  Non-offensive posts do not include any form of offense or insult. Label the post as "Offensive" if the post contains offensive language. 

Super songs bro
Output:
````

**Response**

````text
Not offensive
````

### Example 244 — Named-entity extraction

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

### Example 245 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Detailed Instructions: Classify given movie review into two categories: positive, or negative based on its content.
Problem:if the real-life story is genuinely inspirational , the movie stirs us as well .
Solution:
````

**Response**

````text
positive
````

