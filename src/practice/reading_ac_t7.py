from lib import *
from reading_ac_t1 import TFNG, YNNG

PARTS = [
rpart("The Story of Paper Money", [
 ("", "For thousands of years, people paid for goods with things that had value in themselves: grain, cattle, shells and, above all, metal coins. Paper money, which is valuable only because people trust it, was a far more surprising idea."),
 ("", "The first true paper money appeared in China. Merchants in Sichuan in the tenth and eleventh centuries found heavy iron coins difficult to carry, so they began leaving their coins with trusted dealers in exchange for paper receipts. Early in the eleventh century, under the Song dynasty, the government took control of these notes, known as jiaozi, and began issuing them officially."),
 ("", "Europeans were amazed when they heard about it. The Venetian traveler Marco Polo, who visited China in the late thirteenth century, described how the emperor Kublai Khan's paper money was accepted throughout his empire, and how anyone who refused it could be punished. Many of his readers found the story hard to believe."),
 ("", "Paper money did not appear in Europe until much later. In 1661, Stockholms Banco in Sweden issued the first European banknotes, partly because Sweden's copper coins were extremely heavy; some large coins weighed several kilograms. The bank, however, printed too many notes and soon failed. The Bank of England, founded in 1694, began issuing notes that gradually became a trusted part of daily life."),
 ("", "For a long time, banknotes could be exchanged for a fixed amount of gold or silver. Under this system, known as the gold standard, the amount of money a country could issue was limited by its reserves of precious metal. During the twentieth century, countries gradually abandoned the gold standard, and today most money is 'fiat' money: it has value because governments declare it to be legal payment and people have confidence in it."),
 ("", "Banknotes themselves have changed too. In 1988, Australia introduced the first plastic, or polymer, banknotes, which last longer than paper and are harder to forge. Many countries have since followed. Yet the bigger change may be the move away from cash altogether: in several countries, most payments are now made by card or phone, and some central banks are studying digital currencies of their own."),
], [
 group(TFNG, [
  tf("Paper money has value mainly because people trust it.", "TRUE", "'Paper money, which is valuable only because people trust it.'", "কাগজের টাকার মূল্য মূলত মানুষের আস্থার কারণে: সত্য।"),
  tf("Merchants in Sichuan used paper receipts because iron coins were heavy.", "TRUE", "'Found heavy iron coins difficult to carry, so they began leaving their coins... in exchange for paper receipts.'", "ভারী লোহার মুদ্রার কারণে সিচুয়ানের বণিকরা কাগজের রসিদ ব্যবহার করত: সত্য।"),
  tf("Marco Polo's readers immediately accepted his account of paper money.", "FALSE", "'Many of his readers found the story hard to believe.'", "মার্কো পোলোর পাঠকরা সঙ্গে সঙ্গে বিশ্বাস করেছিল: মিথ্যা।"),
  tf("Some Swedish copper coins weighed several kilograms.", "TRUE", "'Some large coins weighed several kilograms.'", "কিছু সুইডিশ তামার মুদ্রার ওজন কয়েক কিলোগ্রাম ছিল: সত্য।"),
  tf("Stockholms Banco became one of Europe's most successful banks.", "FALSE", "'The bank, however, printed too many notes and soon failed.'", "স্টকহোমস ব্যাংকো সফল ব্যাংক হয়েছিল: মিথ্যা।"),
  tf("Britain was the last country to leave the gold standard.", "NOT GIVEN", "The order in which countries left is not given.", "ব্রিটেন সবশেষে গোল্ড স্ট্যান্ডার্ড ছাড়ে কিনা: উল্লেখ নেই।"),
  tf("Polymer banknotes are easier to copy illegally than paper ones.", "FALSE", "They 'are harder to forge'.", "পলিমার নোট নকল করা সহজ: মিথ্যা।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("The Song dynasty's official notes were called ___.", "jiaozi", "'These notes, known as jiaozi.'", "সং রাজবংশের সরকারি নোটের নাম জিয়াওজি।"),
  gap("Marco Polo said people who refused the notes could be ___.", "punished", "'Anyone who refused it could be punished.'", "নোট প্রত্যাখ্যান করলে শাস্তি হতে পারত।"),
  gap("Sweden's coins were made of ___.", "copper", "'Sweden's copper coins were extremely heavy.'", "সুইডেনের মুদ্রা ছিল তামার।"),
  gap("Under the gold standard, money was limited by a country's ___ of precious metal.", "reserves", "'Limited by its reserves of precious metal.'", "স্বর্ণমান ব্যবস্থায় টাকা সীমিত ছিল মূল্যবান ধাতুর মজুতে।"),
  gap("Today most money is ___ money.", "fiat", "'Most money is \"fiat\" money.'", "আজকের বেশিরভাগ টাকা ফিয়াট মুদ্রা।"),
  gap("Australia introduced plastic banknotes in ___.", "1988", "'In 1988, Australia introduced the first plastic, or polymer, banknotes.'", "অস্ট্রেলিয়া ১৯৮৮ সালে প্লাস্টিকের নোট চালু করে।"),
 ]),
]),
rpart("Why We Laugh", [
 ("A", "Laughter is one of the most familiar human sounds, yet scientists have only recently begun to study it seriously. One reason is that it seems so trivial. Another is that laughter is hard to produce in a laboratory: people rarely laugh much when they are alone in a room with a researcher."),
 ("B", "Laughter is much older than language. Chimpanzees, gorillas and orangutans make a panting sound during play, especially when they are tickled, and researchers believe human laughter evolved from this kind of play signal. Even rats produce high-pitched chirps, too high for humans to hear, when they are tickled, and they seek out the hand that tickles them."),
 ("C", "The psychologist Robert Provine spent years recording laughter in everyday settings, such as shopping centers and city streets. He found that most laughter does not follow jokes at all. Instead, it follows ordinary comments such as 'See you later' or 'I know'. He also found that speakers laugh more than their listeners."),
 ("D", "These findings suggest that laughter is above all a social signal. Provine found that people are around thirty times more likely to laugh when they are with others than when they are alone. Laughing together shows that people are relaxed and on the same side, and it may help to build and repair relationships."),
 ("E", "Laughter also affects the body. In one series of experiments, people who watched comedy videos in groups could tolerate more pain afterwards than people who watched documentaries. The researchers suggested that laughter triggers the release of endorphins, the brain's natural painkillers, which also produce a sense of well-being."),
 ("F", "Not all laughter is friendly, of course. People sometimes laugh at others to exclude or humiliate them, and nervous laughter can appear in tense or embarrassing situations. Listeners are surprisingly good at telling the difference: studies show that people from many cultures can distinguish genuine, spontaneous laughter from laughter that is forced."),
 ("G", "Some people have suggested 'laughter therapy' for conditions such as depression and stress. Evidence for its benefits is still limited, and most studies have been small. But the research so far supports a simple conclusion: shared laughter is good for us, and it is mainly about people rather than jokes."),
], [
 group("The passage has seven paragraphs, A to G. Which paragraph contains the following information? You may use any letter more than once.", [
  m("a reason why laughter is difficult to study", "A", "'Laughter is hard to produce in a laboratory.'", "হাসি নিয়ে গবেষণা কঠিন হওয়ার কারণ: A।"),
  m("evidence that animals laugh", "B", "'Chimpanzees... make a panting sound... Even rats produce high-pitched chirps.'", "প্রাণীরাও হাসে তার প্রমাণ: B।"),
  m("the ability to recognize false laughter", "F", "'People... can distinguish genuine, spontaneous laughter from laughter that is forced.'", "নকল হাসি চেনার ক্ষমতা: F।"),
  m("a link between laughter and pain", "E", "'Could tolerate more pain afterwards.'", "হাসি ও ব্যথার সম্পর্ক: E।"),
  m("a treatment that needs more research", "G", "'Evidence for its benefits is still limited.'", "যে চিকিৎসার আরও গবেষণা দরকার: G।"),
 ], options=[("A", "Paragraph A"), ("B", "Paragraph B"), ("C", "Paragraph C"), ("D", "Paragraph D"), ("E", "Paragraph E"), ("F", "Paragraph F"), ("G", "Paragraph G")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What did Provine find about most laughter?", ["It follows jokes.", "It follows ordinary comments.", "It happens when people are alone.", "It is mainly done by listeners."], "B", "'Most laughter does not follow jokes... it follows ordinary comments.'", "বেশিরভাগ হাসি সাধারণ মন্তব্যের পরে হয়।"),
  mcq("Who laughs more in a conversation, according to Provine?", ["listeners", "speakers", "both equally", "children"], "B", "'Speakers laugh more than their listeners.'", "বক্তারা শ্রোতার চেয়ে বেশি হাসে।"),
  mcq("What is the main purpose of laughter, according to paragraph D?", ["to show intelligence", "to signal social connection", "to reduce hunger", "to win arguments"], "B", "'Laughter is above all a social signal.'", "হাসি মূলত সামাজিক সংকেত।"),
  mcq("What did the comedy video experiments suggest?", ["Laughter increases pain.", "Laughter may release natural painkillers.", "Documentaries are relaxing.", "Watching alone is best."], "B", "'Laughter triggers the release of endorphins, the brain's natural painkillers.'", "হাসি প্রাকৃতিক ব্যথানাশক এন্ডোরফিন নিঃসরণ ঘটাতে পারে।"),
 ]),
 group("Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("Human laughter probably evolved from a ___ used by apes.", "play signal", "'Human laughter evolved from this kind of play signal.'", "মানুষের হাসি সম্ভবত বানরের খেলার সংকেত থেকে এসেছে।"),
  gap("People are about ___ more likely to laugh with others than alone.", ["thirty times", "30 times"], "'Around thirty times more likely to laugh when they are with others.'", "অন্যদের সাথে থাকলে হাসার সম্ভাবনা প্রায় ত্রিশ গুণ।"),
  gap("Endorphins also create a sense of ___.", ["well-being", "wellbeing", "well being"], "'Which also produce a sense of well-being.'", "এন্ডোরফিন সুস্থতার অনুভূতি দেয়।"),
  gap("Nervous laughter can appear in tense or ___ situations.", "embarrassing", "'Nervous laughter can appear in tense or embarrassing situations.'", "অস্বস্তিকর পরিস্থিতিতে নার্ভাস হাসি আসে।"),
 ]),
]),
rpart("Should City Centers Be Car-Free?", [
 ("", "In the twentieth century, most cities were redesigned around the car. Wide roads, large car parks and fast junctions were built to move as many vehicles as possible. Today, a growing number of cities are trying to reverse this, removing cars from their historic centers. I believe this is, in most cases, the right decision, although it must be done with care."),
 ("", "The Spanish city of Pontevedra is often cited as an example. Since 1999, it has removed most private cars from its center, widening pavements and planting trees. Local officials report that traffic deaths have fallen sharply, air quality has improved and the center, which was once losing residents, now attracts families. Oslo, in Norway, removed most parking spaces from its central streets in 2019 and replaced them with benches, bicycle lanes and small parks."),
 ("", "The most common objection comes from shop owners, who fear that customers who cannot drive to their doors will go elsewhere. This fear is understandable, but the evidence suggests it is often exaggerated. Shopkeepers tend to overestimate how many of their customers arrive by car, and people who walk or cycle may spend less per visit but visit more often. In several cities, businesses that first opposed car-free streets later became their strongest supporters."),
 ("", "A more serious concern is fairness. Older people, people with disabilities and those who work night shifts may depend on cars more than others. A car-free center that makes their lives harder cannot be called a success. This is why good schemes allow access for delivery vehicles at certain hours, for taxis and for disabled drivers, and why they must be accompanied by frequent, affordable public transport."),
 ("", "There is also a risk of simply moving the problem. If traffic is pushed out of the center onto surrounding roads, those neighborhoods, often poorer ones, may suffer more noise and pollution. Planners must therefore look at the whole city, not just the attractive historic core."),
 ("", "Finally, I would argue that the debate is not really about cars at all, but about what streets are for. For decades we have treated them mainly as channels for traffic. Car-free centers remind us that streets can also be places to meet, to play and to rest. That, more than any statistic, is the strongest argument in their favor."),
], [
 group(YNNG, [
  yn("Removing cars from city centers is usually the right decision.", "YES", "'I believe this is, in most cases, the right decision.'", "শহরের কেন্দ্র থেকে গাড়ি সরানো সাধারণত সঠিক সিদ্ধান্ত: হ্যাঁ।"),
  yn("Shop owners' fears about car-free streets are often exaggerated.", "YES", "'The evidence suggests it is often exaggerated.'", "দোকানিদের ভয় প্রায়ই অতিরঞ্জিত: হ্যাঁ।"),
  yn("Pontevedra's scheme has been copied by most Spanish cities.", "NOT GIVEN", "The writer does not say whether other Spanish cities copied it.", "অধিকাংশ স্প্যানিশ শহর পন্তেভেদ্রার মডেল নিয়েছে কিনা: উল্লেখ নেই।"),
  yn("Car-free schemes should ban all vehicles at all times.", "NO", "Good schemes 'allow access for delivery vehicles at certain hours, for taxis and for disabled drivers'.", "সব সময় সব যানবাহন নিষিদ্ধ করা উচিত: না।"),
  yn("Streets should be seen only as routes for traffic.", "NO", "'Streets can also be places to meet, to play and to rest.'", "রাস্তা শুধু যানবাহনের পথ: না।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What happened in Oslo in 2019?", ["Cars were banned from the whole city.", "Most central parking spaces were removed.", "New car parks were built.", "Public transport became free."], "B", "'Oslo... removed most parking spaces from its central streets in 2019.'", "২০১৯ সালে অসলো কেন্দ্রের বেশিরভাগ পার্কিং সরায়।"),
  mcq("According to the writer, people who walk or cycle to shops", ["spend more per visit.", "visit more often.", "never buy large items.", "prefer shopping online."], "B", "'May spend less per visit but visit more often.'", "হেঁটে বা সাইকেলে আসা ক্রেতারা বেশি বার আসে।"),
  mcq("Why does the writer mention night-shift workers?", ["to show that some people depend on cars", "to argue that shops should open at night", "to explain traffic deaths", "to praise public transport"], "A", "'May depend on cars more than others.'", "কিছু মানুষ গাড়ির উপর বেশি নির্ভরশীল দেখাতে।"),
  mcq("What risk is described in the fifth paragraph?", ["Traffic may move to surrounding neighborhoods.", "Tourists may stop visiting.", "Public transport may become too expensive.", "Historic buildings may be damaged."], "A", "'If traffic is pushed out of the center onto surrounding roads...'", "যানজট আশেপাশের এলাকায় সরে যাওয়ার ঝুঁকি।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("In the twentieth century, cities", "C", "'Most cities were redesigned around the car.'", "বিংশ শতাব্দীতে শহরগুলো গাড়ির জন্য সাজানো হয়েছিল।"),
  m("Pontevedra's center", "E", "'The center, which was once losing residents, now attracts families.'", "পন্তেভেদ্রার কেন্দ্র এখন পরিবারদের আকর্ষণ করে।"),
  m("Some businesses that opposed car-free streets", "A", "'Later became their strongest supporters.'", "বিরোধী কিছু ব্যবসা পরে সবচেয়ে বড় সমর্থক হয়।"),
  m("Good car-free schemes", "G", "'Must be accompanied by frequent, affordable public transport.'", "ভালো পরিকল্পনার সাথে সুলভ গণপরিবহন দরকার।"),
  m("Planners must", "D", "'Planners must therefore look at the whole city.'", "পরিকল্পনাবিদদের পুরো শহর বিবেচনা করতে হবে।"),
 ], options=[("A", "later became strong supporters."), ("B", "have closed most of their shops."), ("C", "were designed around the car."), ("D", "consider the whole city."),
             ("E", "now attracts families."), ("F", "has more traffic than before."), ("G", "need frequent, affordable public transport.")]),
]),
]
