from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Car Rental at Westport Airport", [
 ("A", "<b>QuickDrive.</b> Desk inside the arrivals hall. Wide choice of small cars. Unlimited mileage. Drivers must be 25 or over. A credit card is required for the deposit."),
 ("B", "<b>EcoRent.</b> Electric and hybrid cars only. A free shuttle bus runs every 15 minutes to the rental office, five minutes from the terminal. Drivers aged 21 to 24 pay a small daily fee."),
 ("C", "<b>FamilyWheels.</b> Seven-seat vehicles and minivans. Child seats provided free of charge. Return the car with a full tank, or pay a refueling charge."),
 ("D", "<b>BudgetCar.</b> Lowest prices at the airport. Book at least 7 days ahead for the best rates. Mileage limited to 200 km per day; extra kilometers are charged."),
 ("E", "<b>Prestige Motors.</b> Luxury and sports cars. Delivery to your hotel available. All drivers must have held a full license for at least five years."),
], [
 group("Look at the five car rental companies, A to E. For which company are the following statements true? You may use any letter more than once.", [
  m("You do not need to leave the terminal building to collect a car.", "A", "'Desk inside the arrivals hall.'", "গাড়ি নিতে টার্মিনাল ছাড়তে হয় না: A।"),
  m("Young drivers can rent a car for an extra cost.", "B", "'Drivers aged 21 to 24 pay a small daily fee.'", "তরুণ চালকরা অতিরিক্ত খরচে গাড়ি নিতে পারেন: B।"),
  m("There is a limit on how far you can drive each day.", "D", "'Mileage limited to 200 km per day.'", "প্রতিদিন কতদূর চালানো যাবে তার সীমা আছে: D।"),
  m("It offers no cars that run only on petrol.", "B", "'Electric and hybrid cars only.'", "শুধু পেট্রলে চলা গাড়ি নেই: B।"),
  m("Customers can receive the car where they are staying.", "E", "'Delivery to your hotel available.'", "যেখানে থাকেন সেখানে গাড়ি পৌঁছে দেয়: E।"),
  m("Parents do not have to pay for equipment for children.", "C", "'Child seats provided free of charge.'", "শিশুদের সরঞ্জামের জন্য টাকা লাগে না: C।"),
  m("Drivers need many years of driving experience.", "E", "'Held a full license for at least five years.'", "চালকের বহু বছরের অভিজ্ঞতা লাগে: E।"),
 ], options=[("A", "QuickDrive"), ("B", "EcoRent"), ("C", "FamilyWheels"), ("D", "BudgetCar"), ("E", "Prestige Motors")]),
]),
rpart("Section 1 (continued): Museum of Science: Visitor Information", [
 ("", "The museum is open daily from 10 am to 6 pm, and until 9 pm on the first Thursday of every month, when entry to the main galleries is free."),
 ("", "General admission costs $18 for adults and $10 for children aged 4 to 16. Children under 4 enter free. Tickets for the planetarium show must be booked separately and cost an extra $6."),
 ("", "Large bags and suitcases are not permitted in the galleries and must be left in the cloakroom, which is free of charge. Food may be eaten only in the café and the picnic area on the ground floor."),
 ("", "Photography without flash is allowed in all galleries except the temporary exhibition. Tripods may not be used at any time."),
 ("", "Wheelchairs can be borrowed free of charge from the information desk. All floors can be reached by lift."),
], [
 group(TFNG, [
  tf("The museum stays open late every Thursday.", "FALSE", "Only 'on the first Thursday of every month'.", "প্রতি বৃহস্পতিবার জাদুঘর দেরি পর্যন্ত খোলা: মিথ্যা।"),
  tf("A child aged 3 does not need a ticket.", "TRUE", "'Children under 4 enter free.'", "৩ বছরের শিশুর টিকিট লাগে না: সত্য।"),
  tf("The general admission ticket includes the planetarium show.", "FALSE", "Planetarium tickets 'must be booked separately and cost an extra $6'.", "সাধারণ টিকিটে প্ল্যানেটেরিয়াম শো আছে: মিথ্যা।"),
  tf("Visitors must pay to leave a suitcase in the cloakroom.", "FALSE", "The cloakroom 'is free of charge'.", "ক্লোকরুমে সুটকেস রাখতে টাকা লাগে: মিথ্যা।"),
  tf("Visitors may take photos without flash in the temporary exhibition.", "FALSE", "Photography is allowed 'in all galleries except the temporary exhibition'.", "অস্থায়ী প্রদর্শনীতে ফ্ল্যাশ ছাড়া ছবি তোলা যায়: মিথ্যা।"),
  tf("The museum shop sells science kits for children.", "NOT GIVEN", "A museum shop is not mentioned.", "জাদুঘরের দোকানে শিশুদের বিজ্ঞান কিট বিক্রি হয় কিনা: উল্লেখ নেই।"),
  tf("Visitors can borrow a wheelchair without paying.", "TRUE", "'Wheelchairs can be borrowed free of charge.'", "বিনামূল্যে হুইলচেয়ার ধার নেওয়া যায়: সত্য।"),
 ]),
]),
rpart("Section 2: The Staff Restaurant", [
 ("", "The staff restaurant on the ground floor serves breakfast from 7.30 to 9.30 am and lunch from 12 noon to 2.30 pm, Monday to Friday. Hot and cold drinks and snacks are available from the coffee bar on the third floor throughout the day."),
 ("", "Meals are subsidized by the company, so prices are lower than in local cafés. Payment is by staff card only; cash is not accepted. You can add money to your card at the machines by the restaurant entrance or through the staff website."),
 ("", "A different vegetarian main course is offered every day, and vegan and gluten-free options are always available. If you have a food allergy, please speak to the chef before ordering, as all dishes are prepared in the same kitchen."),
 ("", "To reduce waste, the restaurant no longer provides disposable cups. Staff can buy a reusable cup at the coffee bar, which comes with five free coffees. Please return trays and dishes to the collection point when you have finished."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Lunch is served until ___ pm.", ["2.30", "2:30"], "'Lunch from 12 noon to 2.30 pm.'", "দুপুরের খাবার বেলা ২টা ৩০ পর্যন্ত।"),
  gap("Snacks are available all day from the ___.", "coffee bar", "'The coffee bar on the third floor throughout the day.'", "সারাদিন কফি বার থেকে নাশতা পাওয়া যায়।"),
  gap("Meals are cheaper because they are ___ by the company.", "subsidized", "'Meals are subsidized by the company.'", "কোম্পানির ভর্তুকির কারণে খাবার সস্তা।"),
  gap("Staff can only pay with their ___.", "staff card", "'Payment is by staff card only.'", "শুধু স্টাফ কার্ডে পরিশোধ করা যায়।"),
  gap("People with allergies should talk to the ___ first.", "chef", "'Please speak to the chef before ordering.'", "অ্যালার্জি থাকলে আগে শেফের সাথে কথা বলুন।"),
  gap("A reusable cup comes with ___ free coffees.", ["5", "five"], "'Comes with five free coffees.'", "রিইউজেবল কাপের সাথে পাঁচটি কফি বিনামূল্যে।"),
 ]),
]),
rpart("Section 2 (continued): Reporting Sickness Absence", [
 ("", "If you are unable to come to work because of illness, you must phone your line manager before 9.30 am on the first day of absence. Text messages and emails are not acceptable unless you are unable to speak."),
 ("", "Tell your manager the reason for your absence and how long you expect to be away. If you have any urgent work, explain what needs to be done so that a colleague can cover it."),
 ("", "For absences of up to seven calendar days, you can certify the illness yourself by completing a self-certification form on the staff website when you return. For longer absences, you will need a note from your doctor."),
 ("", "On your return, your manager will hold a short return-to-work meeting with you. This is to check that you are well enough to work and to discuss any support you may need, such as a temporary change to your duties."),
 ("", "Staff who are absent more than four times in a twelve-month period will be invited to a meeting with Human Resources."),
], [
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Phone your manager before 9.30 am on the ___ day", "first", "'Before 9.30 am on the first day of absence.'", "অনুপস্থিতির প্রথম দিন সকাল ৯টা ৩০-এর আগে ফোন করুন।"),
  gap("Texts and emails are only acceptable if you cannot ___", "speak", "'Unless you are unable to speak.'", "কথা বলতে না পারলেই শুধু টেক্সট বা ইমেইল চলে।"),
  gap("Explain urgent work so a ___ can cover it", "colleague", "'So that a colleague can cover it.'", "জরুরি কাজ ব্যাখ্যা করুন যাতে সহকর্মী সামলাতে পারেন।"),
  gap("Up to seven days: complete a self-certification ___", "form", "'Completing a self-certification form.'", "সাত দিন পর্যন্ত: সেলফ-সার্টিফিকেশন ফর্ম পূরণ করুন।"),
  gap("Longer absences need a note from your ___", "doctor", "'A note from your doctor.'", "দীর্ঘ অনুপস্থিতিতে ডাক্তারের চিঠি লাগে।"),
  gap("A return-to-work meeting may discuss a temporary change to your ___", "duties", "'A temporary change to your duties.'", "কাজে ফেরার বৈঠকে দায়িত্বের অস্থায়ী পরিবর্তন আলোচনা হতে পারে।"),
  gap("More than ___ absences in a year leads to a meeting with HR", "four", "'Absent more than four times in a twelve-month period.'", "বছরে চারবারের বেশি অনুপস্থিতিতে এইচআর বৈঠক।"),
 ]),
]),
rpart("Section 3: Sending a Letter: A Short History of the Post", [
 ("", "Systems for carrying messages are almost as old as writing. The rulers of ancient Persia and Rome built networks of roads and relay stations, where messengers could change horses and carry official letters quickly across their empires. For ordinary people, however, sending a letter was usually slow, expensive and uncertain."),
 ("", "In Britain in the early nineteenth century, the cost of a letter depended on the distance it traveled and the number of sheets of paper it contained, and the charge was usually paid by the person who received it. Many people refused to accept letters they could not afford, and some developed clever tricks, such as marking secret codes on the outside of the envelope so that the receiver could read the message and then decline to pay."),
 ("", "A teacher and reformer named Rowland Hill proposed a simple solution: a low, fixed price for any letter within the country, paid in advance by the sender. To show that the fee had been paid, he suggested a small printed label that could be stuck on the envelope. In 1840, the world's first adhesive postage stamp, the Penny Black, was introduced. It cost one penny and showed the head of Queen Victoria. The number of letters sent in Britain more than doubled within a year."),
 ("", "Other countries soon followed. In the United States, the Pony Express of 1860 and 1861 famously carried mail on horseback across the West in about ten days, but it lasted only about eighteen months before the telegraph made it unnecessary. Later, railways, ships and, from the early twentieth century, aircraft carried mail ever faster."),
 ("", "As the volume of mail grew, sorting it became a major challenge. In 1963, the United States introduced ZIP codes, five-digit numbers that identified delivery areas and made it possible to sort mail by machine. Many other countries introduced similar postcode systems."),
 ("", "Today, the number of letters sent has fallen sharply because of email and messaging, but postal services have found new work: delivering the parcels ordered online, which have increased enormously in recent years."),
], [
 group(TFNG, [
  tf("Messengers in ancient Persia could change horses at relay stations.", "TRUE", "'Relay stations, where messengers could change horses.'", "প্রাচীন পারস্যে বার্তাবাহক রিলে স্টেশনে ঘোড়া বদলাতে পারত: সত্য।"),
  tf("In early nineteenth-century Britain, the sender usually paid for a letter.", "FALSE", "'The charge was usually paid by the person who received it.'", "উনিশ শতকের শুরুতে প্রেরক সাধারণত খরচ দিত: মিথ্যা।"),
  tf("Rowland Hill worked for the post office before proposing his reform.", "NOT GIVEN", "He is described as 'a teacher and reformer'; any post office job is not mentioned.", "রোল্যান্ড হিল আগে ডাক বিভাগে কাজ করতেন কিনা: উল্লেখ নেই।"),
  tf("The Penny Black showed Queen Victoria.", "TRUE", "'Showed the head of Queen Victoria.'", "পেনি ব্ল্যাকে রানি ভিক্টোরিয়ার ছবি ছিল: সত্য।"),
  tf("The Pony Express operated for many years.", "FALSE", "'It lasted only about eighteen months.'", "পনি এক্সপ্রেস বহু বছর চলেছিল: মিথ্যা।"),
  tf("The number of parcels delivered has fallen in recent years.", "FALSE", "Parcels 'have increased enormously in recent years'.", "সাম্প্রতিক বছরে পার্সেল কমেছে: মিথ্যা।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why did some people mark codes on envelopes?", ["to make letters arrive faster", "to read the message without paying for the letter", "to show the letter was paid for", "to identify the sender's town"], "B", "'So that the receiver could read the message and then decline to pay.'", "টাকা না দিয়ে বার্তা পড়তে কোড লেখা হত।"),
  mcq("What was the main feature of Hill's proposal?", ["prices based on distance", "a low, fixed price paid by the sender", "free letters for teachers", "faster horses"], "B", "'A low, fixed price for any letter within the country, paid in advance by the sender.'", "প্রেরকের আগাম দেওয়া কম ও নির্দিষ্ট দাম।"),
  mcq("What made the Pony Express unnecessary?", ["the railway", "the telegraph", "airmail", "ZIP codes"], "B", "'Before the telegraph made it unnecessary.'", "টেলিগ্রাফের কারণে পনি এক্সপ্রেস অপ্রয়োজনীয় হয়।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("The Penny Black was introduced in ___.", "1840", "'In 1840, the world's first adhesive postage stamp, the Penny Black, was introduced.'", "পেনি ব্ল্যাক চালু হয় ১৮৪০ সালে।"),
  gap("Within a year, the number of letters more than ___.", "doubled", "'More than doubled within a year.'", "এক বছরে চিঠির সংখ্যা দ্বিগুণের বেশি হয়।"),
  gap("ZIP codes have five ___.", "digits", "'Five-digit numbers.'", "জিপ কোডে পাঁচটি অঙ্ক।"),
  gap("ZIP codes allowed mail to be sorted by ___.", "machine", "'Made it possible to sort mail by machine.'", "জিপ কোডে যন্ত্র দিয়ে চিঠি বাছাই সম্ভব হয়।"),
 ]),
]),
]
