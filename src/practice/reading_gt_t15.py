from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Campsites near Riverside", [
 ("A", "<b>Willow Bank Farm.</b> A quiet site on a working farm, with space for 20 tents. Basic facilities. Toilets and cold showers only. Children can help feed the animals each morning. Open April to October. $12 per tent per night."),
 ("B", "<b>Riverside Holiday Park.</b> A large site with a swimming pool, shop, restaurant and children's club. Tents, caravans and camper vans welcome. Minimum stay of three nights in July and August. From $30 per night."),
 ("C", "<b>Pine Hill Woodland Camping.</b> Tent pitches among the trees, each with its own fire pit. Firewood can be bought at the entrance. No cars on site. Vehicles are left in the car park, and equipment is carried to pitches in wheelbarrows provided. Adults only."),
 ("D", "<b>Lakeside Camping Club.</b> Pitches beside the lake, with boats and canoes for hire. Open all year, with heated shower blocks in winter. Members receive a 15 percent discount. Dogs welcome on a lead."),
 ("E", "<b>Meadow View Glamping.</b> No tent? Stay in one of our ready-furnished canvas lodges with real beds, electricity and a wood-burning stove. Bedding and towels included. Breakfast hampers can be ordered."),
], [
 group("Look at the five campsites, A to E. For which campsite are the following statements true? You may use any letter more than once.", [
  m("Visitors do not need to bring their own tent.", "E", "'No tent? Stay in one of our ready-furnished canvas lodges.'", "নিজের তাঁবু আনতে হয় না: E।"),
  m("Children are not allowed.", "C", "'Adults only.'", "শিশুদের প্রবেশ নিষেধ: C।"),
  m("There is no hot water.", "A", "'Toilets and cold showers only.'", "গরম পানি নেই: A।"),
  m("Visitors must stay for a minimum period in summer.", "B", "'Minimum stay of three nights in July and August.'", "গ্রীষ্মে ন্যূনতম থাকার সময়: B।"),
  m("Campers can make their own fires.", "C", "'Each with its own fire pit.'", "নিজে আগুন জ্বালানো যায়: C।"),
  m("It is possible to camp there in winter.", "D", "'Open all year, with heated shower blocks in winter.'", "শীতেও ক্যাম্প করা যায়: D।"),
  m("Pets can be brought.", "D", "'Dogs welcome on a lead.'", "পোষা প্রাণী আনা যায়: D।"),
 ], options=[("A", "Willow Bank Farm"), ("B", "Riverside Holiday Park"), ("C", "Pine Hill Woodland Camping"), ("D", "Lakeside Camping Club"), ("E", "Meadow View Glamping")]),
]),
rpart("Section 1 (continued): Using the Self-Service Post Office Machines", [
 ("", "Our self-service machines allow you to send letters and parcels without waiting in line at the counter. They can be found in the entrance area of all main post offices and are available whenever the building is open."),
 ("", "To send an item, place it on the scales built into the machine and follow the instructions on the screen. The machine will weigh your item and show you the delivery options and prices. Once you have chosen an option and paid, it will print a label, which you should stick firmly on the front of the item before placing it in the post box beside the machine."),
 ("", "The machines accept payment by card and mobile phone only. If you wish to pay in cash, please use the counter."),
 ("", "Items weighing more than 20 kg, or larger than 60 cm on any side, cannot be sent using the machines. International parcels that require a customs form can be sent, but you will need to complete the form on the screen, giving a description and the value of the contents."),
 ("", "If you need help, a member of staff is usually available in the entrance area during busy times. Please note that the machines cannot be used to collect parcels or to pay bills."),
], [
 group(TFNG, [
  tf("The machines are available 24 hours a day.", "FALSE", "They are available 'whenever the building is open'.", "মেশিন ২৪ ঘণ্টা খোলা: মিথ্যা।"),
  tf("The machine weighs the item for you.", "TRUE", "'The machine will weigh your item.'", "মেশিন জিনিসটি ওজন করে: সত্য।"),
  tf("Customers must take their item to the counter after printing the label.", "FALSE", "The item is placed 'in the post box beside the machine'.", "লেবেল ছাপার পর কাউন্টারে যেতে হয়: মিথ্যা।"),
  tf("Cash can be used at the machines.", "FALSE", "'The machines accept payment by card and mobile phone only.'", "মেশিনে নগদ টাকা দেওয়া যায়: মিথ্যা।"),
  tf("Parcels can be sent abroad using the machines.", "TRUE", "'International parcels that require a customs form can be sent.'", "মেশিন দিয়ে বিদেশে পার্সেল পাঠানো যায়: সত্য।"),
  tf("Sending parcels by machine is cheaper than using the counter.", "NOT GIVEN", "The text does not compare prices.", "মেশিনে পাঠানো কাউন্টারের চেয়ে সস্তা কিনা: উল্লেখ নেই।"),
  tf("Staff are always present to help customers at the machines.", "FALSE", "Staff are 'usually available... during busy times', not always.", "কর্মীরা সবসময় সাহায্যের জন্য থাকেন: মিথ্যা।"),
 ]),
]),
rpart("Section 2: Our Workplace Wellbeing Program", [
 ("", "We want all our employees to feel healthy and supported at work. Our wellbeing program offers a range of free services, which are available to all staff, including part-time and temporary workers."),
 ("", "Our Employee Assistance Program provides confidential advice 24 hours a day on issues such as stress, money worries, family problems and legal questions. You can speak to a trained adviser by phone, and up to six free counseling sessions are available each year. Your manager will not be told that you have used the service."),
 ("", "Every Wednesday lunchtime, a qualified instructor leads a 30-minute stretching and relaxation class in the training room. No special clothing is needed. Places are limited to fifteen, so please book through the staff website."),
 ("", "We also have trained mental health first aiders in every department. They are colleagues who have completed a two-day course and can listen, offer initial support and direct you to appropriate help. Their names are displayed on the noticeboard in each kitchen."),
 ("", "Finally, all employees are entitled to one wellbeing day each year, which is an extra day of paid leave that can be taken at short notice to rest and recover. It should be requested in the usual way, but you do not need to give a reason."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("The program is also open to part-time and ___ workers.", "temporary", "'Including part-time and temporary workers.'", "খণ্ডকালীন ও অস্থায়ী কর্মীরাও পাবেন।"),
  gap("Staff can have up to ___ free counseling sessions a year.", ["six", "6"], "'Up to six free counseling sessions are available each year.'", "বছরে ছয়টি বিনামূল্যে কাউন্সেলিং।"),
  gap("The stretching class takes place every ___.", ["Wednesday lunchtime", "Wednesday"], "'Every Wednesday lunchtime.'", "প্রতি বুধবার দুপুরে ক্লাস।"),
  gap("The class is limited to ___ people.", ["fifteen", "15"], "'Places are limited to fifteen.'", "ক্লাসে ১৫ জন।"),
  gap("Mental health first aiders have completed a ___ course.", ["two-day", "2-day"], "'Have completed a two-day course.'", "তারা দুই দিনের কোর্স করেছেন।"),
  gap("Their names are shown on the noticeboard in each ___.", "kitchen", "'Displayed on the noticeboard in each kitchen.'", "নাম প্রতিটি রান্নাঘরের নোটিশবোর্ডে।"),
 ]),
]),
rpart("Section 2 (continued): Staff Lockers", [
 ("", "Lockers are available in the basement changing rooms for staff who cycle or run to work, or who need somewhere to store personal belongings during the day. There are 120 lockers, and they are allocated on a first-come, first-served basis."),
 ("", "To apply for a locker, email the facilities team. You will be given a key and asked to pay a refundable deposit of $10, which will be returned when you hand the key back. Lost keys cost $25 to replace."),
 ("", "Lockers are for daily use only. They must be emptied every Friday afternoon, as the facilities team checks all lockers over the weekend. Any items left inside will be removed and kept at reception for two weeks before being given to charity."),
 ("", "Food must not be stored in lockers, as it attracts pests. Valuables, such as laptops, should be kept in the secure cupboards in your department rather than in lockers, as the company cannot accept responsibility for items lost or stolen from lockers."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Location: the ___ changing rooms", "basement", "'In the basement changing rooms.'", "লকার বেসমেন্টের চেঞ্জিং রুমে।"),
  gap("Total number of lockers: ___", "120", "'There are 120 lockers.'", "মোট ১২০টি লকার।"),
  gap("Apply by emailing the ___ team", "facilities", "'Email the facilities team.'", "ফ্যাসিলিটিজ টিমকে ইমেইল করুন।"),
  gap("Replacement key: $___", "25", "'Lost keys cost $25 to replace.'", "নতুন চাবি ২৫ ডলার।"),
  gap("Lockers must be emptied every ___ afternoon", "Friday", "'They must be emptied every Friday afternoon.'", "প্রতি শুক্রবার বিকেলে খালি করতে হবে।"),
  gap("Items left behind are eventually given to ___", "charity", "'Kept at reception for two weeks before being given to charity.'", "ফেলে যাওয়া জিনিস দাতব্য প্রতিষ্ঠানে যায়।"),
  gap("Food is not allowed because it attracts ___", "pests", "'As it attracts pests.'", "খাবার পোকামাকড় আকর্ষণ করে।"),
 ]),
]),
rpart("Section 3: The Long Road to the Marathon", [
 ("", "The marathon is one of the most famous events in sport. Every year, more than a million people around the world complete the distance of 42.195 kilometers, in races that range from small local events to huge city marathons with tens of thousands of runners. Yet the race is a relatively modern invention, and both its name and its unusual distance have surprising origins."),
 ("", "The name comes from a battle. In 490 BCE, an Athenian army defeated a much larger Persian force on the plain of Marathon, about forty kilometers from Athens. According to a popular legend, a messenger ran all the way from the battlefield to Athens to announce the victory, delivered his message and then collapsed and died. The story is dramatic, but historians treat it with caution. The Greek historian Herodotus, who wrote about the battle within a century of it, describes a runner named Pheidippides who ran from Athens to Sparta, a distance of more than two hundred kilometers, to ask for help before the battle. The story of the run from Marathon to Athens appears only in much later writings, several centuries after the event."),
 ("", "Whatever its historical basis, the legend inspired the organizers of the first modern Olympic Games, held in Athens in 1896. A French scholar, Michel Bréal, suggested including a long-distance race from Marathon to the Olympic stadium to honor Greece's ancient past, and the idea was accepted. The race, which was about forty kilometers long, was won by a Greek water carrier named Spyridon Louis, to the delight of the home crowd. He became a national hero, and the marathon quickly became one of the most popular events of the Games. The following year, the city of Boston held its first marathon, and the race is still held every year, making it the world's oldest annual marathon."),
 ("", "For the first few Olympic Games, the length of the race varied. The distance used today was set at the 1908 Olympics in London. The route began at Windsor Castle and finished in the Olympic stadium, in front of the royal box, a total of 26 miles and 385 yards, or 42.195 kilometers. The 1908 race was also one of the most dramatic in Olympic history. The Italian runner Dorando Pietri entered the stadium first but was so exhausted that he fell several times and ran in the wrong direction. Officials helped him across the finish line, and as a result he was disqualified. His courage, however, made him a celebrity, and the British queen presented him with a special cup. The London distance was officially adopted as the standard in 1921."),
 ("", "For most of the twentieth century, women were excluded from marathons, partly because of a widespread belief that such long distances were dangerous for them. In 1967, Kathrine Switzer entered the Boston Marathon using only her initials on the registration form. During the race, an official tried to pull her off the course, and photographs of the incident were published around the world. Switzer finished the race, and the pictures helped to change attitudes. Women were officially allowed to enter the Boston Marathon from 1972, and the first women's Olympic marathon took place at the 1984 Games in Los Angeles, where it was won by Joan Benoit of the United States."),
 ("", "Times have fallen steadily as training methods, nutrition and shoe technology have improved. In 2019, the Kenyan runner Eliud Kipchoge became the first person to run the marathon distance in under two hours, in a specially organized event in Vienna. The run did not count as an official world record, because it used conditions not allowed in normal races, including a team of pacemakers who rotated in and out, but it showed what the human body is capable of."),
 ("", "Today, however, the marathon is as much a mass participation event as an elite sport. Most runners have no hope of winning, and many raise money for charity. For them, the challenge is simply to finish, and the sense of achievement on crossing the line may be the real reason the race remains so popular more than a century after its invention."),
], [
 group(TFNG, [
  tf("The Persian army at Marathon was larger than the Athenian army.", "TRUE", "'An Athenian army defeated a much larger Persian force.'", "পারস্য বাহিনী এথেন্সের চেয়ে বড় ছিল: সত্য।"),
  tf("Herodotus describes a runner carrying news of the victory from Marathon to Athens.", "FALSE", "Herodotus describes a run 'from Athens to Sparta'. The Marathon-Athens story 'appears only in much later writings'.", "হেরোডোটাস ম্যারাথন থেকে এথেন্সে দৌড়ের কথা লেখেন: মিথ্যা।"),
  tf("Spyridon Louis had trained as a professional athlete.", "NOT GIVEN", "He is described as a water carrier, but his training is not mentioned.", "স্পিরিডন লুইস পেশাদার ক্রীড়াবিদ ছিলেন কিনা: উল্লেখ নেই।"),
  tf("The Boston Marathon has been held annually since 1897.", "TRUE", "'The following year' after 1896, Boston 'held its first marathon, and the race is still held every year'.", "বোস্টন ম্যারাথন ১৮৯৭ থেকে প্রতি বছর হয়: সত্য।"),
  tf("Dorando Pietri was declared the winner of the 1908 marathon.", "FALSE", "'He was disqualified.'", "ডোরান্দো পিয়েত্রি বিজয়ী ঘোষিত হন: মিথ্যা।"),
  tf("Kipchoge's run in Vienna is the official marathon world record.", "FALSE", "'The run did not count as an official world record.'", "ভিয়েনার দৌড় সরকারি বিশ্বরেকর্ড: মিথ্যা।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Who suggested including a marathon in the 1896 Olympics?", ["Spyridon Louis", "a French scholar", "the Greek king", "Herodotus"], "B", "'A French scholar, Michel Bréal, suggested including a long-distance race.'", "একজন ফরাসি পণ্ডিত প্রস্তাব দেন।"),
  mcq("Why was the 1908 distance 42.195 kilometers?", ["It matched the ancient route.", "The route ran from Windsor Castle to the royal box in the stadium.", "It was the length of the Boston course.", "It was chosen in 1921."], "B", "'The route began at Windsor Castle and finished in the Olympic stadium, in front of the royal box.'", "উইন্ডসর ক্যাসেল থেকে স্টেডিয়ামের রাজকীয় আসন পর্যন্ত।"),
  mcq("What effect did the photographs of Kathrine Switzer have?", ["They led to her disqualification.", "They helped to change attitudes towards women runners.", "They ended the Boston Marathon.", "They were never published."], "B", "'The pictures helped to change attitudes.'", "ছবিগুলো নারী দৌড়বিদদের প্রতি মনোভাব বদলাতে সাহায্য করে।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Louis worked as a water ___.", "carrier", "'A Greek water carrier named Spyridon Louis.'", "লুইস পানি বহনকারী ছিলেন।"),
  gap("The London distance became the official standard in ___.", "1921", "'Officially adopted as the standard in 1921.'", "১৯২১ সালে লন্ডনের দূরত্ব মানদণ্ড হয়।"),
  gap("Women could officially enter Boston from ___.", "1972", "'Women were officially allowed to enter the Boston Marathon from 1972.'", "১৯৭২ থেকে নারীরা বোস্টনে অংশ নিতে পারেন।"),
  gap("Kipchoge's run used rotating ___.", "pacemakers", "'A team of pacemakers who rotated in and out.'", "কিপচোগের দৌড়ে পালাক্রমে পেসমেকার ছিল।"),
 ]),
]),
]
