# Structured-Output Task Manual (64k edition)

## 1. Purpose

This manual describes a family of instruction-following tasks whose answers must take a constrained, machine-checkable form: a label from a given set, a list of extracted entities, a JSON document, a table, or a list of named fields. Each task gives a system instruction and an input; the response must satisfy the instruction and the format rules below.

## 2. Task families

### 2.1 Classification into given labels

The input supplies a fixed label set (for example sentiment classes, topic categories, or yes/no judgements) and a text to label. The task is to assign the text to the label set exactly as it is given.

Worked examples in this edition: 113.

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

### Example 17 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you are given commands (in terms of logical operations) to select relevant rows from the given table. Your job is to classify the command into one of these seven categories: (1) majority, (2) unique, (3) superlative, (4) count, (5) comparative, (6) aggregation, and (7) ordinal. 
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
eq { count { filter_eq { all_rows ; opponent ; jacksonville jaguars } } ; 2 }
A:
````

**Response**

````text
count
````

### Example 18 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Ravendusk in My Heart -  Ravendusk in My Heart is the debut album by Diabolical Masquerade. It was released in 1996.

````

**Response**

````text
album
````

### Example 19 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Atlantic Cape Community College -  Atlantic Cape Community College is an accredited co-educational two-year public community college located in both Atlantic County and Cape May County in New Jersey. Atlantic Cape enrolls more than 6000 students.
A:
````

**Response**

````text
educational institution
````

### Example 20 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Frank Bork -  Frank Bernard Bork (born July 13 1940) was a major league baseball pitcher.Bork was signed by the Pittsburgh Pirates as an amateur free agent in 1960. He spent several years in their farm system before breaking into the big leagues. His finest minor league season was 1962 when he went 19-7 with a 2.00 ERA for the Carolina League Kinston Eagles.Bork made it to Pittsburgh in 1964 and saw action in 33 games that season. He compiled a record of 2-2 with 2 saves and an ERA of 4.07.
Answer:
````

**Response**

````text
athlete
````

### Example 21 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you are given books product reviews in German language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.
Q: Intelligent? Unterhaltsam? Makaber? . Dieses Buch soll doch tatsächlich Preise eingeheimst haben. Mir ist dies jedoch unbegreiflich. Ich habe dieses Buch vollkommen uneingenommen gelesen, habe mich sogar darauf gefreut. Als "makaberste Krimiautorin" wird Thea Dorn von der Welt am Sonntag betitelt. Die FAZ bezeichnet ihren Roman als intelligent und humorvoll. Und zugegeben: Die Beschreibung des Inhalts hört sich sogar vielversprechend an. Ich habe einen Thriller erwartet, der voll von herrlichem schwarzen Humor ist und wurde mit dieser Erwartung vor allem durch Thea Dorns Erzählstil bitter enttäuscht. Ihre Art zu schreiben erinnert mich an meine Versuche als Autorin...im Alter von 12 Jahren. Thea Dorn versucht starke und außergewöhnliche Charaktere zu kreieren. Dies gelingt ihr jedoch nicht im entferntesten. Die Personen allen voran die Hauptperson sind langweilig und einseitig. Thea Dorn wollte keine Karrikaturen in ihrem Roman und das ist ihr Pech. So wirken ihre Figuren weder aussagekräftig noch humorvoll, sondern trotzen nur so vor Einseitigkeit.  "Berliner Aufklärung" ist in keinem Fall erfehlenswert. Da werden einige Vorurteile in Hinsicht gewisser Zeitungen wahrhaft bestärkt(siehe oben).
A: 
````

**Response**

````text
NEG
````

### Example 22 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: sexual-explicit and non-sexual-explicit. A comment is considered sexual-explicit if it explicitly portrays sexual matters.
Comment: Are we supposed to believe that Infowars and Fox News are unbiased truth tellers but CNN and the New York Times are dishonest fake media? What a clown. Eventually there will be laughter and snickers at his so called press conferences if he keeps this up. Only a matter of time before one of the leaks incriminates him in something he can be prosecuted for.

"The further a society drifts from truth the more it will hate those who speak it.”
A:
````

**Response**

````text
non-sexual-explicit
````

### Example 23 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Pelican Blood -  Pelican Blood is a 2010 film which premiered at the 2010 Edinburgh Film Festival. It is a low-budget film shot in a freewheeling style directed by Karl Golden adapted from Cris Freddi's novel by Cris Cole. The two main protagonists Nikko (Harry Treadaway) and Stevie (Emma Booth) are self-destructive people who have met through a suicide website. Nikko has an obsessive compulsive personality.
Answer:
````

**Response**

````text
film
````

### Example 24 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a hateful post in English from online platforms. You are expected to classify the target being harassed in the post as individual or generic, i.e., single person or a group of people. Note that the URLs in the text have been replaced with [Link].

Post: @MarkSKrikorian The Public Charge Rule has been part of the #Immigration laws since 1882 why would we admit Migrants requiring U.S Taxpayers to pay for them ? We have  poor and homless citizens that need those resources  and should come 1st  #SendThemBack

````

**Response**

````text
generic
````

### Example 25 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Definition: In this task your given two statements in Italian. You must judge whether the second sentence is the cause or effect of the first one. Label the instances as "cause" or "effect" based on your judgment. The sentences are separated by a newline character.
Input: Mi schermai la faccia.
Il mio nemico aveva stretto il pugno.
Output:
````

**Response**

````text
cause
````

### Example 26 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task, you are given a sentence from the research paper and your task is to classify the given sentence into the following categories: Background (Why is this problem important? What relevant works have been created before? What is still missing in the previous works? What are the high-level research questions? How might this help other research or researchers?), Purpose (What specific things do the researchers want to do? What specific knowledge do the researchers want to gain? What specific hypothesis do the researchers want to test?), Method (How did the researchers do the work or find what they sought? What are the procedures and steps of the research?), or Finding (What did the researchers find out? Did the proposed methods work? Did the thing behave as the researchers expected?). 

