from lib import *
from reading_ac_t1 import TFNG, YNNG

PARTS = [
rpart("Keeping Things Cold", [
 ("", "For most of history, keeping food cold was difficult and expensive. People stored food in cellars, buried it in snow or packed it in salt. Wealthy households in cooler countries built ice houses: deep, insulated buildings where blocks of ice cut from frozen lakes in winter could be kept, sometimes until the following summer."),
 ("", "In the nineteenth century, ice became a major industry. Ships carried ice from North America to cities as far away as India, where it was used to cool drinks and preserve food. However, natural ice was unreliable: a warm winter could ruin the harvest, and dirty lakes produced ice that was unsafe to eat."),
 ("", "The solution was to make cold artificially. In 1834, the inventor Jacob Perkins received a patent for a machine that used a liquid which absorbed heat as it evaporated and could then be compressed back into a liquid and used again. This principle, known as vapor compression, is still the basis of most refrigerators today. Later in the century, the German engineer Carl von Linde developed more efficient machines, first for breweries, which needed to control the temperature of beer."),
 ("", "Refrigerators for the home appeared in the early twentieth century, but early models were expensive and used toxic gases such as ammonia, which could leak and cause poisoning. In 1930, a team of chemists introduced chlorofluorocarbons, or CFCs, which were non-toxic and not flammable. Home refrigerators soon spread rapidly, first in the United States and later in Europe."),
 ("", "Decades later, scientists discovered that CFCs released into the air were destroying the ozone layer, which protects the Earth from harmful ultraviolet radiation. In 1987, governments signed the Montreal Protocol, an international agreement to phase out CFCs. It is widely considered one of the most successful environmental agreements ever made, and the ozone layer is now slowly recovering."),
 ("", "Refrigeration has transformed daily life. It allows food to be transported over long distances, reduces food poisoning and makes it possible to store vaccines and medicines. Yet it also has costs. Refrigerators and air conditioners use large amounts of electricity, and some of the gases that replaced CFCs are powerful greenhouse gases. Engineers are therefore developing cooling systems that use natural refrigerants with much less effect on the climate."),
], [
 group(TFNG, [
  tf("Ice houses were mainly used by poor families.", "FALSE", "'Wealthy households in cooler countries built ice houses.'", "আইস হাউস মূলত গরিব পরিবার ব্যবহার করত: মিথ্যা।"),
  tf("Ice from North America was shipped to India.", "TRUE", "'Ships carried ice from North America to cities as far away as India.'", "উত্তর আমেরিকা থেকে ভারতে বরফ পাঠানো হত: সত্য।"),
  tf("Natural ice was always safe to eat.", "FALSE", "'Dirty lakes produced ice that was unsafe to eat.'", "প্রাকৃতিক বরফ সবসময় খাওয়ার জন্য নিরাপদ ছিল: মিথ্যা।"),
  tf("Most modern refrigerators work on the same basic principle as Perkins's machine.", "TRUE", "'This principle... is still the basis of most refrigerators today.'", "আধুনিক ফ্রিজ পারকিন্সের যন্ত্রের মূলনীতিতেই চলে: সত্য।"),
  tf("Linde's first machines were designed for hospitals.", "FALSE", "They were 'first for breweries'.", "লিন্ডের প্রথম যন্ত্র হাসপাতালের জন্য: মিথ্যা।"),
  tf("Ammonia refrigerators were cheaper than CFC refrigerators.", "NOT GIVEN", "Prices of the two types are not compared.", "অ্যামোনিয়া ফ্রিজ সিএফসি ফ্রিজের চেয়ে সস্তা ছিল কিনা: উল্লেখ নেই।"),
  tf("The ozone layer has now fully recovered.", "FALSE", "'The ozone layer is now slowly recovering.'", "ওজোন স্তর পুরোপুরি সেরে উঠেছে: মিথ্যা।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("Before refrigerators, food was stored in cellars, snow or ___.", "salt", "'Packed it in salt.'", "ফ্রিজের আগে খাবার সেলার, বরফ বা লবণে রাখা হত।"),
  gap("A warm winter could ruin the ice ___.", "harvest", "'A warm winter could ruin the harvest.'", "উষ্ণ শীতে বরফ সংগ্রহ নষ্ট হতে পারত।"),
  gap("Early home refrigerators used toxic gases such as ___.", "ammonia", "'Toxic gases such as ammonia.'", "প্রথম দিকের ফ্রিজে অ্যামোনিয়ার মতো বিষাক্ত গ্যাস ছিল।"),
  gap("CFCs were non-toxic and not ___.", "flammable", "'Which were non-toxic and not flammable.'", "সিএফসি বিষাক্ত ও দাহ্য ছিল না।"),
  gap("The ozone layer protects the Earth from ___ radiation.", "ultraviolet", "'Harmful ultraviolet radiation.'", "ওজোন স্তর অতিবেগুনি রশ্মি থেকে রক্ষা করে।"),
  gap("Refrigeration makes it possible to store ___ and medicines.", "vaccines", "'Store vaccines and medicines.'", "হিমায়ন টিকা ও ওষুধ সংরক্ষণ সম্ভব করে।"),
 ]),
]),
rpart("The Hidden Cost of Noise", [
 ("A", "When people think of pollution, they usually picture dirty air or water. Noise is rarely seen as a serious threat. Yet the World Health Organization regards environmental noise as one of the most important environmental risks to health in Europe, second only to air pollution."),
 ("B", "The most obvious effect is on sleep. Traffic, aircraft and trains can wake people up or prevent deep sleep, even when they do not fully wake. Because the body reacts to sudden sounds by releasing stress hormones, people exposed to loud noise at night may feel tired and irritable the next day without realizing why."),
 ("C", "Over longer periods, the effects can be more serious. Large studies have linked long-term exposure to road and aircraft noise with high blood pressure and heart disease. The WHO has published guidelines recommending that average road traffic noise should be kept below 53 decibels, a level that is exceeded in many city streets."),
 ("D", "Noise also affects learning. Studies of schools near busy airports have found that children exposed to aircraft noise tend to have poorer reading comprehension and memory than similar children in quieter schools. In one study, when an old airport closed and a new one opened elsewhere, children near the old airport improved, while those near the new one began to fall behind."),
 ("E", "Humans are not the only victims. Many animals rely on sound to find food, attract mates and avoid predators. Birds in cities often sing at a higher pitch or at night to be heard above traffic. In the oceans, noise from ships and underwater exploration can interfere with the calls of whales, which communicate over long distances."),
 ("F", "Several solutions exist. Quieter road surfaces and tires can reduce traffic noise, and noise barriers along motorways can protect nearby homes. Some cities have experimented with cameras that identify vehicles making excessive noise, while others have introduced lower speed limits at night. Better insulation of homes and limits on night flights can also help."),
 ("G", "Perhaps the most important step, however, is to treat noise as a real form of pollution. In many countries, it is still given far less attention in planning decisions than air quality. As cities grow denser, campaigners argue, quiet should be seen not as a luxury but as a basic need."),
], [
 group("The passage has seven paragraphs, A to G. Which paragraph contains the following information? You may use any letter more than once.", [
  m("an example of a natural experiment involving airports", "D", "'When an old airport closed and a new one opened elsewhere...'", "বিমানবন্দর নিয়ে প্রাকৃতিক পরীক্ষার উদাহরণ: D।"),
  m("a recommended maximum noise level", "C", "'Kept below 53 decibels.'", "সুপারিশকৃত সর্বোচ্চ শব্দমাত্রা: C।"),
  m("the effect of noise on wildlife", "E", "'Birds in cities often sing at a higher pitch... whales.'", "বন্যপ্রাণীর উপর শব্দের প্রভাব: E।"),
  m("the use of technology to catch noisy vehicles", "F", "'Cameras that identify vehicles making excessive noise.'", "শব্দকারী যানবাহন ধরতে প্রযুক্তি: F।"),
  m("a comparison between noise and another environmental risk", "A", "'Second only to air pollution.'", "শব্দ ও অন্য পরিবেশগত ঝুঁকির তুলনা: A।"),
 ], options=[("A", "Paragraph A"), ("B", "Paragraph B"), ("C", "Paragraph C"), ("D", "Paragraph D"), ("E", "Paragraph E"), ("F", "Paragraph F"), ("G", "Paragraph G")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why might people feel tired after a noisy night without knowing why?", ["They dream more.", "Noise disturbs deep sleep even if they do not fully wake.", "They go to bed later.", "Noise makes them hungry."], "B", "'Prevent deep sleep, even when they do not fully wake.'", "পুরোপুরি না জাগলেও শব্দ গভীর ঘুম ব্যাহত করে।"),
  mcq("What health problems are linked to long-term noise?", ["skin disease", "high blood pressure and heart disease", "poor eyesight", "broken bones"], "B", "'Linked... with high blood pressure and heart disease.'", "দীর্ঘমেয়াদি শব্দ উচ্চ রক্তচাপ ও হৃদরোগের সাথে যুক্ত।"),
  mcq("How do some city birds respond to traffic noise?", ["They stop singing.", "They sing at a higher pitch or at night.", "They move to the countryside.", "They sing louder only in winter."], "B", "'Sing at a higher pitch or at night to be heard above traffic.'", "শহরের পাখি উঁচু সুরে বা রাতে গান গায়।"),
  mcq("What is the writer's main point in paragraph G?", ["Noise is impossible to reduce.", "Noise should be treated as real pollution.", "Air pollution is no longer important.", "Cities should stop growing."], "B", "'Treat noise as a real form of pollution.'", "শব্দকে প্রকৃত দূষণ হিসেবে গণ্য করা উচিত।"),
 ]),
 group("Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("Sudden sounds make the body release ___.", "stress hormones", "'Releasing stress hormones.'", "হঠাৎ শব্দে শরীর স্ট্রেস হরমোন নিঃসরণ করে।"),
  gap("Children near airports may have poorer reading ___.", "comprehension", "'Poorer reading comprehension and memory.'", "বিমানবন্দরের কাছের শিশুদের পড়ে বোঝার ক্ষমতা কম হতে পারে।"),
  gap("Noise from ships can interfere with the calls of ___.", "whales", "'Interfere with the calls of whales.'", "জাহাজের শব্দ তিমির ডাকে বাধা দেয়।"),
  gap("Noise ___ along motorways protect nearby homes.", "barriers", "'Noise barriers along motorways can protect nearby homes.'", "মহাসড়কের পাশে শব্দ প্রতিবন্ধক কাছের বাড়ি রক্ষা করে।"),
 ]),
]),
rpart("Rethinking Homework", [
 ("", "Few school traditions provoke as much argument as homework. Parents complain that it takes over family evenings; teachers say it is necessary to cover the syllabus; and children, unsurprisingly, would mostly prefer to do without it. Some schools have abolished homework altogether. I believe the debate has been framed in the wrong way: the question is not whether homework should exist, but what kind and how much."),
 ("", "The research evidence is more nuanced than either side admits. A well-known review of studies in the United States, published in 2006, found a positive relationship between homework and achievement, but the relationship was much stronger for older students than for young children. For pupils in primary school, the benefits for test scores appeared small."),
 ("", "This should not surprise us. Younger children have shorter attention spans and less ability to study independently, so long assignments may simply lead to frustration and conflict at home. For them, I would argue, the most valuable homework is reading for pleasure, perhaps with a parent, rather than worksheets."),
 ("", "For older students, homework can be genuinely useful, especially when it involves practice that cannot be done in class, such as solving problems, revising for tests or writing extended essays. But quantity matters. One widely quoted guideline suggests about ten minutes per night for each school year, so that a student in their tenth year of school would do around a hundred minutes. Beyond a certain point, additional homework appears to bring little benefit and may increase stress."),
 ("", "There is also a question of fairness. Students from wealthier homes are more likely to have a quiet place to work, a computer and parents with time to help. Homework that depends heavily on such support can widen the gap between rich and poor students. Schools can reduce this effect by offering supervised homework clubs where students can work after lessons."),
 ("", "Finally, the purpose of each task should be clear. Too often, homework is set because it is expected rather than because it serves a specific aim. Teachers should ask whether a task practices a skill, prepares students for the next lesson or deepens their understanding. If it does none of these things, it is probably not worth setting."),
], [
 group(YNNG, [
  yn("The main question is whether homework should exist at all.", "NO", "'The question is not whether homework should exist, but what kind and how much.'", "মূল প্রশ্ন হলো হোমওয়ার্ক থাকা উচিত কিনা: না।"),
  yn("The research evidence is simpler than people on both sides believe.", "NO", "'The research evidence is more nuanced than either side admits.'", "গবেষণার প্রমাণ মানুষের ধারণার চেয়ে সরল: না।"),
  yn("Reading for pleasure is useful homework for young children.", "YES", "'For them... the most valuable homework is reading for pleasure.'", "ছোটদের জন্য আনন্দের জন্য পড়া উপকারী হোমওয়ার্ক: হ্যাঁ।"),
  yn("Students in private schools receive more homework than those in state schools.", "NOT GIVEN", "Private and state schools are not compared.", "বেসরকারি স্কুলে বেশি হোমওয়ার্ক দেওয়া হয় কিনা: উল্লেখ নেই।"),
  yn("Teachers should sometimes set homework simply because it is expected.", "NO", "'Too often, homework is set because it is expected rather than because it serves a specific aim.' Such tasks are 'probably not worth setting'.", "শুধু প্রত্যাশিত বলে হোমওয়ার্ক দেওয়া উচিত: না।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What did the 2006 review find?", ["Homework helps young children most.", "The link with achievement is stronger for older students.", "Homework has no effect at all.", "Homework lowers achievement."], "B", "'The relationship was much stronger for older students.'", "বড় শিক্ষার্থীদের ক্ষেত্রে সম্পর্ক বেশি শক্তিশালী।"),
  mcq("According to the guideline, how much homework would a student in their tenth year do each night?", ["about 10 minutes", "about 50 minutes", "about 100 minutes", "about 3 hours"], "C", "'A student in their tenth year of school would do around a hundred minutes.'", "দশম বর্ষের শিক্ষার্থী প্রায় একশো মিনিট।"),
  mcq("Why can homework increase inequality?", ["Wealthier students have more support at home.", "Poorer students are given more homework.", "Teachers mark wealthier students more kindly.", "Homework clubs are expensive."], "A", "'Students from wealthier homes are more likely to have a quiet place to work, a computer and parents with time to help.'", "ধনী পরিবারের শিক্ষার্থীরা বাড়িতে বেশি সহায়তা পায়।"),
  mcq("What does the writer suggest schools can do about fairness?", ["abolish all homework", "offer supervised homework clubs", "give homework only to older students", "send parents guides"], "B", "'Offering supervised homework clubs.'", "স্কুল তত্ত্বাবধানে হোমওয়ার্ক ক্লাব চালাতে পারে।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("Parents complain that homework", "D", "'It takes over family evenings.'", "অভিভাবকদের অভিযোগ, হোমওয়ার্ক পারিবারিক সন্ধ্যা দখল করে।"),
  m("Long assignments for young children", "A", "'May simply lead to frustration and conflict at home.'", "ছোটদের দীর্ঘ কাজ বাড়িতে হতাশা ও দ্বন্দ্ব আনে।"),
  m("Homework for older students is most useful", "F", "'When it involves practice that cannot be done in class.'", "বড়দের হোমওয়ার্ক বেশি কাজের যখন ক্লাসে করা যায় না এমন অনুশীলন হয়।"),
  m("Too much homework", "G", "'May increase stress.'", "অতিরিক্ত হোমওয়ার্ক চাপ বাড়াতে পারে।"),
  m("Every homework task", "C", "'The purpose of each task should be clear.'", "প্রতিটি হোমওয়ার্কের উদ্দেশ্য স্পষ্ট হওয়া উচিত।"),
 ], options=[("A", "may lead to frustration and conflict."), ("B", "should be marked by parents."), ("C", "should have a clear purpose."), ("D", "takes over family evenings."),
             ("E", "is always set by the head teacher."), ("F", "when it involves practice not possible in class."), ("G", "may bring little benefit and more stress.")]),
]),
]
