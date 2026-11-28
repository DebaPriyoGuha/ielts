from lib import *
from reading_ac_t1 import TFNG, YNNG

PARTS = [
rpart("The Long Journeys of Birds", [
 ("", "Every year, billions of birds travel between their breeding grounds and the places where they spend the winter. For most of history, people had little idea where these birds went. The ancient Greek philosopher Aristotle suggested that some birds changed into other species with the seasons, and as late as the eighteenth century some naturalists believed that swallows spent the winter asleep in the mud at the bottom of ponds."),
 ("", "Today we know that migration is about food. In summer, the far north offers long days and huge numbers of insects, ideal for raising young. In winter, food disappears, and birds that cannot survive the cold fly towards warmer regions."),
 ("", "Some journeys are almost unbelievable. Small tracking devices have shown that the Arctic tern, which breeds in the Arctic and spends the northern winter near Antarctica, may fly around seventy thousand kilometers in a year, the longest known migration of any animal. The bar-tailed godwit holds a different record: it flies from Alaska to New Zealand, more than eleven thousand kilometers, without stopping to eat, drink or rest. Before leaving, it eats so much that fat makes up more than half its body weight, while some of its internal organs shrink to save weight."),
 ("", "How birds find their way has fascinated scientists for a long time. Experiments have shown that birds use several 'compasses'. Many use the position of the sun, adjusting for the time of day with an internal clock. Birds that migrate at night can use the stars: in a famous series of experiments in the 1960s, young buntings were raised in a planetarium, and they learned to orient themselves by the point around which the artificial sky turned."),
 ("", "Birds can also sense Earth's magnetic field. How they do this is still debated. One theory suggests that special molecules in the eye react to magnetism in a way that is affected by light, so the bird may actually see the magnetic field as a pattern. Other researchers think that tiny particles of iron in the beak play a role."),
 ("", "Smell matters too, at least for some species. Seabirds called shearwaters, whose sense of smell was blocked in an experiment, had great difficulty finding their way home across the open ocean, while birds whose other senses were disturbed managed normally."),
 ("", "Migration is becoming more dangerous. Many birds depend on a chain of stopover sites where they rest and feed, and when wetlands are drained or coasts developed, a single missing link can cause the whole journey to fail. Bright city lights at night confuse migrating birds and lead many to crash into buildings. Climate change adds further risk, as the timing of migration, set partly by day length, may no longer match the timing of the food supply at the destination."),
], [
 group(TFNG, [
  tf("Aristotle believed that swallows slept in the mud of ponds.", "FALSE", "Aristotle suggested birds 'changed into other species'; the mud idea came from some eighteenth-century naturalists.", "অ্যারিস্টটল বলেছিলেন সোয়ালো পাখি কাদায় ঘুমায়: মিথ্যা।"),
  tf("Birds migrate mainly because of the availability of food.", "TRUE", "'Today we know that migration is about food.'", "পাখি মূলত খাবারের প্রাপ্যতার জন্য পরিযায়ন করে: সত্য।"),
  tf("The Arctic tern has the longest known migration of any animal.", "TRUE", "'The longest known migration of any animal.'", "আর্কটিক টার্নের পরিযায়ন প্রাণীজগতে দীর্ঘতম: সত্য।"),
  tf("The bar-tailed godwit stops to drink on its journey to New Zealand.", "FALSE", "It flies 'without stopping to eat, drink or rest.'", "বার-টেইলড গডউইট পথে পানি পান করতে থামে: মিথ্যা।"),
  tf("Godwits are larger than Arctic terns.", "NOT GIVEN", "The passage does not compare the sizes of the two birds.", "গডউইট আর্কটিক টার্নের চেয়ে বড় কিনা: উল্লেখ নেই।"),
  tf("Scientists agree on how birds detect the magnetic field.", "FALSE", "'How they do this is still debated.'", "পাখি চৌম্বক ক্ষেত্র কীভাবে বোঝে তা নিয়ে বিজ্ঞানীরা একমত: মিথ্যা।"),
  tf("Shearwaters with blocked smell found their way home easily.", "FALSE", "They 'had great difficulty finding their way home.'", "গন্ধ বন্ধ করা শিয়ারওয়াটার সহজে বাড়ি ফিরেছিল: মিথ্যা।"),
 ]),
 group("Complete the summary below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("Before its flight, a godwit stores so much ___ that it is over half its weight.", "fat", "'Fat makes up more than half its body weight.'", "উড়ার আগে গডউইট এত চর্বি জমায় যে তা দেহের অর্ধেকের বেশি।"),
  gap("Birds using the sun correct for the time of day with an internal ___.", "clock", "'Adjusting for the time of day with an internal clock.'", "সূর্য ব্যবহারকারী পাখি অভ্যন্তরীণ ঘড়ি দিয়ে সময় সমন্বয় করে।"),
  gap("Young buntings learned direction from the stars in a ___.", "planetarium", "'Young buntings were raised in a planetarium.'", "তরুণ বান্টিং পাখিরা প্ল্যানেটোরিয়ামে তারা দেখে দিক শিখেছিল।"),
  gap("One theory says molecules in the ___ let birds see the magnetic field.", "eye", "'Special molecules in the eye react to magnetism.'", "একটি তত্ত্ব: চোখের অণু চৌম্বক ক্ষেত্র দেখতে সাহায্য করে।"),
  gap("Another idea is that iron particles in the ___ are involved.", "beak", "'Tiny particles of iron in the beak play a role.'", "আরেক ধারণা: ঠোঁটের লোহার কণা ভূমিকা রাখে।"),
  gap("At night, bright city ___ confuse migrating birds.", "lights", "'Bright city lights at night confuse migrating birds.'", "রাতে শহরের উজ্জ্বল আলো পরিযায়ী পাখিদের বিভ্রান্ত করে।"),
 ]),
]),
rpart("A Shorter Week?", [
 ("A", "For most of the twentieth century, the standard working week in rich countries was five days. Now a growing number of organizations are experimenting with four. In most trials, employees keep their full pay but work about eighty percent of their previous hours, on the condition that they maintain their productivity."),
 ("B", "Some of the best-known evidence comes from Iceland, where trials between 2015 and 2019 cut the hours of about two and a half thousand public-sector workers without reducing pay. Researchers reported that productivity stayed the same or improved in most workplaces, while staff wellbeing rose. Following the trials, unions negotiated shorter hours for a large majority of the country's workforce."),
 ("C", "In 2022, around sixty British companies took part in a six-month trial organized by a campaign group together with university researchers. At the end, the great majority chose to continue with the four-day week, and many made it permanent. Employees reported less stress and burnout, and fewer took sick days. Companies said that fewer staff left, which saved the high cost of recruiting and training replacements."),
 ("D", "How can people do the same work in less time? Participants described cutting unnecessary meetings, setting aside periods without email, and planning tasks more carefully. Some found that the extra day off made them more focused during the remaining four. Economists have long observed that very long working hours bring diminishing returns: after a certain point, tired workers make more mistakes and produce less per hour."),
 ("E", "Critics point out that the trials may not represent the wider economy. Companies that volunteer are likely to be those that expect the change to work, often in office-based sectors. In hospitals, schools, shops and factories, where work cannot easily be compressed, a shorter week may simply require more staff. There is also a risk that some employees work long, intense days to fit everything in, which could cancel out the benefits."),
 ("F", "The four-day week is therefore unlikely to arrive everywhere at once. More probably, it will spread sector by sector, in forms adapted to each type of work, such as staggered days off to keep services open five or even seven days a week."),
], [
 group("The passage has six paragraphs, A to F. Choose the correct heading for each paragraph from the list of headings below.", [
  m("Paragraph A", "iii", "It defines the usual model: fewer hours, same pay, same productivity.", "অনুচ্ছেদ A: সাধারণ মডেলের সংজ্ঞা।"),
  m("Paragraph B", "vi", "Results from Iceland and the national change that followed.", "অনুচ্ছেদ B: একটি দেশের অভিজ্ঞতা।"),
  m("Paragraph C", "i", "Benefits for both staff and employers in the UK trial.", "অনুচ্ছেদ C: কর্মী ও নিয়োগকর্তা দুজনেরই লাভ।"),
  m("Paragraph D", "viii", "How workers manage to do the same work in less time.", "অনুচ্ছেদ D: কম সময়ে একই কাজের কৌশল।"),
  m("Paragraph E", "iv", "Reasons to doubt the trials apply everywhere.", "অনুচ্ছেদ E: সব জায়গায় প্রযোজ্য কিনা সন্দেহ।"),
  m("Paragraph F", "vii", "A gradual spread in different forms.", "অনুচ্ছেদ F: ধাপে ধাপে বিস্তার।"),
 ], options=[("i", "Gains for workers and employers"), ("ii", "The history of the weekend"), ("iii", "The basic deal"), ("iv", "Doubts about the evidence"),
             ("v", "Government plans to ban overtime"), ("vi", "A national experiment"), ("vii", "A gradual and varied future"), ("viii", "Working smarter, not longer")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("In most four-day week trials, employees", ["receive less pay.", "keep full pay for about 80% of the hours.", "work longer days.", "work only part-time."], "B", "'Employees keep their full pay but work about eighty percent of their previous hours.'", "বেশিরভাগ পরীক্ষায় কর্মীরা পূর্ণ বেতনে প্রায় 80% সময় কাজ করেন।"),
  mcq("According to paragraph C, companies saved money because", ["they paid lower wages.", "fewer employees left.", "they closed offices.", "they cut training."], "B", "'Fewer staff left, which saved the high cost of recruiting and training replacements.'", "কম কর্মী চাকরি ছাড়ায় কোম্পানির খরচ বেঁচেছে।"),
  mcq("Why might the trial results not represent the whole economy?", ["The trials were too long.", "The companies that volunteered expected success.", "The workers were paid more.", "The researchers were biased."], "B", "'Companies that volunteer are likely to be those that expect the change to work.'", "স্বেচ্ছায় অংশ নেওয়া কোম্পানিগুলো সাফল্য আশা করেছিল, তাই ফল পুরো অর্থনীতির প্রতিনিধি নয়।"),
 ]),
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("In Iceland, ___ negotiated shorter hours for most workers after the trials.", "unions", "'Unions negotiated shorter hours for a large majority.'", "আইসল্যান্ডে ইউনিয়নগুলো কম কর্মঘণ্টার চুক্তি করে।"),
  gap("UK employees in the trial took fewer ___.", "sick days", "'Fewer took sick days.'", "যুক্তরাজ্যের পরীক্ষায় কর্মীরা কম অসুস্থতার ছুটি নিয়েছেন।"),
  gap("Very long hours bring ___, as tired workers make more mistakes.", "diminishing returns", "'Very long working hours bring diminishing returns.'", "খুব দীর্ঘ কর্মঘণ্টা ক্রমহ্রাসমান ফল দেয়।"),
  gap("Services may stay open all week by giving staff ___ days off.", "staggered", "'Staggered days off to keep services open.'", "পালাক্রমে ছুটি দিয়ে সেবা সারা সপ্তাহ চালু রাখা যায়।"),
 ]),
]),
rpart("Why We Put Things Off", [
 ("", "Almost everyone procrastinates sometimes, delaying a task even when they know the delay will make things worse. Surveys suggest that around a fifth of adults are chronic procrastinators, for whom delay causes real problems at work, in their finances or with their health. It is tempting to see procrastination as simple laziness, but I am convinced this is a mistake."),
 ("", "Lazy people do not want to do anything. Procrastinators, in contrast, are often busy; they clean the kitchen, answer unimportant emails or reorganise their desks, while avoiding the one task that matters. What they are avoiding is not effort itself but the unpleasant feelings the task produces: boredom, anxiety, self-doubt or frustration."),
 ("", "For this reason, many psychologists now describe procrastination as a problem of emotion regulation rather than time management. Putting a task off brings immediate relief from bad feelings, and that relief acts as a reward, making delay more likely next time. The cost, meanwhile, falls on what one researcher calls our 'future self', a person whom, strangely, we treat almost like a stranger."),
 ("", "This links to a well-known feature of human decision-making: we value rewards now much more than rewards later. The pleasure of watching a video tonight is vivid; the benefit of a finished essay next week is distant and abstract. The further away the deadline, the weaker its pull."),
 ("", "Perfectionism can make matters worse. People who fear that their work will not be good enough may delay starting, so that any failure can be blamed on lack of time rather than lack of ability. In my experience, this is one of the most common hidden causes of delay among able students."),
 ("", "What helps? One surprising answer is self-forgiveness. In a 2010 study, university students who forgave themselves for procrastinating before their first exam procrastinated less when preparing for the next one. Harsh self-criticism, it seems, adds to the very bad feelings that cause delay in the first place."),
 ("", "Practical strategies also make a difference. Breaking a large task into small, concrete steps makes it less threatening; committing to work for just ten minutes often leads to much longer work, because starting is the hardest part. Removing temptations, such as putting the phone in another room, reduces the number of easy escapes."),
 ("", "Procrastination will never disappear completely, and occasional delay is harmless. But treating it as a matter of feelings rather than character is, I believe, the most useful step towards controlling it."),
], [
 group(YNNG, [
  yn("Procrastination is mainly caused by laziness.", "NO", "'It is tempting to see procrastination as simple laziness, but I am convinced this is a mistake.'", "দীর্ঘসূত্রতা মূলত অলসতার কারণে: না।"),
  yn("Procrastinators often keep themselves busy with less important tasks.", "YES", "'Procrastinators, in contrast, are often busy; they clean the kitchen...'", "দীর্ঘসূত্রীরা প্রায়ই কম গুরুত্বপূর্ণ কাজে ব্যস্ত থাকে: হ্যাঁ।"),
  yn("Time management courses are useless for procrastinators.", "NOT GIVEN", "The writer says it is better seen as emotion regulation, but says nothing about time management courses being useless.", "সময় ব্যবস্থাপনা কোর্স অকেজো কিনা: উল্লেখ নেই।"),
  yn("Perfectionism is a frequent hidden cause of delay among capable students.", "YES", "'In my experience, this is one of the most common hidden causes of delay among able students.'", "দক্ষ শিক্ষার্থীদের দেরির একটি সাধারণ গোপন কারণ পারফেকশনিজম: হ্যাঁ।"),
  yn("It is possible to stop procrastinating completely.", "NO", "'Procrastination will never disappear completely.'", "দীর্ঘসূত্রতা পুরোপুরি বন্ধ করা সম্ভব: না।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("According to the passage, procrastinators avoid", ["all forms of effort.", "the unpleasant feelings linked to a task.", "other people.", "long deadlines."], "B", "'What they are avoiding is not effort itself but the unpleasant feelings the task produces.'", "দীর্ঘসূত্রীরা কাজের সাথে যুক্ত অপ্রীতিকর অনুভূতি এড়ায়।"),
  mcq("Why does delay become more likely over time?", ["Tasks become harder.", "The relief from delay acts as a reward.", "Deadlines move further away.", "People forget their tasks."], "B", "'That relief acts as a reward, making delay more likely next time.'", "দেরির স্বস্তি পুরস্কারের মতো কাজ করে, তাই দেরি বাড়ে।"),
  mcq("What did the 2010 study find?", ["Students who criticized themselves worked harder.", "Self-forgiveness reduced later procrastination.", "Exams caused procrastination.", "Procrastination improved grades."], "B", "'Students who forgave themselves... procrastinated less when preparing for the next one.'", "2010 সালের গবেষণা: নিজেকে ক্ষমা করলে পরে দীর্ঘসূত্রতা কমে।"),
  mcq("Why does committing to just ten minutes of work help?", ["Ten minutes is enough for most tasks.", "Starting is the hardest part.", "It removes temptations.", "It makes tasks larger."], "B", "'Because starting is the hardest part.'", "মাত্র দশ মিনিট কাজের প্রতিশ্রুতি সাহায্য করে, কারণ শুরু করাই সবচেয়ে কঠিন।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("Chronic procrastinators", "D", "'For whom delay causes real problems at work, in their finances or with their health.'", "দীর্ঘস্থায়ী দীর্ঘসূত্রীদের জীবনে দেরি বাস্তব সমস্যা তৈরি করে।"),
  m("People tend to treat their future self", "A", "'A person whom, strangely, we treat almost like a stranger.'", "মানুষ ভবিষ্যতের নিজেকে প্রায় অপরিচিতের মতো দেখে।"),
  m("A deadline that is far away", "F", "'The further away the deadline, the weaker its pull.'", "দূরের সময়সীমার টান দুর্বল।"),
  m("Perfectionists may delay starting", "C", "'So that any failure can be blamed on lack of time rather than lack of ability.'", "পারফেকশনিস্টরা দেরি করে যাতে ব্যর্থতার দায় সময়ের অভাবে দেওয়া যায়।"),
  m("Breaking a large task into small steps", "G", "'Makes it less threatening.'", "বড় কাজকে ছোট ধাপে ভাগ করলে তা কম ভীতিকর হয়।"),
 ], options=[("A", "almost like a stranger."), ("B", "are usually lazy."), ("C", "so that failure can be blamed on lack of time."), ("D", "face real problems because of delay."),
             ("E", "is more enjoyable than finishing it."), ("F", "has a weaker influence on behavior."), ("G", "makes it seem less threatening.")]),
]),
]