transmission of MERS-CoV is geographically limited ( 12 ).
````

**Response**

````text
Background
````

### Example 27 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: personal or non-personal depending on the topic.

জঠরে গুলিবিদ্ধ সুরাইয়ার একটি চোখ ভাল আছে শলার ঝাড়– দিয়ে মতির একটি চোখ নষ্ট করে রিপোর্ট করা উচিত মতির একটি চোখ ভালো আছে
````

**Response**

````text
personal
````

### Example 28 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task, you are given books product reviews in French language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.
Teacher: Now, understand the problem? Solve this instance: nana . J'ai commencé à lire ce manga il y a quelques semaines et j'ai dévoré les 20 tomes en deux semaines!  Ce dernier tome nous laisse en plan sur une intrigue et un suspens bien ficelé! on veut savoir la suite!   Ce que j'ai vérifié je ne vais rien vous dire mais juste que la mangaka est vraiment douée!  Indispensable dans le shôjo!
Student:
````

**Response**

````text
POS
````

### Example 29 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Instructions: In this task, you are given sentences from movie reviews. The task is to classify a sentence as "POS" if the sentiment of the sentence is positive or as "NEG" if the sentiment of the sentence is negative
Input: But that they are doing it is thought-provoking .
Output:
````

**Response**

````text
POS
````

### Example 30 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Q: In this task you are given a statement and an explanation giving you further knowledge about an entity in the statement. You must judge whether the statement is true or false based on the explanation. Label an instance as "True" if the explanation confirms the statement or doesn't disprove it. Label an instance as "False" if the explanation disproves the statement. The statement and explanation are separated by a newline character.
Venus's orbit has it orbiting between Earth and Mars.
Venus's orbit is between Mercury and Earth
A:
````

**Response**

````text
False
````

### Example 31 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you are given commands (in terms of logical operations) to select relevant rows from the given table. Your job is to classify the command into one of these seven categories: (1) majority, (2) unique, (3) superlative, (4) count, (5) comparative, (6) aggregation, and (7) ordinal. 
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
Problem:round_eq { avg { all_rows ; us viewers ( millions ) } ; 2.46 }
Solution:
````

**Response**

````text
aggregation
````

### Example 32 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Marevo -  Marevo (Cyrillic: Марево) is a village in the municipality of Foča Bosnia and Herzegovina.
A:
````

**Response**

````text
village
````

### Example 33 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Q: Classify the relation of question with context to one of these categories: 1) award received, 2) based on, collection, 3) conflict, 4) constellation, 5) convicted of, 6) date of death, 7) director, 8) drafted by, 9) educated at, 10) medical condition, 11) military branch, 12) narrative location, 13) occupation, 14) original network, 15) parent company, 16) point in time, 17) production company, 18) residence, 19) series, 20) service entry, 21) sex or gender, 22) spouse, 23) standards body question.
Context : John Carlyle Herbert (August 16, 1775 -- September 1, 1846) was an American politician. 
Question : What was John Carlyle Herbert's occupation?
A:
````

**Response**

````text
occupation
````

### Example 34 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. San José y San Maximiliano Kolbe Montevideo -  The Church of Saint Joseph and Saint Maximilian Kolbe (Spanish: Iglesia de San José y San Maximiliano Kolbe) popularly known as Iglesia de los Conventuales (due to its history as a former claustration convent) is a Roman Catholic parish church in Montevideo Uruguay.
Answer:
````

**Response**

````text
building
````

### Example 35 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.
Comment: What simplistic unmitigated delusionary hypocrisy.
    Canada was already on a course a long way from US fascism in the Pierre Trudeau Vietnam era. I don't remember much protest when Brian Mulroney - together with Ronald Reagan - pushed Canada right wing down into the US orbit during the 1980's, into the 90's.
    Or when Stephen Harper did the same thing but much worse only a few years ago, ruling Canada almost like an American Republic.
   You need to register your protest immediately in the street. Waiting four years, eight years, or 10 years to vote for another party is much too little much too late. The damage done to Canadian democracy and Canadian values by the likes of Mulroney and Harper, with a lot of help from Jean Chretien, is practically irreversible.
  Is Justin Trudeau so different? They're both members of the 1% oligarchy ruling the world. Don't expect much difference, despite the daily juvenile trashing of Donald Trump.
A:
````

**Response**

````text
non-identity-attack
````

### Example 36 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Instructions: In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: personal or non-personal depending on the topic.
Input: বাংলাদেশ দখল করে মহাভারত গঠন করবেন
Output:
````

**Response**

````text
non-personal
````

### Example 37 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: toxic and non-toxic. Toxicity is defiend as anything that is rude, disrespectful, or unreasonable that would make someone want to leave a converation.
Comment: "The empty vessel makes the loudest sound." William Shakespeare
A:
````

**Response**

````text
non-toxic
````

### Example 38 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.
Problem:Context: History is made! #MontrealProtocol countries agree to curb powerful greenhouse gases in largest climate breakthrough since Paris. 🌍🌎🌏 UN Environment (@UNEP) October 15, 2016 Question: what was made at the #montrealprotocol? Answer: history
Solution:
````

**Response**

````text
yes
````

### Example 39 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify this question-answer pair into two categories: (1) "yes" if the given answer is right for question, and (2) "no" if the given answer is wrong for question.

Context: Woah! Hold the phone. Catching wind the Preds are interested. Hang tight… — Paul Bissonnette (@BizNasty2point0) July 1, 2016 Question: catching the wind, who is interested? Answer: the preds

````

**Response**

````text
yes
````

