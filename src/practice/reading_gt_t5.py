from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Evening Classes at Riverside Community College", [
 ("A", "<b>Digital Photography.</b> Learn to use your camera's manual settings and edit photos on a computer. Bring your own camera; a smartphone is fine. Tuesdays, 7 to 9 pm, 8 weeks."),
 ("B", "<b>Spanish for Travelers.</b> Practical phrases for hotels, restaurants and getting around. No previous knowledge needed. Course book included in the fee. Mondays, 6.30 to 8 pm, 10 weeks."),
 ("C", "<b>Home Electrics Made Safe.</b> Change a light fitting, replace a plug and understand your fuse box. All tools are provided. Places are limited to 8 people. Saturday mornings, 4 weeks."),
 ("D", "<b>Pottery for Beginners.</b> Make bowls and cups on the potter's wheel. Wear old clothes, as clay can stain. A materials charge of £20 is paid on the first evening. Wednesdays, 7 to 9.30 pm, 6 weeks."),
 ("E", "<b>Bookkeeping for Small Businesses.</b> Record income and expenses and prepare simple accounts. A laptop is required. Students who complete the course receive a certificate. Thursdays, 6 to 8 pm, 12 weeks."),
], [
 group("Look at the five classes, A to E. For which class are the following statements true? You may use any letter more than once.", [
  m("Students have to pay an extra cost at the start.", "D", "'A materials charge of £20 is paid on the first evening.'", "শুরুতে বাড়তি খরচ দিতে হয়: D।"),
  m("A phone can be used instead of special equipment.", "A", "'Bring your own camera; a smartphone is fine.'", "বিশেষ যন্ত্রের বদলে ফোন ব্যবহার করা যায়: A।"),
  m("It takes place during the day at the weekend.", "C", "'Saturday mornings.'", "সপ্তাহান্তে দিনের বেলায় হয়: C।"),
  m("The group size is restricted.", "C", "'Places are limited to 8 people.'", "দলের আকার সীমিত: C।"),
  m("It is the longest course.", "E", "Bookkeeping runs for 12 weeks, longer than the others.", "সবচেয়ে দীর্ঘ কোর্স: E।"),
  m("Learners get a document showing they finished the course.", "E", "'Students who complete the course receive a certificate.'", "কোর্স শেষে সনদ পাওয়া যায়: E।"),
  m("The price includes a textbook.", "B", "'Course book included in the fee.'", "দামের মধ্যে পাঠ্যবই আছে: B।"),
 ], options=[("A", "Digital Photography"), ("B", "Spanish for Travelers"), ("C", "Home Electrics Made Safe"), ("D", "Pottery for Beginners"), ("E", "Bookkeeping for Small Businesses")]),
]),
rpart("Section 1 (continued): Westfield Leisure Pool: Rules for Swimmers", [
 ("", "The pool is open from 6.30 am to 9.30 pm on weekdays and from 8 am to 6 pm at weekends. The early-morning session, from 6.30 to 8 am, is for adults swimming lengths only."),
 ("", "Children under 8 must be accompanied in the water by an adult aged 16 or over. One adult may supervise no more than two children under 8."),
 ("", "All swimmers must shower before entering the pool. Outdoor shoes are not permitted beyond the changing rooms. Lockers take a £1 coin, which is returned when the locker is opened."),
 ("", "Diving is allowed only at the deep end, where the water is 3.5 meters deep, and only when the lifeguard has raised the blue flag. Inflatable toys may be used during family sessions on Saturday and Sunday afternoons."),
 ("", "Members can book lanes up to seven days in advance online. Non-members may book up to two days in advance at reception."),
], [
 group(TFNG, [
  tf("Children can join the early-morning session if an adult is with them.", "FALSE", "The early-morning session 'is for adults swimming lengths only'.", "প্রাপ্তবয়স্ক সাথে থাকলে শিশুরা ভোরের সেশনে যেতে পারে: মিথ্যা।"),
  tf("An adult can look after three children aged 6 in the water.", "FALSE", "'One adult may supervise no more than two children under 8.'", "একজন প্রাপ্তবয়স্ক ছয় বছরের তিন শিশুকে দেখতে পারেন: মিথ্যা।"),
  tf("Swimmers get their locker coin back.", "TRUE", "'A £1 coin, which is returned when the locker is opened.'", "লকারের কয়েন ফেরত পাওয়া যায়: সত্য।"),
  tf("Diving is permitted whenever the deep end is quiet.", "FALSE", "Only 'when the lifeguard has raised the blue flag'.", "গভীর অংশ ফাঁকা থাকলেই ডাইভ দেওয়া যায়: মিথ্যা।"),
  tf("Inflatable toys can be used on weekday evenings.", "FALSE", "Only 'during family sessions on Saturday and Sunday afternoons'.", "কর্মদিবসের সন্ধ্যায় ফোলানো খেলনা ব্যবহার করা যায়: মিথ্যা।"),
  tf("The pool has a separate area for young children.", "NOT GIVEN", "No separate children's area is mentioned.", "শিশুদের জন্য আলাদা জায়গা আছে কিনা: উল্লেখ নেই।"),
  tf("Non-members can book lanes online.", "FALSE", "Non-members book 'at reception'; online booking is for members.", "অ-সদস্যরা অনলাইনে লেন বুক করতে পারেন: মিথ্যা।"),
 ]),
]),
rpart("Section 2: Your First Week at Harlow Logistics", [
 ("", "<b>Before you arrive.</b> Please bring your passport or another photo ID, your bank details for salary payments and your signed contract. You will receive a staff card with your photo on your first morning, so you do not need to bring a photograph."),
 ("", "<b>Day one.</b> Report to the main reception at 8.45 am, where your line manager will meet you. The morning is spent on a health and safety briefing, which all new staff must complete before they enter the warehouse, whatever their role."),
 ("", "<b>Training.</b> During your first week, you will shadow an experienced colleague, known as your 'buddy', who will show you how systems work and answer questions. You will also complete four short online modules on data protection, fire safety, equality and the company's computer systems. These must be finished by the end of your second week."),
 ("", "<b>Pay and hours.</b> Staff are paid monthly, on the last working day of the month. Your first payment may include only part of a month. Overtime must be agreed in advance with your line manager and is paid at one and a half times the normal hourly rate."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("New staff should bring photo ID, bank details and their signed ___.", "contract", "'Your signed contract.'", "নতুন কর্মীদের সই করা চুক্তিপত্র আনতে হবে।"),
  gap("A staff card is given on the first ___.", "morning", "'You will receive a staff card... on your first morning.'", "প্রথম সকালে স্টাফ কার্ড দেওয়া হয়।"),
  gap("On day one, staff meet their ___ at reception.", "line manager", "'Your line manager will meet you.'", "প্রথম দিনে রিসেপশনে লাইন ম্যানেজারের সাথে দেখা হয়।"),
  gap("Everyone must attend a ___ briefing before entering the warehouse.", "health and safety", "'A health and safety briefing, which all new staff must complete.'", "গুদামে ঢোকার আগে স্বাস্থ্য ও নিরাপত্তা ব্রিফিং বাধ্যতামূলক।"),
  gap("The online modules must be completed by the end of the ___ week.", "second", "'These must be finished by the end of your second week.'", "অনলাইন মডিউল দ্বিতীয় সপ্তাহের শেষে শেষ করতে হবে।"),
  gap("Overtime is paid at ___ times the normal rate.", ["one and a half", "1.5"], "'Paid at one and a half times the normal hourly rate.'", "ওভারটাইম স্বাভাবিক হারের দেড় গুণ।"),
 ]),
]),
rpart("Section 2 (continued): Using the Company Car Pool", [
 ("", "Harlow Logistics keeps six cars for business journeys. Staff may not use them for travel between home and work."),
 ("", "To book a car, use the online booking system at least 24 hours before your journey. Keys are collected from the security office, where you must show your driving license on your first booking."),
 ("", "Before driving, walk around the car and report any damage on the form kept in the glove box. If you do not report damage, you may be held responsible for it."),
 ("", "Cars must be returned with at least a quarter of a tank of fuel. Use the company fuel card to pay; receipts must be handed in to the finance team within a week."),
 ("", "Parking fines received while using a company car are the responsibility of the driver. Smoking is not allowed in any company vehicle."),
], [
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Cars cannot be used for travel between home and ___.", "work", "'Staff may not use them for travel between home and work.'", "বাড়ি ও কর্মস্থলের মধ্যে যাতায়াতে গাড়ি ব্যবহার করা যাবে না।"),
  gap("Collect keys from the ___ office.", "security", "'Keys are collected from the security office.'", "চাবি নিতে হয় সিকিউরিটি অফিস থেকে।"),
  gap("Show your driving ___ the first time you book.", "license", "'You must show your driving license on your first booking.'", "প্রথম বুকিংয়ে ড্রাইভিং লাইসেন্স দেখাতে হবে।"),
  gap("Report damage on the form in the ___ box.", "glove", "'The form kept in the glove box.'", "ক্ষতির কথা গ্লাভ বক্সের ফর্মে লিখতে হবে।"),
  gap("Return the car with at least a ___ of a tank of fuel.", "quarter", "'At least a quarter of a tank of fuel.'", "কমপক্ষে এক-চতুর্থাংশ ট্যাংক জ্বালানি রেখে ফেরত দিতে হবে।"),
  gap("Hand fuel ___ to the finance team within a week.", "receipts", "'Receipts must be handed in to the finance team within a week.'", "জ্বালানির রসিদ এক সপ্তাহের মধ্যে ফাইন্যান্স টিমকে দিতে হবে।"),
  gap("The ___ pays any parking fines.", "driver", "'Parking fines... are the responsibility of the driver.'", "পার্কিং জরিমানা চালককে দিতে হয়।"),
 ]),
]),
rpart("Section 3: The Story of the London Underground", [
 ("", "In the middle of the nineteenth century, London's streets were among the most crowded in the world. Horse-drawn buses, carts and pedestrians fought for space, and journeys across the city could take hours. One solution, proposed by a city official named Charles Pearson, was to build a railway beneath the streets."),
 ("", "The world's first underground railway, the Metropolitan Railway, opened in January 1863 between Paddington and Farringdon. It was built by the 'cut and cover' method: workers dug a deep trench along the line of a street, built the tunnel and then covered it over again. The trains were pulled by steam locomotives, and although the tunnels had openings to let out smoke, passengers often complained about the air. Even so, around 38,000 people used the line on its first day."),
 ("", "A major advance came in 1890 with the City and South London Railway. Its tunnels were dug deep underground with a tunneling shield, so they did not disturb the streets above, and its trains were powered by electricity. Because the tunnels were round and narrow, Londoners soon called the new lines 'the Tube', a name that is still used today."),
 ("", "As the network grew, it became complicated to understand. In 1931, an engineering draftsman named Harry Beck designed a new map in his spare time. Instead of showing real distances, he used straight lines, regular angles and evenly spaced stations, much like an electrical circuit diagram. The Underground's managers were unsure at first, but when the map was printed in 1933 it was a great success, and it has influenced transport maps around the world."),
 ("", "During the Second World War, many stations served as air-raid shelters. On some nights, more than 150,000 people slept on the platforms. More recently, the Underground introduced a smart card for fares in 2003, and in 2022 the Elizabeth line opened, adding a new east-west railway across the city."),
], [
 group(TFNG, [
  tf("Charles Pearson suggested building a railway under the streets.", "TRUE", "'One solution, proposed by a city official named Charles Pearson, was to build a railway beneath the streets.'", "চার্লস পিয়ারসন মাটির নিচে রেলপথের প্রস্তাব দেন: সত্য।"),
  tf("The first underground line was dug deep below the surface.", "FALSE", "It used 'cut and cover', a trench along a street; deep tunnels came later in 1890.", "প্রথম লাইন মাটির অনেক গভীরে খোঁড়া হয়েছিল: মিথ্যা।"),
  tf("Passengers were unhappy with the air in the early tunnels.", "TRUE", "'Passengers often complained about the air.'", "প্রথম দিকের সুড়ঙ্গের বাতাস নিয়ে যাত্রীরা অসন্তুষ্ট ছিলেন: সত্য।"),
  tf("Fewer than 10,000 people used the Metropolitan Railway on its opening day.", "FALSE", "'Around 38,000 people used the line on its first day.'", "প্রথম দিনে 10,000 জনের কম যাত্রী ছিল: মিথ্যা।"),
  tf("The City and South London Railway was more expensive to build than the Metropolitan Railway.", "NOT GIVEN", "Building costs are not compared.", "দুই রেলপথের নির্মাণ খরচের তুলনা: উল্লেখ নেই।"),
  tf("Harry Beck was employed full-time as a mapmaker.", "FALSE", "He was 'an engineering draftsman' who designed the map 'in his spare time'.", "হ্যারি বেক পূর্ণকালীন মানচিত্রকার ছিলেন: মিথ্যা।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why was the name 'the Tube' given to the deep lines?", ["They were powered by electricity.", "The tunnels were round and narrow.", "They used steam trains.", "They ran under the river."], "B", "'Because the tunnels were round and narrow, Londoners soon called the new lines \"the Tube\".'", "গোল ও সরু সুড়ঙ্গের কারণে নাম হয় 'টিউব'।"),
  mcq("What was special about Beck's map?", ["It showed exact distances.", "It looked like a circuit diagram rather than a real map.", "It was the first colored map.", "It showed street names."], "B", "'Instead of showing real distances, he used straight lines... much like an electrical circuit diagram.'", "বেকের মানচিত্র বাস্তব দূরত্ব না দেখিয়ে সার্কিট ডায়াগ্রামের মতো ছিল।"),
  mcq("How did the Underground's managers first react to Beck's map?", ["They rejected it completely.", "They were uncertain about it.", "They paid him a large fee.", "They printed it immediately in 1931."], "B", "'The Underground's managers were unsure at first.'", "ব্যবস্থাপকরা প্রথমে অনিশ্চিত ছিলেন।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("In the 1940s, stations were used as ___ during the war.", "shelters", "'Many stations served as air-raid shelters.'", "যুদ্ধের সময় স্টেশনগুলো আশ্রয়কেন্দ্র হিসেবে ব্যবহৃত হত।"),
  gap("On some nights, over ___ people slept on the platforms.", ["150,000", "150000"], "'More than 150,000 people slept on the platforms.'", "কিছু রাতে 150,000 জনের বেশি মানুষ প্ল্যাটফর্মে ঘুমাত।"),
  gap("A smart ___ for fares was introduced in 2003.", "card", "'Introduced a smart card for fares in 2003.'", "2003 সালে ভাড়ার জন্য স্মার্ট কার্ড চালু হয়।"),
  gap("The Elizabeth line opened in ___.", "2022", "'In 2022 the Elizabeth line opened.'", "এলিজাবেথ লাইন চালু হয় 2022 সালে।"),
 ]),
]),
]
