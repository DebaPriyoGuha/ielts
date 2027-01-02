from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Music Lessons in Ashford", [
 ("A", "<b>Ashford Music School.</b> Individual lessons in piano, violin, guitar and singing for all ages. Lessons take place at the school in the town center. Students are encouraged to take graded exams. $40 for a 45-minute lesson. A free trial lesson is offered to new students."),
 ("B", "<b>Rock Academy.</b> Group classes for teenagers aged 13 to 18 who want to play in a band. Students learn guitar, bass, drums or keyboards and perform at a public concert at the end of each term. $180 per term. Instruments can be borrowed during classes."),
 ("C", "<b>Sarah Lin, piano teacher.</b> Experienced teacher offering lessons in your own home within ten kilometers of Ashford. Specialist in teaching adult beginners. Lessons available on weekday mornings only. $45 per hour."),
 ("D", "<b>Tiny Tunes.</b> Music and movement sessions for babies and toddlers aged 6 months to 4 years, with a parent or carer. Songs, rhythm games and percussion instruments. Saturday mornings in the community hall. $8 per session. No need to book."),
 ("E", "<b>Online Guitar Studio.</b> Live one-to-one lessons by video call with a professional guitarist. Lessons can be recorded so that you can watch them again later. Flexible times, including late evenings. $30 per 30-minute lesson."),
], [
 group("Look at the five music lesson options, A to E. For which option are the following statements true? You may use any letter more than once.", [
  m("The teacher comes to the student's home.", "C", "'Lessons in your own home within ten kilometers of Ashford.'", "শিক্ষক বাড়িতে আসেন: C।"),
  m("Students can watch their lessons again.", "E", "'Lessons can be recorded so that you can watch them again later.'", "পাঠ আবার দেখা যায়: E।"),
  m("Students give a performance for the public.", "B", "'Perform at a public concert at the end of each term.'", "জনসমক্ষে পরিবেশন: B।"),
  m("A first lesson is available without charge.", "A", "'A free trial lesson is offered to new students.'", "প্রথম পাঠ বিনামূল্যে: A।"),
  m("An adult must attend with the child.", "D", "'With a parent or carer.'", "শিশুর সাথে একজন প্রাপ্তবয়স্ক থাকতে হবে: D।"),
  m("It is particularly suitable for adults starting from the beginning.", "C", "'Specialist in teaching adult beginners.'", "নতুন প্রাপ্তবয়স্কদের জন্য বিশেষ উপযোগী: C।"),
  m("It is only for a particular age group of young people.", "B", "'For teenagers aged 13 to 18.'", "নির্দিষ্ট বয়সের তরুণদের জন্য: B।"),
 ], options=[("A", "Ashford Music School"), ("B", "Rock Academy"), ("C", "Sarah Lin"), ("D", "Tiny Tunes"), ("E", "Online Guitar Studio")]),
]),
rpart("Section 1 (continued): Notice of Road Closure: Bridge Street", [
 ("", "Bridge Street will be closed to all vehicles from Monday 6 May until Friday 28 June while the old water pipes beneath the road are replaced. The work is being carried out by Westvale Water and is expected to reduce the number of leaks in the area significantly."),
 ("", "During the closure, a signed diversion will be in place via Mill Lane and Station Road. Drivers should allow up to 15 minutes extra for their journey at busy times. Buses on routes 3 and 7 will follow the diversion and will not stop at the Bridge Street stops. Temporary stops will be placed on Mill Lane."),
 ("", "Pedestrian access to homes and businesses on Bridge Street will be maintained at all times, and all shops will remain open as normal. Residents who need vehicle access for a special reason, such as a medical condition or a home delivery of furniture, should contact Westvale Water at least 48 hours in advance."),
 ("", "Work will take place between 8 am and 6 pm, Monday to Saturday. No work will be carried out on Sundays or on the public holiday on 27 May. Some noise is unavoidable, but the noisiest work will be completed before 4 pm wherever possible."),
 ("", "There may be short interruptions to the water supply for homes on Bridge Street. Residents will be given at least two days' notice of any interruption by a letter delivered to their door."),
], [
 group(TFNG, [
  tf("The road will be closed for less than two months.", "TRUE", "6 May to 28 June is about seven and a half weeks.", "রাস্তা দুই মাসের কম সময় বন্ধ থাকবে: সত্য।"),
  tf("The work is being done by the city council.", "FALSE", "'The work is being carried out by Westvale Water.'", "কাজটি সিটি কাউন্সিল করছে: মিথ্যা।"),
  tf("Buses will continue to use the Bridge Street stops.", "FALSE", "They 'will not stop at the Bridge Street stops'.", "বাস ব্রিজ স্ট্রিটের স্টপে থামবে: মিথ্যা।"),
  tf("Some shops on Bridge Street will close during the work.", "FALSE", "'All shops will remain open as normal.'", "কাজের সময় কিছু দোকান বন্ধ থাকবে: মিথ্যা।"),
  tf("Residents can request vehicle access in special circumstances.", "TRUE", "Residents who need vehicle access 'for a special reason... should contact Westvale Water'.", "বিশেষ কারণে গাড়ি প্রবেশের অনুরোধ করা যায়: সত্য।"),
  tf("Work will continue on Sundays if the project is delayed.", "NOT GIVEN", "The notice says no work on Sundays, but says nothing about what happens if there are delays.", "দেরি হলে রবিবারও কাজ হবে কিনা: উল্লেখ নেই।"),
  tf("Residents will be told about water interruptions by phone.", "FALSE", "'By a letter delivered to their door.'", "পানি বন্ধের খবর ফোনে জানানো হবে: মিথ্যা।"),
 ]),
]),
rpart("Section 2: Job Sharing", [
 ("", "Job sharing is an arrangement in which two employees share the duties, pay and holidays of one full-time position. It can suit people who want to work part-time while continuing in a role that would normally be full-time, such as parents of young children or staff approaching retirement."),
 ("", "Any employee can request a job share, but the request must be approved by the head of department, who will consider whether the role can be divided effectively. Employees who already have a suitable partner in mind may apply together. Otherwise, the Human Resources team will advertise the other half of the position internally."),
 ("", "Job sharers decide between them how to divide the working week, subject to their manager's agreement. The most common patterns are a split week, where each partner works two and a half days, or alternate weeks. We recommend at least one hour of overlap each week, when both partners are at work, so that they can pass on information."),
 ("", "Each partner is paid for the hours they work and receives holiday in proportion to those hours. If one partner leaves, the company will first try to find a replacement. If this is not possible within three months, the remaining partner may be offered the full-time position or an alternative part-time role."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Job sharing may suit parents or staff approaching ___.", "retirement", "'Staff approaching retirement.'", "অবসরের কাছাকাছি কর্মীদের জন্য উপযোগী।"),
  gap("Requests must be approved by the head of ___.", "department", "'Must be approved by the head of department.'", "বিভাগীয় প্রধানের অনুমোদন লাগবে।"),
  gap("If no partner is found, HR will ___ the other half of the job.", "advertise", "'The Human Resources team will advertise the other half of the position internally.'", "এইচআর বাকি অর্ধেক পদের বিজ্ঞাপন দেবে।"),
  gap("One common pattern is working ___.", "alternate weeks", "'Or alternate weeks.'", "একটি সাধারণ ধরন হলো পালাক্রমে সপ্তাহ।"),
  gap("Partners should overlap for at least ___ each week.", ["one hour", "1 hour"], "'At least one hour of overlap each week.'", "প্রতি সপ্তাহে অন্তত এক ঘণ্টা একসাথে।"),
  gap("A replacement partner will be sought for up to ___.", ["three months", "3 months"], "'If this is not possible within three months.'", "তিন মাস পর্যন্ত নতুন সঙ্গী খোঁজা হবে।"),
 ]),
]),
rpart("Section 2 (continued): Using the Staff Gym", [
 ("", "The staff gym on the ground floor is open from 6 am to 9 pm on weekdays and from 8 am to 2 pm on Saturdays. It is free for all employees, but you must complete a short induction session with one of our fitness instructors before using the equipment for the first time. Inductions can be booked through the staff website."),
 ("", "For hygiene reasons, please bring a towel and wipe down equipment after use. Cleaning spray is provided beside each machine. Suitable sports shoes must be worn at all times. Sandals and bare feet are not permitted."),
 ("", "At busy times, there is a limit of 20 minutes on each cardio machine, such as the treadmills and rowing machines. Showers and changing rooms are available, but lockers must be emptied at the end of each day."),
 ("", "Fitness classes, including yoga and circuit training, are held at lunchtime. Classes are free but must be booked in advance, and anyone who fails to attend a class they have booked twice in one month will not be able to book for the following month."),
 ("", "If you have a health condition, please consult your doctor before starting a new exercise program, and inform the instructor during your induction."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Saturday opening: 8 am to ___ pm", ["2", "two"], "'From 8 am to 2 pm on Saturdays.'", "শনিবার সকাল ৮টা থেকে দুপুর ২টা।"),
  gap("Before first use: complete an ___", "induction", "'You must complete a short induction session.'", "প্রথমবার ইনডাকশন সেশন করতে হবে।"),
  gap("Bring a ___ and clean equipment after use", "towel", "'Please bring a towel and wipe down equipment after use.'", "তোয়ালে আনুন ও যন্ত্র মুছে দিন।"),
  gap("Not allowed: sandals and bare ___", "feet", "'Sandals and bare feet are not permitted.'", "স্যান্ডেল ও খালি পা নিষেধ।"),
  gap("Limit on cardio machines at busy times: ___ minutes", ["20", "twenty"], "'A limit of 20 minutes on each cardio machine.'", "ব্যস্ত সময়ে ২০ মিনিট।"),
  gap("Classes are held at ___", "lunchtime", "'Fitness classes... are held at lunchtime.'", "ক্লাস দুপুরের খাবারের সময়।"),
  gap("People with health conditions should first consult their ___", "doctor", "'Please consult your doctor before starting a new exercise program.'", "স্বাস্থ্য সমস্যা থাকলে আগে ডাক্তারের পরামর্শ।"),
 ]),
]),
rpart("Section 3: The Invention of the Tin Can", [
 ("", "Before the nineteenth century, there were only a few ways to stop food from going bad. It could be dried, salted, smoked, pickled in vinegar or preserved in sugar. All of these methods changed the taste and texture of food, and none of them worked for every kind of food. For armies and navies, the problem was serious. Soldiers on long campaigns and sailors on long voyages often lived on monotonous and unhealthy diets, and diseases caused by poor nutrition, such as scurvy, killed many of them."),
 ("", "In the 1790s, the French government, at war with much of Europe, offered a prize of twelve thousand francs to anyone who could invent a practical new method of preserving food for its forces. The challenge was taken up by Nicolas Appert, a Parisian confectioner and cook. After years of experiments, he developed a method of placing food in thick glass bottles, sealing them tightly with cork and wax, and then heating them in boiling water for a period that depended on the type of food. Food preserved in this way remained edible for months, and in tests carried out by the French navy, it kept its flavor far better than salted or dried food."),
 ("", "Appert was awarded the prize in 1810, on condition that he publish his method, which he did in a book that was soon translated into other languages. He did not understand why his method worked. He believed that it removed air from the food, which was partly true, but the real reason, the destruction of microorganisms by heat, was not understood until the work of Louis Pasteur half a century later."),
 ("", "Glass bottles had a serious disadvantage. They broke easily, especially on ships and on the march. In the same year that Appert received his prize, a British merchant named Peter Durand obtained a patent for preserving food in containers made of various materials, including tin-plated iron. Durand does not appear to have manufactured cans himself, but two businessmen, Bryan Donkin and John Hall, bought the rights and opened the world's first canning factory in London in 1812 or 1813. Their cans were soon supplied to the Royal Navy and were carried on voyages of exploration, including expeditions to the Arctic."),
 ("", "The early cans were very different from those we know today. They were made by hand from heavy iron sheets, and a skilled worker could produce only a small number in a day. The cans were so thick that the instructions on some of them advised opening them with a hammer and chisel. Surprisingly, the can opener was not invented until several decades after the can itself. The first designs appeared in the 1850s, when thinner steel cans had begun to be produced, and the familiar design with a rotating cutting wheel came later still."),
 ("", "Canned food was initially expensive and used mainly by the armed forces and explorers. This began to change in the second half of the nineteenth century, as machines were developed that could make cans much faster and more cheaply. Demand grew enormously during wars, such as the American Civil War in the 1860s, when soldiers returning home brought a taste for canned food with them. By the early twentieth century, canned fruit, vegetables, meat and fish had become ordinary items in shops across Europe and North America, allowing people to eat foods that were out of season or that had been produced on the other side of the world."),
 ("", "Today, billions of cans are produced every year, mostly from steel or aluminum, and both materials can be recycled repeatedly without losing quality. Although fresh and frozen food have replaced canned food for many purposes, the basic principle of sealing food and heating it, discovered by a French cook more than two hundred years ago, remains one of the most important technologies in the history of food."),
], [
 group(TFNG, [
  tf("Traditional preservation methods changed the taste of food.", "TRUE", "'All of these methods changed the taste and texture of food.'", "প্রচলিত সংরক্ষণ পদ্ধতিতে খাবারের স্বাদ বদলাত: সত্য।"),
  tf("Appert worked as a soldier before becoming a cook.", "NOT GIVEN", "He is described as a confectioner and cook. Nothing is said about military service.", "রাঁধুনি হওয়ার আগে অ্যাপার সৈনিক ছিলেন কিনা: উল্লেখ নেই।"),
  tf("Appert correctly explained why his method worked.", "FALSE", "'He did not understand why his method worked.'", "অ্যাপার সঠিকভাবে পদ্ধতির কারণ ব্যাখ্যা করেন: মিথ্যা।"),
  tf("Peter Durand ran the first canning factory himself.", "FALSE", "'Durand does not appear to have manufactured cans himself'. Donkin and Hall opened the factory.", "ডুরান্ড নিজে প্রথম কারখানা চালান: মিথ্যা।"),
  tf("The can opener was invented at the same time as the can.", "FALSE", "'The can opener was not invented until several decades after the can itself.'", "ক্যান ও ক্যান ওপেনার একসাথে আবিষ্কৃত: মিথ্যা।"),
  tf("Steel and aluminum cans can be recycled many times.", "TRUE", "'Both materials can be recycled repeatedly without losing quality.'", "স্টিল ও অ্যালুমিনিয়াম ক্যান বারবার রিসাইকেল করা যায়: সত্য।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why did the French government offer a prize?", ["to help farmers sell food", "to find a way of preserving food for its forces", "to encourage glass making", "to reward Pasteur"], "B", "'To anyone who could invent a practical new method of preserving food for its forces.'", "সেনাবাহিনীর জন্য খাদ্য সংরক্ষণের উপায় খুঁজতে।"),
  mcq("What was the main disadvantage of glass bottles?", ["They were expensive.", "They broke easily.", "They changed the taste.", "They could not be sealed."], "B", "'They broke easily, especially on ships and on the march.'", "কাচের বোতল সহজে ভাঙত।"),
  mcq("What helped canned food become popular in America?", ["soldiers returning from the Civil War", "a new law", "the work of Appert", "cheaper glass"], "A", "'Soldiers returning home brought a taste for canned food with them.'", "গৃহযুদ্ধফেরত সৈনিকরা।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Appert sealed his bottles with cork and ___.", "wax", "'Sealing them tightly with cork and wax.'", "অ্যাপার কর্ক ও মোম দিয়ে বোতল বন্ধ করতেন।"),
  gap("Appert received the prize in ___.", "1810", "'Appert was awarded the prize in 1810.'", "অ্যাপার ১৮১০ সালে পুরস্কার পান।"),
  gap("Early cans could be opened with a hammer and ___.", "chisel", "'Advised opening them with a hammer and chisel.'", "প্রথম দিকের ক্যান হাতুড়ি ও বাটালি দিয়ে খোলা হত।"),
  gap("Heat preserves food by destroying ___.", "microorganisms", "'The destruction of microorganisms by heat.'", "তাপ অণুজীব ধ্বংস করে খাবার সংরক্ষণ করে।"),
 ]),
]),
]