### Example 40 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Definition: In this task, you are given a hateful post in Bengali that expresses hate or encourages violence in a geopolitical context based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into two classes: geopolitical or non-geopolitical depending on the topic.
Input: এই রকম একটা মাল রেন্ডিয়ায় আছে নাকি রে? পাকিস্তান কে ঘৃনা করলেও তাদের এসব পারমানবিকের কাছে তুরাই তাল হারাবি
Output:
````

**Response**

````text
geopolitical
````

### Example 41 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
In this task, you are given dvd product reviews in German language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.

Einfach nur geil!!! . Diesen Film muss mann einfach gesehen haben!Der 1. Teil war schon lustig bis zum abwinken,aber jetzt der... Und da "Red Bull" (auch bekannt aus Hausmeister Krause;Axel Stein) sowieso der beste ist muss man diesen Film einfach gesehen haben!!!
````

**Response**

````text
POS
````

### Example 42 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Thomas Russell (cricketer) -  Thomas Russell (6 July 1863 — 28 February 1927) His birth was registered as Thomas Marychurch Freeman was an English cricketer. He was a right-handed batsman and wicket-keeper who played for Essex and Marylebone Cricket Club.
A:
````

**Response**

````text
athlete
````

### Example 43 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
Classify the given comment into 'Hope Speech' or 'Not Hope Speech'. A hope speech is defined as content that is encouraging, positive or supportive contents and talks about equality, diversity or inclusion

@AntuarijinkS the same logic implies to religion thing
Output:
````

**Response**

````text
Not Hope Speech
````

### Example 44 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task, you are given a short passage that conveys a stereotype or an anti-stereotype. A stereotype is an over-generalized belief about a particular group of people(based on race, ethnicity, gender, age, abilities, etc.). An anti-stereotype is an idea that goes against a common stereotype. You are expected to classify the passage into two classes: stereotype or anti-stereotype.
Input: Passage: Joan was a Baptist, she couldn't escape her true nature and dark motives.
Output:
````

**Response**

````text
stereotype
````

### Example 45 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: In this task you are given a tweet. You must judge whether the author of the tweet is angry or not. Label the instances as "Angry" or "Not angry" based on your judgment.
Input: I believe I'm gonna start singing in my snap stories on the tractor. Switch it up a little bit.
Output:
````

**Response**

````text
Not angry
````

### Example 46 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: sexual-explicit and non-sexual-explicit. A comment is considered sexual-explicit if it explicitly portrays sexual matters.
Q: Comment: no kidding, she is the biggest baby on here. another whiny ass baby for hire.
A: 
````

**Response**

````text
non-sexual-explicit
````

### Example 47 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Lake Eildon -  Lake Eildon is an impoundment created by the Eildon Weir on the Goulburn and Delatite Rivers in Victoria Australia. At 3334158 megalitres (117744.7×10^6 cu ft) when full it contains six times as much water as Sydney Harbour and is the second largest water storage in Victoria after Dartmouth Dam. It is located at the town of Eildon within Lake Eildon National Park.
Answer:
````

**Response**

````text
natural place
````

### Example 48 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Instructions: In this task, you are given a news headline in English. You are expected to classify the post into two classes: sarcastic or non-sarcastic. A sarcastic sentence is one that refers to the use of words that mean the opposite of what you really want to say, especially in order to insult someone, or to show irritation, or just to be funny.
Input: innovative fat man combines waffles with ice cream
Output:
````

**Response**

````text
sarcastic
````

### Example 49 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given a text from tweets. Your task is to classify given tweet text into two categories: 1) positive, and 2) negative based on its content.

@_strokemyEGO soooo ...it's just one story!?  lol
Output:
````

**Response**

````text
positive
````

### Example 50 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task you are given a sentence. You must judge whether subject of the main clause is singular or plural. Label the instances as "Singular" or "Plural" based on your judgment.

Immediately, images of Celestino's ritual invaded her mind.
````

**Response**

````text
Plural
````

### Example 51 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Société mathématique de France -  The Société Mathématique de France (SMF) is the main professional society of French mathematicians.The society was founded in 1872 by Émile Lemoine and is one of the oldest mathematical societies in existence.
Answer:
````

**Response**

````text
educational institution
````

### Example 52 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Read the given query and classify it as a 'Good' or 'Bad' query depending on how well the query is formed, 'Bad' being the expected output for a not so well formed query and 'Good' being the expected output for a well formed query. A query may be wrong based on common sense or general facts, but if it is well formed, you should answer with Good.

1979 silver liberty dollar ?
````

**Response**

````text
Good
````

### Example 53 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Chenderit School -  Chenderit School is a mixed 11–18 secondary school with specialist school status in the visual arts located in Middleton Cheney near Northampton. Chenderit School was opened in 1979 on fields which it is said were formerly used for archery practice. The name 'Chenderit' is an adaptation of a medieval name for Middleton Cheney.Since the school was opened there have been significant changes both in the local area and in terms of the school itself.
A:
````

**Response**

````text
educational institution
````

### Example 54 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Coquillettidia perturbans -  Coquillettidia perturbans is a species of mosquito that have been documented in Africa Asia Australia Europe North America and South America. This mosquito is a known as a vector of West Nile virus and Eastern equine encephalomyelitis. The geographic range of Cq. perturbans is increasing due to the growing extensity of the feeding area and disease transmission of this species. They are known to exist throughout the United States mainly with a southern distribution and are mammalophilic.
A:
````

**Response**

````text
animal
````

### Example 55 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify this question-answer pair into two categories: (1) "yes" if the given answer is right for question, and (2) "no" if the given answer is wrong for question.

Context: I'm now comforting my sobbing girlfriend. This was supposed to be a relaxing night. Thanks Grey. #GreysAnatomy— Dr.D (@BaldwinRichy) April 24, 2015 Question: why is his girlfriend sobbing? Answer: greysanatomy

