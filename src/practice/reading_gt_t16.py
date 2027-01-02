from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Pet Care While You Are Away", [
 ("A", "<b>Paws at Home.</b> A sitter visits your home twice a day to feed and walk your dog or cat and keep it company. We also water plants and collect your post. $25 per day. All sitters are insured and have had their backgrounds checked."),
 ("B", "<b>Green Acres Kennels.</b> Dogs stay in heated indoor kennels, each with its own outdoor run, on a farm just outside the city. Proof of vaccination is required. $30 per day, with discounts for stays of over two weeks. Collection from your home can be arranged for an extra charge."),
 ("C", "<b>Whiskers Cat Hotel.</b> Cats only. Each guest has a private room with a window and a climbing frame. We send owners a photo by text every day. Cats with medical needs can be looked after by our trained nurse. $18 per night."),
 ("D", "<b>HomeSwap Pets.</b> An online service that connects pet owners with travelers who look after pets in return for free accommodation in the owner's home. Annual membership $120, with no daily charge. Owners and sitters should meet before the booking is confirmed."),
 ("E", "<b>Happy Tails Day Care.</b> Daytime care for dogs, Monday to Friday, 7 am to 7 pm, with group play and walks in the park. Not suitable for owners going away overnight. $22 per day."),
], [
 group("Look at the five pet care services, A to E. For which service are the following statements true? You may use any letter more than once.", [
  m("It only accepts one kind of animal.", "C", "'Cats only.'", "শুধু এক ধরনের প্রাণী নেয়: C।"),
  m("Owners pay a yearly fee instead of a daily price.", "D", "'Annual membership $120, with no daily charge.'", "দৈনিক নয়, বার্ষিক ফি: D।"),
  m("It offers to pick up the animal for an additional cost.", "B", "'Collection from your home can be arranged for an extra charge.'", "বাড়তি খরচে বাড়ি থেকে নিয়ে যায়: B।"),
  m("Owners receive daily pictures of their pet.", "C", "'We send owners a photo by text every day.'", "মালিক প্রতিদিন ছবি পান: C।"),
  m("It cannot be used by people who will be away at night.", "E", "'Not suitable for owners going away overnight.'", "রাতে বাইরে থাকলে চলবে না: E।"),
  m("Longer stays are cheaper per day.", "B", "'Discounts for stays of over two weeks.'", "দীর্ঘ থাকায় দৈনিক খরচ কম: B।"),
  m("It includes some help with the house as well as the pet.", "A", "'We also water plants and collect your post.'", "প্রাণীর পাশাপাশি বাড়ির কাজও: A।"),
 ], options=[("A", "Paws at Home"), ("B", "Green Acres Kennels"), ("C", "Whiskers Cat Hotel"), ("D", "HomeSwap Pets"), ("E", "Happy Tails Day Care")]),
]),
rpart("Section 1 (continued): Free Home Energy Checks", [
 ("", "The city council is offering free home energy checks to help residents reduce their energy bills. The scheme is open to all households in the city, whether they own or rent their home, but priority will be given to residents over 70 and to families receiving housing support."),
 ("", "During the visit, which lasts about 90 minutes, a trained adviser will look at your heating system, insulation, windows and appliances, and may use a thermal camera to find places where heat is escaping. You do not need to prepare anything, but it is helpful to have a recent energy bill available."),
 ("", "After the visit, you will receive a written report with recommendations, listed in order of how much money each could save. Simple measures, such as fitting draft excluders to doors, will be carried out on the day at no cost."),
 ("", "Some residents may be eligible for grants towards larger improvements, such as loft or wall insulation. The adviser will explain whether you qualify. Tenants must obtain their landlord's permission before any building work is done."),
 ("", "To book, call the Energy Advice Line or complete the form on the council website. Due to high demand, there is currently a waiting time of around six weeks."),
], [
 group(TFNG, [
  tf("Only homeowners can apply for an energy check.", "FALSE", "'Whether they own or rent their home.'", "শুধু বাড়ির মালিকরা আবেদন করতে পারেন: মিথ্যা।"),
  tf("Older residents will be offered appointments first.", "TRUE", "'Priority will be given to residents over 70.'", "বয়স্করা আগে সুযোগ পাবেন: সত্য।"),
  tf("Residents must prepare documents before the visit.", "FALSE", "'You do not need to prepare anything.'", "পরিদর্শনের আগে কাগজপত্র প্রস্তুত করতে হবে: মিথ্যা।"),
  tf("The report lists the recommendations starting with those that save the most money.", "TRUE", "'Listed in order of how much money each could save.'", "সবচেয়ে বেশি সাশ্রয়ী সুপারিশ আগে: সত্য।"),
  tf("Advisers can install new boilers on the day of the visit.", "NOT GIVEN", "Only simple measures such as draft excluders are mentioned as done on the day. Boilers are not mentioned.", "পরিদর্শনের দিন নতুন বয়লার বসানো যায় কিনা: উল্লেখ নেই।"),
  tf("All residents can get a grant for wall insulation.", "FALSE", "'Some residents may be eligible for grants.'", "সব বাসিন্দা দেয়াল ইনসুলেশনের অনুদান পান: মিথ্যা।"),
  tf("Appointments are currently available within a few days.", "FALSE", "'There is currently a waiting time of around six weeks.'", "এখন কয়েক দিনের মধ্যে অ্যাপয়েন্টমেন্ট মেলে: মিথ্যা।"),
 ]),
]),
rpart("Section 2: Handling Customer Complaints", [
 ("", "Every complaint is an opportunity to improve our service and to keep a customer who might otherwise go elsewhere. All staff who deal with customers should follow these steps."),
 ("", "First, listen carefully without interrupting, and let the customer explain the problem fully. Even if you believe the complaint is unfair, avoid arguing or becoming defensive. Apologize for the inconvenience the customer has experienced. This does not mean admitting that the company was at fault."),
 ("", "Next, record the details of the complaint on the customer service system, including the customer's contact details and what they would like us to do. Every complaint must be given a reference number, which should be passed to the customer."),
 ("", "If you can solve the problem immediately, for example by replacing a faulty item, do so. Staff may offer refunds of up to $50 without asking a supervisor. Larger refunds, or any offer of compensation, must be approved by the duty manager."),
 ("", "If the problem cannot be solved straight away, tell the customer what will happen next and when they can expect to hear from us. We aim to give a full response to all complaints within five working days. Complaints that involve safety must be reported to the health and safety officer on the same day."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Staff should listen to the customer without ___.", "interrupting", "'Listen carefully without interrupting.'", "বাধা না দিয়ে শুনতে হবে।"),
  gap("Staff should not argue or become ___.", "defensive", "'Avoid arguing or becoming defensive.'", "তর্ক বা আত্মরক্ষামূলক হওয়া চলবে না।"),
  gap("Each complaint receives a ___, which is given to the customer.", "reference number", "'Every complaint must be given a reference number.'", "প্রতিটি অভিযোগে রেফারেন্স নম্বর।"),
  gap("Staff can give refunds up to ___ without a supervisor.", ["$50", "50"], "'Staff may offer refunds of up to $50 without asking a supervisor.'", "সুপারভাইজার ছাড়া ৫০ ডলার পর্যন্ত ফেরত।"),
  gap("Compensation must be approved by the ___.", "duty manager", "'Must be approved by the duty manager.'", "ক্ষতিপূরণে ডিউটি ম্যানেজারের অনুমোদন।"),
  gap("A full response should be given within five ___.", "working days", "'Within five working days.'", "পাঁচ কর্মদিবসের মধ্যে পূর্ণ উত্তর।"),
 ]),
]),
rpart("Section 2 (continued): First Aid at Work", [
 ("", "The company has trained first aiders on every floor. Their names and phone extensions are displayed on green signs beside the lifts. First aiders have completed a three-day course and must attend a refresher course every three years."),
 ("", "First aid kits are kept in the kitchen on each floor. If you use anything from a kit, please tell the office manager so that it can be replaced. A defibrillator, which can be used to restart the heart, is located at the main reception desk. It gives spoken instructions and can be used safely by anyone, even without training."),
 ("", "In an emergency, call a first aider and, if the situation is serious, call an ambulance immediately. Do not wait for the first aider to arrive before calling. After calling an ambulance, inform reception so that a member of staff can meet the paramedics at the entrance and guide them to the right place."),
 ("", "All injuries at work, however minor, must be recorded in the accident book, which is kept at reception. Staff who would like to become first aiders should speak to the Human Resources department. The company pays for the training, and first aiders receive an additional payment each month."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("First aiders' names are on ___ signs beside the lifts", "green", "'Displayed on green signs beside the lifts.'", "সবুজ চিহ্নে নাম দেওয়া।"),
  gap("Refresher course: every ___ years", ["three", "3"], "'Must attend a refresher course every three years.'", "প্রতি তিন বছরে রিফ্রেশার কোর্স।"),
  gap("First aid kits: in the ___ on each floor", "kitchen", "'First aid kits are kept in the kitchen on each floor.'", "প্রতিটি তলার রান্নাঘরে ফার্স্ট এইড কিট।"),
  gap("Tell the office ___ if you use something from a kit", "manager", "'Please tell the office manager.'", "কিট ব্যবহার করলে অফিস ম্যানেজারকে জানান।"),
  gap("The defibrillator gives spoken ___", "instructions", "'It gives spoken instructions.'", "ডিফিব্রিলেটর মুখে নির্দেশনা দেয়।"),
  gap("After calling an ambulance, inform ___", "reception", "'After calling an ambulance, inform reception.'", "অ্যাম্বুলেন্স ডাকার পর রিসেপশনে জানান।"),
  gap("First aiders get an extra payment every ___", "month", "'First aiders receive an additional payment each month.'", "ফার্স্ট এইডাররা প্রতি মাসে বাড়তি অর্থ পান।"),
 ]),
]),
rpart("Section 3: The Puzzle That Conquered the World", [
 ("", "On 21 December 1913, readers of the New York World newspaper found something unusual in the Sunday entertainment section. Among the jokes and riddles was a diamond-shaped grid of empty squares, with a list of clues. Readers were invited to fill in the squares with words that fitted the clues and crossed each other. The puzzle had been created by Arthur Wynne, a journalist who had been born in Liverpool, England, and had moved to the United States as a young man. He called it a 'word-cross'."),
 ("", "Wynne did not invent the idea of interlocking words from nothing. Simpler word squares, in which the same words can be read across and down, had existed since ancient times, and puzzles for children had appeared in nineteenth-century magazines. But Wynne's puzzle was larger and more flexible, with separate clues for words in different directions, and it proved immediately popular. Within a few weeks, the name had changed to 'cross-word', reportedly after a mistake by the typesetters, and the World began to publish a new puzzle every week."),
 ("", "For about a decade, the crossword remained a feature of only a few newspapers. Then, in 1924, two young publishers in New York, Richard Simon and Max Schuster, decided to produce a book of crossword puzzles. It was their first publication, and it came with a pencil attached. Many people in the publishing business expected it to fail, but it became a best-seller, and the company went on to become one of the largest publishers in America. Within months, there was a national craze. People solved crosswords on trains and buses, dictionaries sold in large numbers, and songs and plays were written about the new obsession."),
 ("", "Not everyone approved. Critics complained that crosswords wasted time that could be spent on more useful activities, and some newspapers predicted that the craze would soon pass. In Britain, the fashion arrived a little later, and at first it was treated with suspicion. The Times, one of the country's most respected newspapers, did not publish its first crossword until 1930. The New York Times held out even longer. It finally introduced a Sunday crossword in 1942, a few months after the United States entered the Second World War, partly in the belief that readers would welcome something to take their minds off the grim news."),
 ("", "Over time, the American and British styles developed in different directions. American crosswords usually have clues that are straightforward definitions, although they often involve clever wordplay, and their grids have every letter checked by words in both directions. British newspapers, by contrast, developed the cryptic crossword, in which each clue contains both a definition and a second, hidden route to the answer, such as an anagram or a word concealed inside the clue. Solving cryptic clues requires learning a set of conventions, and regular solvers often describe a strong sense of satisfaction when the answer finally becomes clear."),
 ("", "Crosswords have occasionally played a part in real history. In 1942, the British newspaper the Daily Telegraph organized a competition in which readers had to solve one of its crosswords against the clock. Some of those who finished it quickly were later contacted and invited to work as codebreakers at Bletchley Park, the secret center where German military messages were decoded. Two years later, in the weeks before the Allied invasion of France, several code words connected with the operation, including 'Overlord', 'Omaha' and 'Utah', appeared as answers in the same newspaper's crossword. The security services investigated the compiler, a schoolteacher, but concluded that it was a coincidence. Many years later, one of his former pupils suggested that he might have heard the words from soldiers camped near the school and passed them on to his teacher without knowing their meaning."),
 ("", "Today, crosswords appear in newspapers, magazines and apps around the world, in dozens of languages. Some people solve them to relax, others to compete, and many because they believe puzzles help to keep the mind active as they grow older. Scientific evidence on that last point is mixed. But whatever its benefits, the simple grid that Arthur Wynne created more than a century ago has proved to be one of the most lasting forms of entertainment ever printed."),
], [
 group(TFNG, [
  tf("Arthur Wynne was born in the United States.", "FALSE", "He 'had been born in Liverpool, England'.", "আর্থার উইন যুক্তরাষ্ট্রে জন্মেছিলেন: মিথ্যা।"),
  tf("Wynne's first puzzle was shaped like a diamond.", "TRUE", "'A diamond-shaped grid of empty squares.'", "উইনের প্রথম ধাঁধা হীরার আকারের: সত্য।"),
  tf("Puzzles based on crossing words had never existed before 1913.", "FALSE", "'Simpler word squares... had existed since ancient times.'", "১৯১৩ সালের আগে এমন ধাঁধা ছিল না: মিথ্যা।"),
  tf("Wynne was paid extra by the World for each puzzle.", "NOT GIVEN", "Wynne's pay is not mentioned.", "প্রতিটি ধাঁধার জন্য উইন বাড়তি টাকা পেতেন কিনা: উল্লেখ নেই।"),
  tf("Publishing professionals were confident that the first crossword book would succeed.", "FALSE", "'Many people in the publishing business expected it to fail.'", "প্রকাশকরা নিশ্চিত ছিলেন বইটি সফল হবে: মিথ্যা।"),
  tf("The Times published crosswords before the New York Times did.", "TRUE", "The Times began in 1930. The New York Times 'held out even longer', until 1942.", "দ্য টাইমস নিউ ইয়র্ক টাইমসের আগে শব্দজট ছাপে: সত্য।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why did the New York Times introduce a crossword in 1942?", ["to compete with the World", "to give readers a distraction from war news", "because Wynne asked it to", "to recruit codebreakers"], "B", "'Readers would welcome something to take their minds off the grim news.'", "যুদ্ধের খবর থেকে মন সরাতে।"),
  mcq("What is special about a cryptic crossword clue?", ["It has no definition.", "It contains a definition and a hidden route to the answer.", "It is always an anagram.", "It uses pictures."], "B", "'Each clue contains both a definition and a second, hidden route to the answer.'", "সংজ্ঞা ও লুকানো সূত্র দুটোই থাকে।"),
  mcq("What did the security services conclude about the 1944 code words?", ["The compiler was a spy.", "They appeared by coincidence.", "They had been sent by the enemy.", "The newspaper had been warned."], "B", "'Concluded that it was a coincidence.'", "কাকতালীয় বলে সিদ্ধান্ত।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Wynne called his puzzle a '___'.", ["word-cross", "wordcross"], "'He called it a \"word-cross\".'", "উইন ধাঁধাটির নাম দেন 'ওয়ার্ড-ক্রস'।"),
  gap("The first crossword book came with a ___ attached.", "pencil", "'It came with a pencil attached.'", "প্রথম বইয়ের সাথে পেনসিল ছিল।"),
  gap("Some fast solvers were invited to work as ___.", "codebreakers", "'Invited to work as codebreakers at Bletchley Park.'", "দ্রুত সমাধানকারীদের কোড ভাঙার কাজে ডাকা হয়।"),
  gap("The 1944 crossword compiler worked as a ___.", "schoolteacher", "'The security services investigated the compiler, a schoolteacher.'", "শব্দজট নির্মাতা ছিলেন স্কুলশিক্ষক।"),
 ]),
]),
]
