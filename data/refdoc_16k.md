# Structured-Output Task Manual (16k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Tabular output

The input asks for the answer as a table. The task is to return a table with the requested columns and one row per item.

Worked examples in this edition: 13.

### 2.2 Named-entity extraction

The input supplies a passage (for example a recipe's ingredient list or a news sentence) and asks for the entities of a stated type. The task is to return those entities, and only those, as a JSON list of strings copied from the passage.

Worked examples in this edition: 13.

### 2.3 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

Worked examples in this edition: 13.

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