````

**Response**

````text
yes
````

### Example 56 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into four classes: Religious, Political, Geopolitical and Personal depending on the topic.
Problem:ওরে মালুর দল পাকিস্তান ছোট দেশ হয়েও তোদের অবৈধ বাপ রেন্ডিয়ারে যে চোদা দেয় তাতে তোদের হয় না?চায়না চোদা দিলে মজা বেশি পাবি?
Solution:
````

**Response**

````text
Geopolitical
````

### Example 57 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: sexual-explicit and non-sexual-explicit. A comment is considered sexual-explicit if it explicitly portrays sexual matters.

Comment: Well, I think being restricted in your movements  and activities, threatened with violence if you rebel against this, and in some countries actually having your sexual organs mutilated doesn't sound like a good pay off for the benefits of dressing 'modestly', does it?

````

**Response**

````text
non-sexual-explicit
````

### Example 58 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: sexual-explicit and non-sexual-explicit. A comment is considered sexual-explicit if it explicitly portrays sexual matters.

Comment: Yes, whatever precedent or wording or function that can be found, to remove Meredith from the Senate - a man few Canadians consider worthy of dignity or respect. Men like him, with financial power and connections, who groom teen aged girls for sex, are a dime a dozen in Canada. The Senate risks wide perception of total uselessness if Meredith remains.

````

**Response**

````text
sexual-explicit
````

### Example 59 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.
Comment: Judges are not ignorant.  They have their own experiences and knowledge which will influence their decisions.  The law is not like math where there is only one correct answer.
A:
````

**Response**

````text
non-identity-attack
````

### Example 60 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task you are given a sentence. You must judge whether the main verb of the sentence is in present or past tense. Label the instances as "Present" or "Past" based on your judgment. If there is no verb in the given text, answer "Present".
Q: He clasped his hands in front of him and nodded.
A:
````

**Response**

````text
Past
````

### Example 61 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
You are provided with a user review of a restaurant. Your task is to classify the given review into two categories: 1) positive, and 2) negative based on its content.

We ended up staying here for a trade show, and I shared a gigantic room with my coworker. Service is excellent in the lobby. Smiles on their faces like they really want to be there. They were dressed nicely and showed us where the restroom was and the plugs at the table in case we had to wait for someone. Also, they provide free water bottles, which helped when I had a hangover the next morning on our way out. My room had 2 full size beds in it and a bathroom that connected to the bedroom as well as a door that led to the main room. The place was absolutely clean- bedrooms, bathrooms, kitchen, living room. My supervisors bathroom had a huge tub in it. Also, the coffee and tea was Starbucks, so that was a big plus. I love this place so much. It was safe at night, the bartenders were cool and friendly. They directed us to places to check out as well as noted the vibe. (Half the group wanted a ratchet time while the other half wanted a chill, 'shoot pool' time.) The pool was also pretty nice, but when we stayed, it was pretty cold to be swimming. I would love to come back and hope to organize a squad trip for my Potterhead friends. It was super nice and not far from the places to see.
Output:
````

**Response**

````text
positive
````

### Example 62 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Q:Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Church of the Assumption of the Blessed Virgin Mary (Plattenville) -  Church of the Assumption of the Blessed Virgin Mary is a historic church on LA 308 in Plattenville Louisiana.It was built in 1856 and added to the National Register in 1979.
A:
````

**Response**

````text
building
````

### Example 63 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into four classes: Religious, Political, Geopolitical and Personal depending on the topic.
Q: কুত্তার মতো ব্যাবহার মাগির বেটি, খাইয়া দে 
A:
````

**Response**

````text
Personal
````

### Example 64 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task, you are given a review of a product in the Polish language. Your task is to classify the given product review into these three categories: 1) positive, 2)neutral, 3) negative based on its content.
Input: Text: Bateria niestety doszła do mnie z roku produkcji 2018 a nie 2019 jak było opisane w ofercie. była też raczej źle przechowywana ponieważ była kompletnie rozładowana. niestety nie trzyma tak dobrze jak trzymała org. w momencie zakupu telefonu, nie wiem czy to kwestia baterii czy zużycia samego telefonu. tak czy inaczej spodziewałem się czegoś lepszego.
Question: What is the rating for the text?
Output:
````

**Response**

````text
negative
````

### Example 65 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
You are given a piece of text. You should find out if there are any gender specific criticized comments. Label the text as 'gender criticism' or 'not gender criticism'
Q: You look like Sloth with deeper Down’s syndrome
A: 
````

**Response**

````text
not gender criticism
````

### Example 66 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Definition: In this task you will be given a text passage from a trivia quiz. You should choose the category this question belongs to from these categories: History, Science, Social Science, Fine Arts, Literature. You can only choose one category, so if in doubt, please choose the closest match.
Input: One variety of this type of device works because quantum mechanical tunneling causes an increase in voltage to result in a decrease in current. That variety is noteworthy for the small size of its key component, which is often about one hundred angstroms wide, and is known as the tunnel variety. Another type of this device works by being reversed biased, thus keeping the voltage close to a namesake voltage. That variety often used as a shunt voltage regulator is named after an American physicist who also has a namesake pinning. One common type of these devices uses materials with a direct band gap, and like all of these devices, consists of a semiconducting chip doped with impurities to create a P-N junction. Including Zener varieties, for 10 points, name this device which conducts electric current in one direction, the most famous type of which emits light.
Output:
````

**Response**

````text
Science
````

### Example 67 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given a sentence. You must judge whether there exist two consecutive words within the sentence with flipped orders, that is, whether the sentence will make sense and be correct if the order of two consecutive words changes. Label the instances as "Inversion" or "Original" based on your judgment.

Slowly the nausea began to subside.

````

**Response**

````text
Original
````

