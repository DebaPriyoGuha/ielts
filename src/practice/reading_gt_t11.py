from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Swimming Lessons for Children", [
 ("A", "<b>Aqua Tots at Parkside Pool.</b> For babies and toddlers from 6 months to 3 years, with a parent in the water. Classes last 30 minutes and focus on building confidence through songs and games. Tuesdays and Thursdays, 10 am. $60 for a block of six lessons."),
 ("B", "<b>Dolphin Club at Hillview Leisure Center.</b> Group lessons for children aged 4 to 11, in groups of no more than eight. Children are tested in the first lesson and placed in one of five levels. Saturday mornings. $8 per lesson, paid monthly by direct debit. Free parking for members."),
 ("C", "<b>SwimFast Academy.</b> One-to-one lessons with a qualified coach at a time that suits you, seven days a week, including evenings. Ideal for nervous children or those who need to catch up quickly. $35 per 30-minute lesson. Lessons canceled with less than 24 hours' notice are charged in full."),
 ("D", "<b>Riverside School Pool.</b> Lessons for children aged 7 to 14 who can already swim 25 meters, with the option of training for lifesaving awards. Wednesday evenings during school terms only. $90 per term. Goggles are compulsory."),
 ("E", "<b>Lakeview Outdoor Swimming.</b> Open-water sessions in the lake for confident swimmers aged 10 and over, June to August. Wetsuits can be hired for $5. A parent or guardian must sign a safety form before the first session."),
], [
 group("Look at the five swimming programs, A to E. For which program are the following statements true? You may use any letter more than once.", [
  m("A parent has to swim with the child.", "A", "'With a parent in the water.'", "অভিভাবককে সাথে পানিতে নামতে হয়: A।"),
  m("Children are put into a level after an assessment.", "B", "'Children are tested in the first lesson and placed in one of five levels.'", "মূল্যায়নের পর লেভেলে রাখা হয়: B।"),
  m("It only runs during the summer months.", "E", "'June to August.' D runs in school terms, which is not only summer.", "শুধু গ্রীষ্মকালে চলে: E।"),
  m("Lessons can be arranged for late in the day.", "C", "'Seven days a week, including evenings.'", "সন্ধ্যায়ও পাঠের ব্যবস্থা করা যায়: C।"),
  m("Children must be able to swim a certain distance before joining.", "D", "'Children... who can already swim 25 meters.'", "যোগ দেওয়ার আগে নির্দিষ্ট দূরত্ব সাঁতার জানতে হয়: D।"),
  m("Special clothing can be rented.", "E", "'Wetsuits can be hired for $5.'", "বিশেষ পোশাক ভাড়া পাওয়া যায়: E।"),
  m("You may have to pay for a lesson you do not attend.", "C", "'Lessons canceled with less than 24 hours' notice are charged in full.'", "না গেলেও টাকা দিতে হতে পারে: C।"),
 ], options=[("A", "Aqua Tots"), ("B", "Dolphin Club"), ("C", "SwimFast Academy"), ("D", "Riverside School Pool"), ("E", "Lakeview Outdoor Swimming")]),
]),
rpart("Section 1 (continued): Northside Dental Practice: Information for New Patients", [
 ("", "Thank you for choosing Northside Dental Practice. We are currently accepting new patients of all ages. To register, please complete the medical history form, either online or at reception, and bring it with you to your first appointment together with a list of any medicines you are taking."),
 ("", "Your first appointment will last about 40 minutes and will include a full check-up and, if needed, X-rays. Children under 16 must be accompanied by an adult. We recommend that most patients have a check-up every six months, although your dentist may advise a different interval depending on the health of your teeth and gums."),
 ("", "Appointments can be booked by phone or through our website. We send a reminder by text message two days before each appointment. If you need to cancel, please give us at least 24 hours' notice. Patients who miss two appointments in a row without letting us know may be removed from our list."),
 ("", "If you have a dental emergency, such as severe pain or swelling, call us before 9 am and we will do our best to see you the same day. Outside opening hours, our answering machine will give you the number of the local emergency dental service."),
 ("", "Payment is due at the end of each appointment. We accept cash and all major cards. We also offer a monthly payment plan, which covers two check-ups and two cleaning appointments a year."),
], [
 group(TFNG, [
  tf("The practice is only accepting adult patients at present.", "FALSE", "'We are currently accepting new patients of all ages.'", "এখন শুধু প্রাপ্তবয়স্ক রোগী নেওয়া হচ্ছে: মিথ্যা।"),
  tf("New patients must fill in the medical history form before the first appointment.", "TRUE", "'Complete the medical history form... and bring it with you to your first appointment.'", "প্রথম অ্যাপয়েন্টমেন্টের আগে ফর্ম পূরণ করতে হবে: সত্য।"),
  tf("Every patient must have a check-up twice a year.", "FALSE", "Every six months is recommended for most patients, but 'your dentist may advise a different interval'.", "সব রোগীকে বছরে দুবার চেক-আপ করাতেই হবে: মিথ্যা।"),
  tf("Patients are reminded about their appointments by email.", "FALSE", "'We send a reminder by text message.'", "ইমেইলে অ্যাপয়েন্টমেন্টের কথা মনে করানো হয়: মিথ্যা।"),
  tf("Patients who miss two appointments without warning may lose their place at the practice.", "TRUE", "'May be removed from our list.'", "দুবার না জানিয়ে না এলে তালিকা থেকে বাদ পড়তে পারেন: সত্য।"),
  tf("Emergency patients who call early may be seen on the same day.", "TRUE", "'Call us before 9 am and we will do our best to see you the same day.'", "সকালে ফোন করলে একই দিনে দেখা হতে পারে: সত্য।"),
  tf("The monthly payment plan is cheaper than paying for each appointment.", "NOT GIVEN", "The plan is described, but its cost is not compared.", "মাসিক পরিকল্পনা সস্তা কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Health and Safety in the Warehouse", [
 ("", "All new warehouse staff must attend a half-day safety induction before starting work. During the induction you will be shown the emergency exits, the first aid points and the assembly point in the staff car park, where everyone must gather if the fire alarm sounds."),
 ("", "Safety boots with steel toe caps must be worn at all times in the warehouse. The company will provide your first pair free of charge. High-visibility vests are kept at the entrance and must be put on before you enter the loading area."),
 ("", "Forklift trucks may only be driven by staff who hold a valid forklift license. If you do not have one, the company can arrange a five-day training course. Pedestrians must keep to the walkways marked in yellow and should never walk behind a reversing vehicle."),
 ("", "Report any accident, however small, to your supervisor and record it in the accident book, which is kept in the supervisor's office. Near misses, where an accident almost happened, should also be reported, as they help us to prevent future injuries."),
 ("", "Mobile phones must not be used while you are operating machinery. Personal phones should be kept in your locker during shifts."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("If the fire alarm sounds, staff gather at the assembly point in the staff ___.", "car park", "'The assembly point in the staff car park.'", "ফায়ার অ্যালার্ম বাজলে স্টাফ কার পার্কে জড়ো হতে হবে।"),
  gap("Safety boots must have steel ___.", "toe caps", "'Safety boots with steel toe caps must be worn at all times.'", "সেফটি বুটে স্টিলের টো ক্যাপ থাকতে হবে।"),
  gap("High-visibility vests must be worn in the ___.", "loading area", "'Before you enter the loading area.'", "লোডিং এলাকায় উজ্জ্বল ভেস্ট পরতে হবে।"),
  gap("Staff without a license can take a ___ training course.", ["five-day", "5-day"], "'The company can arrange a five-day training course.'", "লাইসেন্স না থাকলে পাঁচ দিনের প্রশিক্ষণ।"),
  gap("Pedestrians must use the walkways marked in ___.", "yellow", "'Keep to the walkways marked in yellow.'", "পথচারীরা হলুদ দাগের পথ ব্যবহার করবেন।"),
  gap("Accidents must be recorded in the ___.", "accident book", "'Record it in the accident book.'", "দুর্ঘটনা অ্যাক্সিডেন্ট বুকে লিখতে হবে।"),
 ]),
]),
rpart("Section 2 (continued): Requesting Flexible Working", [
 ("", "All employees who have worked for the company for at least 26 weeks can apply for flexible working. This might mean changing your start and finish times, working part-time, compressing your hours into fewer days or working from home on some days."),
 ("", "To apply, complete the flexible working request form on the staff website and send it to your line manager. Explain clearly what change you would like, when you would like it to start and how you think it might affect your team. You can make one request in any twelve-month period."),
 ("", "Your manager will arrange a meeting with you within 28 days to discuss the request. You may bring a colleague to this meeting if you wish. A decision will be made in writing within three months of your application."),
 ("", "Requests can only be refused for a genuine business reason, such as the extra cost being too high or customer service being affected. If your request is refused, you can appeal within 14 days by writing to the Human Resources department."),
 ("", "In some cases, your manager may suggest a trial period, usually of six weeks, to see whether the new arrangement works in practice."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Employees must have worked for the company for at least ___ weeks", "26", "'For at least 26 weeks.'", "অন্তত ২৬ সপ্তাহ কাজ করতে হবে।"),
  gap("Send the completed form to your line ___", "manager", "'Send it to your line manager.'", "ফর্ম লাইন ম্যানেজারকে পাঠান।"),
  gap("Only one request is allowed every ___ months", ["twelve", "12"], "'One request in any twelve-month period.'", "বারো মাসে একবারই আবেদন।"),
  gap("A ___ may come with you to the meeting", "colleague", "'You may bring a colleague to this meeting.'", "মিটিংয়ে একজন সহকর্মী আনতে পারেন।"),
  gap("Reasons for refusal must be related to the ___", "business", "'A genuine business reason.'", "প্রত্যাখ্যানের কারণ ব্যবসায়িক হতে হবে।"),
  gap("Appeals go to the Human Resources ___", "department", "'Writing to the Human Resources department.'", "আপিল মানব সম্পদ বিভাগে।"),
  gap("A trial period normally lasts ___ weeks", ["six", "6"], "'A trial period, usually of six weeks.'", "পরীক্ষামূলক সময় সাধারণত ছয় সপ্তাহ।"),
 ]),
]),
rpart("Section 3: The Box That Changed the World", [
 ("", "Almost everything we buy, from clothes and phones to bananas and furniture, has spent part of its life inside a steel box. The shipping container is one of the least glamorous inventions of the twentieth century, but few have had a greater effect on the world economy. By making it cheap to move goods across oceans, it helped to create the global supply chains on which modern trade depends."),
 ("", "Before containers, cargo was shipped in what was known as break-bulk form. Goods were packed in sacks, barrels, boxes and crates of every shape and size, and each item had to be lifted on and off the ship separately, often by hand. A typical cargo ship might carry hundreds of thousands of separate items. Loading and unloading could take a week or more, and ships often spent as much time in port as they did at sea. The work was hard and dangerous for the dockworkers who did it, and theft was common, because goods were easy to pick up and carry away."),
 ("", "The man usually credited with changing this was Malcom McLean, the owner of a trucking company in the United States. According to a story he often told, the idea came to him in 1937 while he sat in his truck at a port in New Jersey, waiting for hours while his cargo was unloaded one piece at a time. He wondered why the whole trailer could not simply be lifted onto the ship. It was almost twenty years before he put the idea into practice. In April 1956, a converted oil tanker called the Ideal X sailed from Newark, New Jersey, to Houston, Texas, carrying 58 metal containers on its deck. McLean later calculated that loading the ship had cost less than 16 cents per ton, compared with almost six dollars per ton for loose cargo."),
 ("", "McLean was not the first person to put cargo in boxes, and his success depended on many other people. Engineers had to design cranes that could lift containers quickly, and ships that could stack them securely. Most importantly, containers had to be standardized. In the early years, different shipping companies used boxes of different sizes, which could not be handled by each other's equipment. It took more than a decade of negotiation before international standards were agreed in the late 1960s. Today, ship capacity is still measured in 'twenty-foot equivalent units', or TEUs, based on the size of the standard small container."),
 ("", "The effects were dramatic. Because containers could be moved directly from ships to trucks and trains, goods could travel from a factory in one continent to a shop in another without ever being unpacked. The cost of shipping fell so much that it became economical to manufacture goods far from where they were sold. Port cities changed too. Container ships needed deep water and large areas of flat land for storing boxes, so many traditional city-center docks, such as those in London and New York, declined, while new container terminals were built elsewhere. Far fewer dockworkers were needed, and in many ports strikes and protests followed the arrival of containers."),
 ("", "Container ships have grown enormously since the Ideal X. The largest now carry more than 20,000 TEUs and are around 400 meters long, almost four times the length of a football field. Yet the system has weaknesses. When a single large ship became stuck in the Suez Canal in 2021, blocking the route for six days, the delay affected supply chains around the world. The sheer size of modern ships also means that only a limited number of ports can handle them."),
], [
 group(TFNG, [
  tf("Break-bulk cargo ships sometimes spent as long in port as at sea.", "TRUE", "'Ships often spent as much time in port as they did at sea.'", "ব্রেক-বাল্ক জাহাজ বন্দরে ও সমুদ্রে সমান সময় কাটাত: সত্য।"),
  tf("Theft was rare before containers were introduced.", "FALSE", "'Theft was common, because goods were easy to pick up.'", "কন্টেইনারের আগে চুরি বিরল ছিল: মিথ্যা।"),
  tf("McLean put his idea into practice soon after he first thought of it.", "FALSE", "'It was almost twenty years before he put the idea into practice.'", "ধারণা পাওয়ার পরপরই ম্যাকলিন তা বাস্তবায়ন করেন: মিথ্যা।"),
  tf("The Ideal X had originally been built to carry oil.", "TRUE", "'A converted oil tanker called the Ideal X.'", "আইডিয়াল এক্স আসলে তেলবাহী জাহাজ ছিল: সত্য।"),
  tf("McLean designed the first cranes for lifting containers himself.", "NOT GIVEN", "The text says engineers had to design cranes, but not who designed the first ones.", "ম্যাকলিন নিজে ক্রেন নকশা করেছিলেন কিনা: উল্লেখ নেই।"),
  tf("Containers reduced the number of jobs for dockworkers.", "TRUE", "'Far fewer dockworkers were needed.'", "কন্টেইনার ডকশ্রমিকের কাজ কমিয়েছে: সত্য।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What problem did early container users face?", ["Containers were too heavy for ships.", "Companies used containers of different sizes.", "Trucks could not carry containers.", "Containers were often stolen."], "B", "'Different shipping companies used boxes of different sizes, which could not be handled by each other's equipment.'", "বিভিন্ন কোম্পানির কন্টেইনারের মাপ ভিন্ন ছিল।"),
  mcq("Why did many city-center docks decline?", ["Container ships needed deep water and a lot of space.", "Cities banned container ships.", "Dockworkers refused to work there.", "They were too far from factories."], "A", "'Container ships needed deep water and large areas of flat land.'", "কন্টেইনার জাহাজের গভীর পানি ও বড় জায়গা লাগে।"),
  mcq("What does the 2021 Suez Canal event illustrate?", ["Container ships are unsafe.", "The system can be disrupted by a single problem.", "The canal is too small for modern trade.", "Ships are getting smaller."], "B", "One stuck ship 'affected supply chains around the world'.", "একটি সমস্যায় পুরো ব্যবস্থা ব্যাহত হতে পারে।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("McLean owned a ___ company.", "trucking", "'The owner of a trucking company.'", "ম্যাকলিনের একটি ট্রাক কোম্পানি ছিল।"),
  gap("The Ideal X carried ___ containers to Houston.", "58", "'Carrying 58 metal containers on its deck.'", "আইডিয়াল এক্স ৫৮টি কন্টেইনার বহন করে।"),
  gap("International standards for containers were agreed in the late ___.", "1960s", "'International standards were agreed in the late 1960s.'", "আন্তর্জাতিক মান ১৯৬০-এর দশকের শেষে।"),
  gap("The largest ships today are about ___ meters long.", "400", "'Are around 400 meters long.'", "বৃহত্তম জাহাজ প্রায় ৪০০ মিটার লম্বা।"),
 ]),
]),
]
