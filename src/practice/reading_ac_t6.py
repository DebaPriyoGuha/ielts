from lib import *
from reading_ac_t1 import TFNG, YNNG

PARTS = [
rpart("Salt: A Valuable Mineral", [
 ("", "Today salt is cheap and found on every kitchen table, but for most of human history it was a precious resource. The human body needs salt to function, and once people began to farm and eat more grain and less meat, they needed to add salt to their diet. Salt also made it possible to preserve food, especially meat and fish, long before refrigerators existed."),
 ("", "People obtained salt in two main ways. In warm coastal regions, seawater was left in shallow pools so that the sun could evaporate the water, leaving salt crystals behind. Inland, salt was mined from underground deposits left by ancient seas. One of the oldest known salt mines, at Hallstatt in the Austrian Alps, was worked more than three thousand years ago, and the salt there helped to preserve the tools and clothing of ancient miners."),
 ("", "Because salt was essential and could not be produced everywhere, it became an important trade good. Caravans of camels carried blocks of salt across the Sahara Desert to markets in West Africa, where it was sometimes traded for gold. Many old roads in Europe were built partly to transport salt from mines and coasts to inland towns."),
 ("", "Governments soon realized that salt could be taxed. Since everyone needed it, a salt tax raised money reliably, but it fell most heavily on the poor. In France, an unpopular salt tax known as the gabelle lasted for centuries and was one of the grievances that contributed to the French Revolution. In 1930, in India, Mahatma Gandhi led a march of about 390 kilometers to the sea to make salt in protest against the British salt tax, an event that drew worldwide attention to the independence movement."),
 ("", "Salt lost much of its economic importance in the nineteenth and twentieth centuries. New geological surveys revealed huge underground deposits, and modern mining made salt plentiful. Refrigeration and canning also reduced the need to preserve food with salt."),
 ("", "Today, the challenge is often too much salt rather than too little. Health authorities recommend that adults eat less than five grams a day, but many people eat about twice that amount, mostly in processed foods such as bread, ready meals and snacks. High salt intake is linked to high blood pressure, which increases the risk of heart disease and stroke."),
], [
 group(TFNG, [
  tf("People needed more salt after they started farming.", "TRUE", "'Once people began to farm and eat more grain and less meat, they needed to add salt to their diet.'", "চাষাবাদ শুরুর পর মানুষের বেশি লবণ দরকার হয়: সত্য।"),
  tf("Salt from the sea was produced mainly in cold regions.", "FALSE", "Seawater was evaporated 'in warm coastal regions'.", "সমুদ্রের লবণ মূলত ঠান্ডা অঞ্চলে তৈরি হত: মিথ্যা।"),
  tf("Salt helped to preserve objects belonging to ancient miners at Hallstatt.", "TRUE", "'The salt there helped to preserve the tools and clothing of ancient miners.'", "হলস্টাটে লবণ প্রাচীন খনিশ্রমিকদের জিনিস সংরক্ষণ করেছে: সত্য।"),
  tf("In West Africa, salt was always more valuable than gold.", "NOT GIVEN", "Salt was 'sometimes traded for gold', but its value compared with gold is not stated.", "পশ্চিম আফ্রিকায় লবণ সবসময় সোনার চেয়ে দামি ছিল কিনা: উল্লেখ নেই।"),
  tf("Salt taxes affected rich and poor people equally.", "FALSE", "'It fell most heavily on the poor.'", "লবণ কর ধনী-গরিব সবার উপর সমানভাবে পড়ত: মিথ্যা।"),
  tf("Gandhi's march to the sea was about 390 kilometers long.", "TRUE", "'A march of about 390 kilometers to the sea.'", "গান্ধীর সমুদ্রযাত্রা প্রায় ৩৯০ কিলোমিটার: সত্য।"),
  tf("Most of the salt people eat today comes from salt added at the table.", "FALSE", "It comes 'mostly in processed foods such as bread, ready meals and snacks'.", "আজকের বেশিরভাগ লবণ টেবিলে যোগ করা লবণ থেকে আসে: মিথ্যা।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("Salt was used to ___ meat and fish.", "preserve", "'Salt also made it possible to preserve food, especially meat and fish.'", "মাংস ও মাছ সংরক্ষণে লবণ ব্যবহৃত হত।"),
  gap("Camels carried salt across the ___.", "Sahara", "'Across the Sahara Desert.'", "উট সাহারা মরুভূমি পার হয়ে লবণ নিত।"),
  gap("The French salt tax was called the ___.", "gabelle", "'A salt tax known as the gabelle.'", "ফ্রান্সের লবণ করের নাম গাবেল।"),
  gap("Modern ___ made salt plentiful.", "mining", "'Modern mining made salt plentiful.'", "আধুনিক খনন লবণকে সহজলভ্য করেছে।"),
  gap("Adults should eat less than ___ grams a day.", ["5", "five"], "'Less than five grams a day.'", "প্রাপ্তবয়স্কদের দিনে ৫ গ্রামের কম খাওয়া উচিত।"),
  gap("Too much salt is linked to high blood ___.", "pressure", "'Linked to high blood pressure.'", "বেশি লবণ উচ্চ রক্তচাপের সাথে যুক্ত।"),
 ]),
]),
rpart("Farming Upwards", [
 ("A", "By 2050, the world's population is expected to approach ten billion, and around two thirds of people are likely to live in cities. Feeding them will require more food, yet good farmland is limited and often far from where people live. One proposed solution is vertical farming: growing crops indoors in stacked layers, often inside warehouses or purpose-built towers in or near cities."),
 ("B", "Vertical farms do not use soil. Most rely on hydroponics, in which plant roots sit in water containing dissolved nutrients, or aeroponics, in which roots hang in the air and are sprayed with a nutrient mist. Instead of sunlight, the plants receive light from LED lamps, which can be tuned to the colors that plants use most efficiently for growth."),
 ("C", "Supporters list many advantages. Because the environment is fully controlled, crops can be grown all year round, regardless of the weather or season. Water is recycled, so vertical farms can use up to ninety-five percent less water than conventional fields. Pests are rare indoors, so pesticides are usually unnecessary. And because the farms are close to customers, vegetables can reach shops within hours of being harvested, reducing transport and waste."),
 ("D", "The biggest problem is energy. Replacing the sun with electric light is expensive, and in places where electricity comes mainly from fossil fuels, a vertical farm may produce more greenhouse gas emissions per kilogram of lettuce than a field and a truck. Heating, cooling and ventilation add further costs. Several well-funded vertical farming companies have gone out of business in recent years, largely because their running costs were too high."),
 ("E", "These costs explain why vertical farms currently grow only a narrow range of crops. Leafy greens, herbs and strawberries are well suited, because they grow quickly, stay small and sell at high prices. Staple crops such as wheat and rice, by contrast, need too much space and light to be grown profitably indoors, and they are cheap to grow in fields."),
 ("F", "Researchers are working on ways to reduce costs. More efficient LEDs, robots that plant and harvest crops, and the use of cheap renewable electricity at times of low demand could all help. Some farms are being built next to power stations or data centers so that they can use waste heat."),
 ("G", "Most experts therefore see vertical farming as a complement to traditional agriculture rather than a replacement. It may be most valuable in places with little farmland or a harsh climate, such as desert cities or remote northern communities, where fresh vegetables would otherwise have to be transported over long distances."),
], [
 group("The passage has seven paragraphs, A to G. Which paragraph contains the following information? You may use any letter more than once.", [
  m("examples of companies failing", "D", "'Several well-funded vertical farming companies have gone out of business.'", "কোম্পানি ব্যর্থ হওয়ার উদাহরণ: D।"),
  m("a description of growing plants without soil", "B", "'Vertical farms do not use soil... hydroponics... aeroponics.'", "মাটি ছাড়া চাষের বর্ণনা: B।"),
  m("reasons why some crops are unsuitable for vertical farms", "E", "'Staple crops such as wheat and rice... need too much space and light.'", "কিছু ফসল কেন উপযোগী নয়: E।"),
  m("places where vertical farming may be especially useful", "G", "'Desert cities or remote northern communities.'", "যেখানে উল্লম্ব চাষ বিশেষ উপকারী: G।"),
  m("the use of heat produced by other industries", "F", "'Built next to power stations or data centers so that they can use waste heat.'", "অন্য শিল্পের তাপ ব্যবহার: F।"),
 ], options=[("A", "Paragraph A"), ("B", "Paragraph B"), ("C", "Paragraph C"), ("D", "Paragraph D"), ("E", "Paragraph E"), ("F", "Paragraph F"), ("G", "Paragraph G")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("In aeroponics, plant roots", ["grow in soil.", "sit in nutrient water.", "hang in the air and are sprayed.", "receive no nutrients."], "C", "'Roots hang in the air and are sprayed with a nutrient mist.'", "অ্যারোপনিক্সে শিকড় বাতাসে ঝোলে ও পুষ্টির কুয়াশা পায়।"),
  mcq("Why are pesticides usually unnecessary in vertical farms?", ["The plants are genetically modified.", "Pests are rare indoors.", "LED light kills insects.", "The crops grow too fast."], "B", "'Pests are rare indoors.'", "ঘরের ভেতরে পোকামাকড় কম, তাই কীটনাশক লাগে না।"),
  mcq("According to paragraph D, a vertical farm may cause more emissions than a field when", ["its electricity comes mainly from fossil fuels.", "it grows strawberries.", "it is built in a desert.", "it uses robots."], "A", "'In places where electricity comes mainly from fossil fuels.'", "বিদ্যুৎ জীবাশ্ম জ্বালানি থেকে এলে নির্গমন বেশি হতে পারে।"),
  mcq("Why are leafy greens suitable for vertical farms?", ["They need a lot of space.", "They grow quickly and sell at high prices.", "They are cheap to grow in fields.", "They need no light."], "B", "'They grow quickly, stay small and sell at high prices.'", "শাক দ্রুত বাড়ে, ছোট থাকে ও দামে বিক্রি হয়।"),
 ]),
 group("Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("Instead of sunlight, plants get light from ___.", ["LED lamps", "LEDs"], "'The plants receive light from LED lamps.'", "সূর্যের বদলে এলইডি বাতি থেকে আলো পায়।"),
  gap("Because the environment is controlled, crops grow ___.", "all year", "'Crops can be grown all year round.'", "নিয়ন্ত্রিত পরিবেশে সারা বছর ফসল হয়।"),
  gap("Vertical farms can use up to 95% less ___.", "water", "'Up to ninety-five percent less water.'", "এরা প্রায় ৯৫% কম পানি ব্যবহার করতে পারে।"),
  gap("Experts see vertical farming as a ___ to traditional agriculture.", "complement", "'A complement to traditional agriculture rather than a replacement.'", "বিশেষজ্ঞরা একে প্রচলিত কৃষির পরিপূরক মনে করেন।"),
 ]),
]),
rpart("Who Owns the Past?", [
 ("", "Walk through the great museums of Europe and North America, and you will see objects from every corner of the world: sculptures from Greece, bronzes from West Africa, carvings from the Pacific. Many of these objects were acquired fairly, through purchase or exchange. Others, however, were taken during wars or under colonial rule, when the people who made them had little power to refuse. In recent years, demands for their return have grown louder, and I believe that, in many cases, museums should agree."),
 ("", "The case of the Benin Bronzes is perhaps the clearest. In 1897, British soldiers attacked Benin City, in what is now Nigeria, and took thousands of brass and bronze sculptures from the royal palace. The objects were sold and spread to museums across Europe and America. In 2022, Germany agreed to transfer ownership of more than a thousand Benin Bronzes in its museums to Nigeria, and several other institutions have returned items."),
 ("", "Museums that resist return often make three arguments. The first is that they can care for objects better than museums in the countries of origin. This may once have been true in some places, but it sounds increasingly outdated, and it is hard to see why a lack of resources should give one nation permanent ownership of another's heritage. Where support is needed, wealthy museums could help to build and train, rather than simply keep."),
 ("", "The second argument is legal. Some national museums are forbidden by law from permanently giving away items in their collections. This is a real obstacle, but laws are made by people and can be changed if there is the political will to do so."),
 ("", "The third and most interesting argument is that 'universal museums' allow visitors to compare cultures side by side, in one place, and that this encourages understanding between peoples. I find this partly convincing. Seeing objects from many cultures together can be inspiring. But the argument would be stronger if the visitors were as global as the collections; in practice, most people in the countries of origin will never be able to travel to see their own heritage abroad."),
 ("", "None of this means that every foreign object should be sent home. Many items were exchanged or sold legally, and some countries of origin do not want certain items back. Each case should be judged on its own history. What matters is that museums investigate how their collections were acquired and respond honestly when the answer is uncomfortable. Long-term loans, shared research and joint exhibitions can also build trust where full return is not yet possible."),
], [
 group(YNNG, [
  yn("All objects in Western museums were taken unfairly.", "NO", "'Many of these objects were acquired fairly, through purchase or exchange.'", "পশ্চিমা জাদুঘরের সব বস্তু অন্যায়ভাবে নেওয়া: না।"),
  yn("Museums should agree to many requests for the return of objects.", "YES", "'I believe that, in many cases, museums should agree.'", "অনেক ক্ষেত্রে জাদুঘরের ফেরত দিতে রাজি হওয়া উচিত: হ্যাঁ।"),
  yn("The argument that Western museums care for objects better is becoming outdated.", "YES", "'It sounds increasingly outdated.'", "পশ্চিমা জাদুঘর ভালো যত্ন নেয়, এই যুক্তি পুরনো হয়ে যাচ্ছে: হ্যাঁ।"),
  yn("Laws that prevent museums from giving away objects can never be changed.", "NO", "'Laws are made by people and can be changed.'", "জাদুঘরের আইন কখনো পরিবর্তন করা যায় না: না।"),
  yn("Universal museums attract more visitors than national museums.", "NOT GIVEN", "The writer does not compare visitor numbers.", "সর্বজনীন জাদুঘরে বেশি দর্শক আসে কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What happened in 1897?", ["Germany returned bronzes to Nigeria.", "British soldiers took sculptures from Benin City.", "A museum was built in Benin City.", "The bronzes were made."], "B", "'British soldiers attacked Benin City... and took thousands of brass and bronze sculptures.'", "১৮৯৭ সালে ব্রিটিশ সৈন্যরা বেনিন সিটি থেকে ভাস্কর্য নিয়ে যায়।"),
  mcq("What does the writer suggest wealthy museums could do?", ["keep objects until other museums improve", "help other museums build and train staff", "buy more objects", "close their foreign galleries"], "B", "'Wealthy museums could help to build and train, rather than simply keep.'", "ধনী জাদুঘর অন্যদের গড়তে ও প্রশিক্ষণে সাহায্য করতে পারে।"),
  mcq("What is the writer's view of the 'universal museum' argument?", ["It is completely convincing.", "It is partly convincing.", "It is illegal.", "It has no value at all."], "B", "'I find this partly convincing.'", "লেখকের মতে যুক্তিটি আংশিক বিশ্বাসযোগ্য।"),
  mcq("Why does the writer think the universal museum argument is weakened?", ["The collections are too small.", "Most people from the countries of origin cannot visit.", "Visitors do not compare cultures.", "Objects are poorly displayed."], "B", "'Most people in the countries of origin will never be able to travel to see their own heritage abroad.'", "উৎস দেশের বেশিরভাগ মানুষ বিদেশে গিয়ে দেখতে পারে না।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("In 2022, Germany", "D", "'Germany agreed to transfer ownership of more than a thousand Benin Bronzes.'", "২০২২ সালে জার্মানি মালিকানা হস্তান্তরে রাজি হয়।"),
  m("Some national museums", "A", "'Some national museums are forbidden by law from permanently giving away items.'", "কিছু জাতীয় জাদুঘর আইনত বস্তু দিতে পারে না।"),
  m("Some countries of origin", "F", "'Some countries of origin do not want certain items back.'", "কিছু উৎস দেশ কিছু বস্তু ফেরত চায় না।"),
  m("Each case should", "C", "'Each case should be judged on its own history.'", "প্রতিটি ঘটনা তার নিজস্ব ইতিহাস দিয়ে বিচার করা উচিত।"),
  m("Long-term loans", "G", "'Long-term loans, shared research and joint exhibitions can also build trust.'", "দীর্ঘমেয়াদি ধার আস্থা তৈরি করতে পারে।"),
 ], options=[("A", "are not legally allowed to give items away permanently."), ("B", "have stopped all foreign exhibitions."), ("C", "be judged on its own history."), ("D", "agreed to transfer ownership of many bronzes."),
             ("E", "must return every foreign object."), ("F", "do not want some objects returned."), ("G", "can help to build trust.")]),
]),
]