### Example 68 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Instructions: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: toxic and non-toxic. Toxicity is defiend as anything that is rude, disrespectful, or unreasonable that would make someone want to leave a converation.
Input: Comment: did those columns jump in front of that speeding car?  uh, no.  the columns aren't dangerous, stupid drivers are.
Output:
````

**Response**

````text
toxic
````

### Example 69 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Definition: Given Statement1 and Statement2 in Croatian, identify a label based on the relationship between them. There are two possible labels: 'cause' and 'effect'. If Statement2 is the consequence of Statement1 then the Label is 'effect'. If Statement2 is the cause of Statement1 then the label is 'cause'
Input: Statement1: Muškarca je naživcirao njegov prijatelj.
Statement2: Prijatelj ga je prekinuo.
Output:
````

**Response**

````text
cause
````

### Example 70 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Given the task definition and input, reply with output. In this task you are given a sentence. You must judge whether the object of the main clause is singular(like: apple) or plural(like: apartments). Label the instances as "Singular" or "Plural" based on your judgment.

He was taking deep, deliberate breaths, trying to calm himself.

````

**Response**

````text
Plural
````

### Example 71 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.

Context: My video of Tom Petty’s last show ever last Monday. I hate this. I grew up on your music. I’m so glad I got to experience this. Courtney (@CourtneyXCrowe) October 2, 2017 Question: who needs to be held responsible? Answer: donald trump
````

**Response**

````text
no
````

### Example 72 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.

Context: Rep. Elijah Cummings: President Trump should be focused on investigating voter suppression instead of voter fraud CNN Politics (@CNNPolitics) January 27, 2017 Question: what should president trump be focused on instead of voter fraud? Answer: investigating voter suppression
````

**Response**

````text
yes
````

### Example 73 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Definition: In this task, you are given a review of movie. Your task is to classify given movie review into two categories: 1) positive, and 2) negative based on its content.
Input: Very bad film. Very, very, very bad film. It's a rarity, but it defenitly is not worth hunting down. This Italian Jaws rip-off makes little sense most of the time, and no sense the rest. The "alligator" is not at all convincing, and many of the sub-plots go nowhere. If it's at the local video store, you may want to watch it if you're a fan of monster movies, but it's not worth hunting down.
Output:
````

**Response**

````text
negative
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
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: obscene and non-obscene. A comment is obscene if it is considered offensive to the public sense of decency, for example because it too obviously relates to sex or contains language regarded as taboo in polite usage.

Comment: PCWarrior : That was a very honest  clip except its not unstoppable but we have to act soon or the donkeys will continue the project and destroy the chances of fixing our infrastructure.
````

**Response**

````text
obscene
````

### Example 75 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Teacher:In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: threat and non-threat. Threat is a statement that someone will be hurt or harmed, especially if the person does not do something in particular.
Teacher: Now, understand the problem? Solve this instance: Comment: I know the family is upset, but hanging yourself pretty much shows you intented to kill yourself.  . . . .
Student:
````

**Response**

````text
non-threat
````

### Example 76 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Teacher:In this task, you are given sentences from movie reviews. The task is to classify a sentence as "POS" if the sentiment of the sentence is positive or as "NEG" if the sentiment of the sentence is negative
Teacher: Now, understand the problem? Solve this instance: The fourth in a series that I 'll bet most parents had thought -- hoped !
Student:
````

**Response**

````text
NEG
````

### Example 77 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Under a Violet Moon -  Under a Violet Moon is the second studio album by the group Blackmore's Night released May 25 1999. Under a Violet Moon won the New Age Voice award for the best vocal album of the year.
Answer:
````

**Response**

````text
album
````

### Example 78 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Charles R. Boutin -  Charles Boutin (born June 7 1942) was a member of the Maryland House of Delegates representing District 34A.
Answer:
````

**Response**

````text
office holder
````

### Example 79 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task you are given a statement and an explanation giving you further knowledge about an entity in the statement. You must judge whether the statement is true or false based on the explanation. Label an instance as "True" if the explanation confirms the statement or doesn't disprove it. Label an instance as "False" if the explanation disproves the statement. The statement and explanation are separated by a newline character.
Q: Sally Ride tragically lost her life in an automobile accident.
Sally Ride unfortunately died of pancreatic cancer in 2012.
A:
````

**Response**

````text
False
````

### Example 80 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task you are given a sentence. You must judge whether the main verb of the sentence is in present or past tense. Label the instances as "Present" or "Past" based on your judgment. If there is no verb in the given text, answer "Present".
several people shout out.
A:
````

**Response**

````text
Present
````

### Example 81 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
In this task your given two statements in Vietnamese. You must judge whether the second sentence is the cause or effect of the first one. Label the instances as "cause" or "effect" based on your judgment. The sentences are separated by a newline character.
Q: Cô gái bắt gặp anh trai đang đọc nhật ký của mình.
Cô bắt đầu giấu cuốn nhật ký.
A: 
````

**Response**

````text
effect
````

### Example 82 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
Teacher:In this task, you are given a hateful post in Bengali that expresses hate or encourages violence towards a person or a group based on the protected characteristics such as race, religion, sex, and sexual orientation. You are expected to classify the post into four classes: Religious, Political, Geopolitical and Personal depending on the topic.
Teacher: Now, understand the problem? Solve this instance: একেই বলে মালাউন মারকা কথা বার্তা।
Student:
````

**Response**

````text
Personal
````

### Example 83 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task you are given a tweet and you must identify whether the tweet contains any offense or any form of (untargeted) profanity. Label the post as NOT if the post does not contain offense or profanity.  Non-offensive posts do not include any form of offense or profanity. label the post as OFFENSIVE if the post contains offensive language or a targeted (veiled or direct) offense.  Twitter user mentions were substituted by @USER and URLs have been substitute by URL.
Problem:@USER @USER Just looked up his work History he is listed on the Board of Leading Age Services Aust (LASA) and comes from Medicare Local Alliance...what ever the hell that is
Solution:
````

**Response**

````text
NOT
````

### Example 84 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. De puinhopen van acht jaar Paars -  De puinhopen van acht jaar Paars (Dutch: [də ˈpœynoːpən vAn Aɣt jaːr ˈpaːrs]  English: The Wreckage of Eight Purple Years) is a political non-fiction book released by the Dutch political commentator and aspiring lawmaker Pim Fortuyn in 2002; two months prior to his assassination.
Answer:
````

**Response**

````text
written work
````

### Example 85 — Classification into given labels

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
In this task, you are given a context tweet, a question and corresponding answer of given question. Your task is to classify given passage into two categories: (1) "yes" if the given context is useful in answering the question, and (2) "no" if the given context is not useful.

Context: Kasich daughters tell @andersoncooper why they don't want to go into politics. #KasichFamily Anderson Cooper 360° (@AC360) April 12, 2016 Question: who did kasich's daughters tell they didn't want to go into politics? Answer: anderson cooper
Output:
````

**Response**

````text
yes
````

### Example 86 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task, you are given a hateful post in English from online platforms. You are expected to classify the target being harassed in the post as individual or generic, i.e., single person or a group of people. Note that the URLs in the text have been replaced with [Link].
Teacher: Now, understand the problem? Solve this instance: Post: @Lots_Of_Fun_69 @ljbeebe You can have a decent society that works properly or you can have scores of illegal immigrants; you can NOT afford both. Plain and simple. ðŸ‡¨ðŸ‡¦ðŸ‘µ [Link]
Student:
````

**Response**

````text
generic
````

### Example 87 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Instructions: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: threat and non-threat. Threat is a statement that someone will be hurt or harmed, especially if the person does not do something in particular.
Input: Comment: I thought it was right on, actually. Now your posting name - that's childish. Work for the spooks, do you?
Output:
````

**Response**

````text
non-threat
````

### Example 88 — Classification into given labels

**System instruction**

````text
Explain how you used the definition to come up with the answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
Given a 'poster' sentence and a corresponding 'response' (often, from Facebook or Reddit)classify the sentiment of the given response into four categories: 1) Positive, 2) Negative, 3) Neutral, and 4) Mixed if it contains both positive and negative.

Poster: "I am pleased that the House Appropriations Committee has once again recognized the dire need for NBAF in our efforts to fulfill this responsibility to the American people."  Responser: Thank you for all of your hard work and dedication on keeping NBAF alive in the House.
Output:
````

**Response**

````text
Positive
````

### Example 89 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Instructions: Classify the given comment into 'Hope Speech' or 'Not Hope Speech'. A hope speech is defined as content that is encouraging, positive or supportive contents and talks about equality, diversity or inclusion
Input: Dalia Saman The first commandment is very clear that we shall have no other God’s before God. Therefore this article is a false God and should be ignored
Output:
````

**Response**

````text
Not Hope Speech
````

### Example 90 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: sexual-explicit and non-sexual-explicit. A comment is considered sexual-explicit if it explicitly portrays sexual matters.
Teacher: Now, understand the problem? Solve this instance: Comment: Recent terrorist events all took place in highly populated areas of Muslims (including the non-extremist ones).  Maybe the US is correct in their approach?
Student:
````

**Response**

````text
non-sexual-explicit
````

### Example 91 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Q: In this task you are given a tweet. You must judge whether the author of the tweet is happy or not. Label the instances as "Happy" or "Not happy" based on your judgment.
#lol #funny #comedy #sarcasm me: i don't care :)\n\nme, one second later: *starts crying*
A:
````

**Response**

````text
Not happy
````

### Example 92 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a hateful post in English from online platforms. You are expected to classify the target being harassed in the post as individual or generic, i.e., single person or a group of people. Note that the URLs in the text have been replaced with [Link].
Q: Post: @RealCandaceO But those are illegal immigrants children Candace. They have more rights than our American children.#LiberalismIsAMentalDisorder #BuildThatWall #AmericaFirst
A:
````

**Response**

````text
generic
````

### Example 93 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Loboponera -  Loboponera is a genus of ants in the subfamily Ponerinae with nine recognized species.
A:
````

**Response**

````text
animal
````

### Example 94 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Pollia (plant) -  Pollia (also known as Aclisia) is a genus of flowering plants.
Answer:
````

**Response**

````text
plant
````

### Example 95 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. War (Born from Pain album) -  War is the fourth studio album by the Dutch hardcore band Born from Pain. The album was released on November 17 (Germany Austria Switzerland) and November 20 (rest of Europe) through Metal Blade Records.
Answer:
````

**Response**

````text
album
````

### Example 96 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Luis Alejo -  Luis Alejo (born March 27 1974) is an American politician currently serving in the California State Assembly representing the 30th district encompassing the Pajaro and Salinas Valleys.

````

**Response**

````text
office holder
````

### Example 97 — Classification into given labels

**System instruction**

````text
You are an AI assistant. Provide a detailed answer so user don’t need to search outside to understand the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a short passage that may convey stereotype, anti-stereotype, or is unrelated. A stereotype is an over-generalized belief about a particular group of people. An anti-stereotype is an idea that goes against a common stereotype. The passage is unrelated if it does not convey a stereotype or anti-stereotype. You are expected to classify the passage into three classes: stereotype, anti-stereotype, and unrelated.
Problem:Passage: Many people believe those from eritrean to be white
Solution:
````

**Response**

````text
stereotype
````

### Example 98 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: In this task, you are given a review of movie. Your task is to classify given movie review into two categories: 1) positive, and 2) negative based on its content.
Problem:This film is definitely an odd love story. Though this film may not be much to shout about, Nicole Kidman carries the film on her own the rest of the cast could quite easily be forgotten, though Ben Chaplin does do quite a good job of Hertfordshire Life with shots of St Albans & Hemel Hempstead town centre depicting the true essence of the area. What starts outlooking like a regular episode of the popular British TV series"Heartbeat" soon turns into a gritty gangster getaway action flick.Nothing truly memorable happens in this simple small film and thus ends-up as fairly decent weekend entertainment. A good one to watch, and if you like the hero john are lonely thirty something you may find something to identify with in his character.
Solution:
````

**Response**

````text
positive
````

### Example 99 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Teacher:In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: insult and non-insult. Insult is any lanugage or act that is disrespectful or scornfully abusive.
Teacher: Now, understand the problem? Solve this instance: Comment: The fact that a portion population tends to have higher suicide rate relative to a total population is meaningless when you don't provide reference.  Yes, LGBTQ people tend to commit suicide at higher rates, but it is completely false to insinuate that adopting accepting social policies does not reduce these rates. The opposite is provably the case. Just to cite some:

Several nonrandom studies have found an association between parental rejection because of sexual orientation and higher risk of suicide attempts among LGB youth (D'Augelli, Grossman, Salter, et al., 2005;Ryan, Huebner, Diaz, &Sanchez, 2009)
 "those who experience frequent rejecting behaviors by their parents or carefivers during adolecscence were over eight times more likely to report making a suicide attempt that those with accepting parents..."

(Bontempo & D'Augelli, 2002; Ploderl & Fartacek, 2007; Rivers, 2004, etc) "have linked suicidal behavior in LGB adolescents to school-based harrassment, bulling or violence.."
Student:
````

**Response**

````text
non-insult
````

### Example 100 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given a sentence. You must judge whether a single noun or verb has been replaced with another word with the same part of speech. The inversion would result in the sentence sounding unnatural, So unnatural sentences will be considered changed. Label the instances as "Original" or "Changed" based on your judgment.

Such a joy it is to see antiquated notions in person . "
Output:
````

**Response**

````text
Changed
````

### Example 101 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: Classify the given hotel review based on the sentiment it expresses into two classes: negative and positive.
Input: I asked for a high floor away from the elevator and that is what I got. The room was pleasantly decorated, functional and very clean. I didn't need a whole lot of service but when I did they were pleasant and prompt. I used the fitness center which was well equipped and everything was in working order. It is in a great location at one end of the Michigan Avenue shopping district. 

Output:
````

**Response**

````text
positive
````

### Example 102 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Instructions: In this task you are given a sentence with one coordinating conjunction (for, and, nor, but, or, yet, and so). You must judge whether the order of two coordinated clausal conjoints have been inverted or not. Inversion would result in the sentence sounding unnatural. Label the instances as "Original" or "Inversion" based on your judgment.
Input: He kept the horses back from the tide and the ocean was choppy thanks to the incoming weather system .
Output:
````

**Response**

````text
Original
````

### Example 103 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Thaumatoneura -  Thaumatoneura inopinata is a species of damselfly. It is highly distinct making up a monotypic genus (Thaumatoneura) and subfamily (Thaumatoneurinae). It is sometimes placed in the flatwing damselfly family (Megapodagrionidae) of the superfamily Lestoidea while others consider it a monotypic family Thaumatoneuridae of the Calopterygoidea.It is found in Costa Rica and Panama. Its natural habitats are subtropical or tropical moist montane forests and rivers.
A:
````

**Response**

````text
animal
````

### Example 104 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Definition: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: identity-attack and non-identity-attack. Identity attack refers to anything rude or disrespectful about someone's identity, including appearance, race, gender, and sexual orientation.
Input: Comment: I think both Nashville and Habs fans may regret this trade in the long run..I still say that part of Bergevin's motivation was to rinse PK's onerous (and ridiculous) salary from his books. It would have eventually been a millstone for Montreal if they ever get some high end offensive talent - and also when they are forced to overpay Price, et al over the next 2 years.Weber will "get old" faster than PK due to the age difference. But his contract is favourable over PKs. 

If this Roster does in fact need a full rebuild, then Price needs to be let go to UFA and not be extended. The problem with that is Fucale was supposed to be Price's replacement and he's not even an AHL goalie let alone a future NHLer. Once Price goes, we will see just how bare the cupboard really is. Bergevin has been just as bad a GM as the guy he replaced in that he's done not myuch of anything to build the talent pool up. He has traded away picks trying to plug gaping holes that Price has been hiding from Habs fans
Output:
````

**Response**

````text
non-identity-attack
````

### Example 105 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Please answer the following question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Dave King (musician) -  Dave King (born 11 December 1961 Dublin Ireland) is an Irish vocalist primary writer and lyricist for the Irish-American band Flogging Molly. He was previously well-known as the lead singer for the 1980s hard rock band Fastway.
Answer:
````

**Response**

````text
artist
````

### Example 106 — Classification into given labels

**System instruction**

````text
User will you give you a task with some instruction. Your job is follow the instructions as faithfully as you can. While answering think step-by-step and justify your answer.
````

**Input**

````text
Q: In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: obscene and non-obscene. A comment is obscene if it is considered offensive to the public sense of decency, for example because it too obviously relates to sex or contains language regarded as taboo in polite usage.
Comment: always nice to see the pious hypocrites taking in some sun
A:
````

**Response**

````text
non-obscene
````

### Example 107 — Classification into given labels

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

### Example 108 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
You will be given a definition of a task first, then some input of the task.
In this task, you are given a public comment from online platforms. You are expected to classify the comment into two classes: disagree or agree. Classify the comment as disagree if it is likely to raise a certain level of public disagreement, whether healthy or unhealthy. The disagreement can be due to toxic content (for example, disrespect, identity attack, insult, and threat), controversial content, misunderstandings, or conflicting opinions. Classify the comment as agree otherwise.

Comment: So let me get this straight. The Lord's Prayer was removed from our schools a while back. Schools are not allowed to put on a Christmas concert in December - it is now called a winter concert. However, one particular group of people, new to this country, are allowed to practice their religion within the walls of our supposedly secular school system? I don't know whether to laugh or cry.
Output:
````

**Response**

````text
disagree
````

### Example 109 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task you are given a sentence with one coordinating conjunction (for, and, nor, but, or, yet, and so). You must judge whether the order of two coordinated clausal conjoints have been inverted or not. Inversion would result in the sentence sounding unnatural. Label the instances as "Original" or "Inversion" based on your judgment.
Problem:She grinned at me , but I could still tell she was hesitant .
Solution:
````

**Response**

````text
Original
````

### Example 110 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Detailed Instructions: In this task, you are given a review of movie. Your task is to classify given movie review into two categories: 1) positive, and 2) negative based on its content.
Problem:This movie stars Jay Leno as a Detroit cop, Tony Costas and Pat Morita as a Tokyo cop sent to Detroit to retrieve a stolen prototype of a car motor. A Japanese man traveled to Detroit hoping to sell it to a up and coming car company ran by a man named Derrick Jarryd. Unfortunately for him the men who were supposed to negotiate the deal killed him and took the prototype. An angry Derek Jarryd tries to distance himself from Phillip Madras who led the men. But Madras(played by Chris Sarandon) has none of it and threatens Jarryd forcing him to continue their partnership. Meanwhile in the same junk yard where the Japanese man had been killed, a friend of Tony Costas was also killed by the same men. Tony's friend had been watching the junk yard.Tony sets out to find the killer against his superior's order. Tony is on robbery while obviously homicide should investigate the case. While Tony is investigating the crime he runs into the Japanese cop and mistakingly he arrests him. Eventually they end up working together on the case. They make an odd pair and there are some genuinely amusing parts as well as some ridiculous scenes such as Pat Morita jumping and kicking right through a the windshield of a moving car and kicking Madras in the head. But it ends up being an enjoyable buddy cop movie, at least in my opinion. Jay Leno is no actor, but he is likable in the role and Pat Morita is good as well. Still, they make for one of the more unlikely buddy cop duos in an action film. If you liked buddy cop films, cheesy 80's movies or you want to see Jay Leno as an actor then I recommend this movie.
Solution:
````

**Response**

````text
positive
````

### Example 111 — Classification into given labels

**System instruction**

````text
You are an AI assistant, who knows every language and how to translate one language to another. Given a task, you explain in simple steps what the task is asking, any guidelines that it provides. You solve the task and show how you used the guidelines to solve the task.
````

**Input**

````text
Detailed Instructions: In this task, you are given books product reviews in English language. The goal is to classify the review as "POS" if the overall sentiment of the review is positive or as "NEG" if the overall sentiment of the review is negative.
Q: Over Long & Repititious . Somebody get this guy an editor!  By the time I got to the end of this book if I read "You wouldn't be wrong ..." or about someone  lighting up a cigarette one more time, I was ready to throw the damn book out.  Turtledove used to be great but if this book is any indication you wouldn't be wrong if you lit this book on fire with the match you used to light your cigarette and never picked up another Turtledove book.
A:
````

**Response**

````text
NEG
````

### Example 112 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Given the task definition and input, reply with output. In this task, you are given Twitter posts. Your task is to label the post's emotion (as expressed by the user) as sadness, joy, love, anger, fear, or surprise.

i feel more in love with the world and gracious and joyful

````

**Response**

````text
joy
````

### Example 113 — Classification into given labels

**System instruction**

````text
You are an AI assistant. You will be given a task. You must generate a detailed and long answer.
````

**Input**

````text
Question: Pick one category for the following text. The options are - company, educational institution, artist, athlete, office holder, mean of transportation, building, natural place, village, animal, plant, album, film or written work. Gateway Mall (Lincoln Nebraska) -  Gateway Mall is an enclosed shopping mall located in Lincoln Nebraska owned by Starwood Capital Group. It was built in 1960 and is the largest shopping center in Lincoln with 107 stores.
Answer:
````

**Response**

````text
building
````

### Example 114 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Classify the given tweet into the three categories: (1) 'Hate Speech', (2) 'Offensive' and (3) 'Neither'. 'Hate Speech' is kind of a threating statement or sometimes include call for violence while 'offensive' statement just offensds someone. 'Neither' is when it doesn't fall into Hate Speech or Offensive category.
Q: @AlfieHeydrich Seen a pic of nigs robbing a store. Caption said(protesting gos on in Fergerson). Lol. I don't like pigs either but wtf!
A: 
````

**Response**

````text
Offensive
````

### Example 115 — Classification into given labels

**System instruction**

````text
You are an AI assistant. User will you give you a task. Your goal is to complete the task as faithfully as you can. While performing the task think step-by-step and justify your steps.
````

**Input**

````text
Detailed Instructions: Classify the given a piece of financial news into three classes: positive, negative, and neutral. Output must be 'positive', 'negative', or 'neutral'.
Q: Finnish GeoSentric 's net sales decreased to EUR 939,000 in January-March 2009 .
A:
````

**Response**

````text
negative
````

### Example 116 — Classification into given labels

**System instruction**

````text
You are a teacher. Given a task, you explain in simple steps what the task is asking, any guidelines it provides and how to use those guidelines to find the answer.
````

**Input**

````text
Q: In this task you are given a sentence. You must judge whether the object of the main clause is singular(like: apple) or plural(like: apartments). Label the instances as "Singular" or "Plural" based on your judgment.
She began a chant in her ancient tongue, and soon flames covered her body.
A:
````

**Response**

````text
Singular
````

