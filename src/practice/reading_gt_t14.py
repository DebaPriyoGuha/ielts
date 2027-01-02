from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Evening Activities at Lakeside Holiday Park", [
 ("A", "<b>Quiz Night.</b> Every Monday in the Clubhouse, 8 pm. Teams of up to six. Free to enter, with a prize for the winning team. Children welcome until 9 pm, when the second half begins."),
 ("B", "<b>Sunset Canoe Trip.</b> Tuesdays and Thursdays, 7 pm. A guided paddle around the lake, lasting 90 minutes. $15 per person, including all equipment. Participants must be able to swim. Book at Reception by noon on the day."),
 ("C", "<b>Family Cinema.</b> Wednesdays and Saturdays, 6.30 pm, in the Games Hall. A different family film each week. Free, but seats are limited, so collect a ticket from Reception in the morning."),
 ("D", "<b>Stargazing Walk.</b> Fridays, 9.30 pm, weather permitting. A local astronomer leads a walk to the hill behind the park and shows you planets and stars through a telescope. $8 for adults, children free. Bring a torch and warm clothing."),
 ("E", "<b>Live Music.</b> Saturdays, 8.30 pm to 11 pm, on the Lakeside Terrace. Local bands playing a mix of styles. Over-18s only after 9 pm. Food and drinks available from the terrace bar."),
], [
 group("Look at the five activities, A to E. For which activity are the following statements true? You may use any letter more than once.", [
  m("It may be canceled if the weather is bad.", "D", "'Weather permitting.'", "খারাপ আবহাওয়ায় বাতিল হতে পারে: D।"),
  m("Children do not have to pay.", "D", "'$8 for adults, children free.'", "শিশুদের টাকা লাগে না: D।"),
  m("Participants need a particular skill.", "B", "'Participants must be able to swim.'", "নির্দিষ্ট দক্ষতা লাগে: B।"),
  m("It is free, but you need to get a ticket in advance.", "C", "'Free, but seats are limited, so collect a ticket from Reception.'", "বিনামূল্যে, তবে আগে টিকিট নিতে হয়: C।"),
  m("Participants should bring their own light.", "D", "'Bring a torch.'", "নিজের টর্চ আনতে হবে: D।"),
  m("There is a reward for doing well.", "A", "'A prize for the winning team.'", "ভালো করলে পুরস্কার: A।"),
  m("It must be booked on the day it takes place.", "B", "'Book at Reception by noon on the day.'", "যেদিন অনুষ্ঠান সেদিনই বুক করতে হয়: B।"),
 ], options=[("A", "Quiz Night"), ("B", "Sunset Canoe Trip"), ("C", "Family Cinema"), ("D", "Stargazing Walk"), ("E", "Live Music")]),
]),
rpart("Section 1 (continued): Reporting a Problem in Your Street", [
 ("", "You can report problems such as potholes, broken streetlights, fly-tipping and graffiti to the council using our online form or the Report It app. Please give the exact location, if possible by dropping a pin on the map, and add a photograph if it is safe to take one."),
 ("", "You will receive a reference number by email as soon as your report is submitted. You can use this number to track the progress of your report online. Please do not submit a second report about the same problem, as this slows down our response."),
 ("", "Our response times depend on the type of problem. Dangerous potholes, defined as holes deeper than 40 millimeters on a main road, will be made safe within 24 hours. Other potholes will be inspected within ten working days. Broken streetlights are usually repaired within seven days, although faults with underground cables may take longer because the electricity company must carry out the work."),
 ("", "Offensive graffiti will be removed within two working days. Other graffiti on public property is removed within four weeks. Graffiti on private property is the owner's responsibility, but the council can remove it for a fee."),
 ("", "To report an emergency, such as a fallen tree blocking a road, please telephone us rather than using the online form. Our emergency line is open 24 hours a day."),
], [
 group(TFNG, [
  tf("Reports must always include a photograph.", "FALSE", "Add a photograph 'if it is safe to take one', so it is not always required.", "রিপোর্টে সবসময় ছবি দিতে হবে: মিথ্যা।"),
  tf("Reporting the same problem twice helps the council respond faster.", "FALSE", "'Please do not submit a second report... as this slows down our response.'", "একই সমস্যা দুবার জানালে দ্রুত কাজ হয়: মিথ্যা।"),
  tf("All potholes are repaired within 24 hours.", "FALSE", "Only dangerous potholes are made safe within 24 hours. Others are 'inspected within ten working days'.", "সব গর্ত ২৪ ঘণ্টার মধ্যে মেরামত হয়: মিথ্যা।"),
  tf("Some streetlight repairs are carried out by another organization.", "TRUE", "'The electricity company must carry out the work' for cable faults.", "কিছু মেরামত অন্য প্রতিষ্ঠান করে: সত্য।"),
  tf("Offensive graffiti is removed more quickly than other graffiti.", "TRUE", "Offensive graffiti within two working days. Other graffiti within four weeks.", "আপত্তিকর দেয়ালচিত্র দ্রুত মোছা হয়: সত্য।"),
  tf("The council removes graffiti from private property free of charge.", "FALSE", "'The council can remove it for a fee.'", "ব্যক্তিগত সম্পত্তির দেয়ালচিত্র বিনামূল্যে মোছা হয়: মিথ্যা।"),
  tf("Most reports are made using the app rather than the online form.", "NOT GIVEN", "The text does not say which method is used more.", "বেশিরভাগ রিপোর্ট অ্যাপে হয় কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Our Mentoring Scheme for New Employees", [
 ("", "Every new employee is offered a mentor for their first six months with the company. Your mentor will be an experienced colleague from a different department, so that you can talk openly about any concerns and learn how other parts of the organization work."),
 ("", "Mentors are volunteers who have completed a one-day training course. They are not responsible for assessing your performance. That remains the role of your line manager. Anything you discuss with your mentor is confidential, unless it involves a risk to someone's safety."),
 ("", "We recommend that you meet your mentor for about an hour every two weeks. Meetings can take place in person or online, and it is up to you and your mentor to agree a convenient time. Many people find it helpful to prepare a short list of topics before each meeting."),
 ("", "If you feel that the relationship is not working, contact the Learning and Development team, who will arrange a different mentor without asking for a reason. At the end of the six months, you will be invited to give feedback on the scheme, and many employees go on to become mentors themselves."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("New employees have a mentor for their first ___.", ["six months", "6 months"], "'Offered a mentor for their first six months.'", "প্রথম ছয় মাস মেন্টর থাকে।"),
  gap("Mentors work in a ___ from their mentees.", "different department", "'An experienced colleague from a different department.'", "মেন্টর ভিন্ন বিভাগের হন।"),
  gap("Mentors must first complete a ___ training course.", ["one-day", "1-day"], "'Have completed a one-day training course.'", "মেন্টরদের এক দিনের প্রশিক্ষণ নিতে হয়।"),
  gap("Performance is assessed by the ___.", "line manager", "'That remains the role of your line manager.'", "কাজের মূল্যায়ন করেন লাইন ম্যানেজার।"),
  gap("Meetings are recommended every ___.", ["two weeks", "2 weeks"], "'About an hour every two weeks.'", "প্রতি দুই সপ্তাহে মিটিং।"),
  gap("To change mentor, contact the Learning and ___ team.", "Development", "'Contact the Learning and Development team.'", "মেন্টর বদলাতে লার্নিং অ্যান্ড ডেভেলপমেন্ট টিম।"),
 ]),
]),
rpart("Section 2 (continued): Booking a Video Conference Room", [
 ("", "The company has four video conference rooms on the third floor. Rooms A and B seat up to six people, Room C seats twelve, and Room D, the largest, seats twenty and has two screens."),
 ("", "Rooms must be booked through the online calendar. Bookings can be made up to one month in advance, and the maximum booking is three hours. If you need a room for longer, for example for a training day, contact the facilities manager."),
 ("", "Please arrive ten minutes early to check that the equipment is working. Instructions are displayed beside each screen. If you have a technical problem, call the IT help desk on extension 4400."),
 ("", "If your meeting is canceled, please delete your booking so that others can use the room. Rooms that remain empty for 15 minutes after the start of a booking will automatically become available to others."),
 ("", "Food is not allowed in the rooms, but you may bring drinks with lids. Please leave the room tidy and switch off the screens when you leave."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Location of the rooms: the ___ floor", "third", "'Four video conference rooms on the third floor.'", "রুমগুলো তৃতীয় তলায়।"),
  gap("Room D can hold ___ people", ["twenty", "20"], "'Room D, the largest, seats twenty.'", "রুম ডি-তে ২০ জন বসতে পারে।"),
  gap("Maximum booking length: ___ hours", ["three", "3"], "'The maximum booking is three hours.'", "সর্বোচ্চ তিন ঘণ্টা বুকিং।"),
  gap("Longer bookings: contact the facilities ___", "manager", "'Contact the facilities manager.'", "দীর্ঘ বুকিংয়ে ফ্যাসিলিটিজ ম্যানেজার।"),
  gap("IT help desk: extension ___", "4400", "'Call the IT help desk on extension 4400.'", "আইটি হেল্প ডেস্ক এক্সটেনশন ৪৪০০।"),
  gap("Unused rooms are released after ___ minutes", ["15", "fifteen"], "'Rooms that remain empty for 15 minutes.'", "১৫ মিনিট খালি থাকলে রুম ছেড়ে দেওয়া হয়।"),
  gap("Drinks are allowed only with ___", "lids", "'You may bring drinks with lids.'", "ঢাকনাসহ পানীয় আনা যায়।"),
 ]),
]),
rpart("Section 3: Along the Silk Roads", [
 ("", "The name 'Silk Road' suggests a single highway along which camels carried bales of silk from China to Europe. The reality was very different. The term itself was invented only in 1877, by a German geographer, Ferdinand von Richthofen, long after the trade it describes had declined. Historians today prefer to speak of the Silk Roads, in the plural, meaning a vast and shifting network of routes across deserts, mountains and seas, linking East Asia with Central Asia, India, the Middle East, Africa and Europe for well over a thousand years."),
 ("", "The network's origins are usually traced to the second century BCE, when the Han dynasty ruled China. In about 138 BCE, the emperor sent an official named Zhang Qian westward to seek allies against a nomadic people who threatened China's northern borders. Zhang was captured and held for about ten years before escaping and continuing his journey. He failed to secure an alliance, but he returned with detailed reports of kingdoms in Central Asia, including one that bred exceptionally strong and fast horses. The Chinese court was eager to obtain these horses for its army, and regular contact and trade with the west developed in the following decades."),
 ("", "Very few merchants traveled the whole length of the routes. Instead, goods passed from one trader to another, often changing hands many times, much as they did in the earlier trade in spices. Caravans of camels, which could carry heavy loads and survive for long periods without water, crossed the deserts of Central Asia, stopping at oasis towns and at roadside inns called caravanserais, where travelers and their animals could rest in safety. Cities such as Samarkand grew rich as trading centers, and their markets brought together merchants speaking many different languages."),
 ("", "Silk was the most famous export, and for centuries China guarded the secret of its production. Silk is made from the cocoons of the silkworm, a caterpillar that feeds on the leaves of the mulberry tree, and the techniques of raising the worms and unwinding the fine threads were closely protected. According to a well-known account, the secret finally reached the Byzantine Empire in the sixth century CE, when monks smuggled silkworm eggs out of Asia hidden inside hollow walking sticks. Whatever the truth of the story, silk production was established in the Mediterranean world around that time."),
 ("", "Silk was only one of many goods. China also exported tea, porcelain and lacquer, while caravans traveling east carried horses, glassware, gold, silver, wool and spices. Just as important as the goods were the ideas and technologies that moved along the routes. Paper-making, invented in China, gradually spread westwards to the Islamic world and eventually to Europe. Buddhism traveled from India into Central Asia and China, and the caves at Dunhuang, a town at the edge of the desert in western China, contain hundreds of Buddhist paintings and sculptures created over many centuries. Later, Islam and Christianity also spread along the routes."),
 ("", "Not everything that traveled was welcome. Diseases moved with traders and soldiers, and many historians believe that the plague known as the Black Death, which killed a large proportion of Europe's population in the fourteenth century, spread westwards along trade routes from Central Asia. Travel itself was dangerous, with bandits, extreme temperatures and political conflicts all threatening caravans."),
 ("", "The importance of the overland routes declined from the fifteenth century onwards, as European sailors opened sea routes around Africa to Asia, and ships became a cheaper and faster way to transport goods in large quantities. Yet the idea of the Silk Roads remains powerful. In 2014, a network of sites along one section of the routes, stretching from central China into Central Asia, was added to the UNESCO World Heritage List, and the name continues to be used as a symbol of connection between East and West."),
], [
 group(TFNG, [
  tf("The term 'Silk Road' was used by the merchants who traveled the routes.", "FALSE", "'The term itself was invented only in 1877... long after the trade it describes had declined.'", "বণিকরাই 'সিল্ক রোড' নাম ব্যবহার করত: মিথ্যা।"),
  tf("Zhang Qian was held prisoner during his journey.", "TRUE", "'Zhang was captured and held for about ten years before escaping.'", "ঝাং ছিয়ান যাত্রাপথে বন্দি ছিলেন: সত্য।"),
  tf("Zhang Qian succeeded in forming an alliance in the west.", "FALSE", "'He failed to secure an alliance.'", "ঝাং ছিয়ান পশ্চিমে মিত্রতা গড়তে সফল হন: মিথ্যা।"),
  tf("Most merchants traveled from China all the way to Europe.", "FALSE", "'Very few merchants traveled the whole length of the routes.'", "বেশিরভাগ বণিক চীন থেকে ইউরোপ পর্যন্ত যেত: মিথ্যা।"),
  tf("The story of the monks and the walking sticks has been proved true.", "NOT GIVEN", "The writer says 'whatever the truth of the story', so it is neither confirmed nor denied.", "সন্ন্যাসীদের গল্প প্রমাণিত সত্য কিনা: উল্লেখ নেই।"),
  tf("Silk production began in the Mediterranean region around the sixth century.", "TRUE", "'Silk production was established in the Mediterranean world around that time.'", "ষষ্ঠ শতকের দিকে ভূমধ্যসাগরীয় অঞ্চলে রেশম উৎপাদন শুরু হয়: সত্য।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why did the Chinese court want contact with a Central Asian kingdom?", ["to buy silk", "to obtain its horses", "to learn about Buddhism", "to find a sea route"], "B", "'The Chinese court was eager to obtain these horses for its army.'", "চীনের দরবার ঘোড়া পেতে চেয়েছিল।"),
  mcq("What were caravanserais?", ["markets in large cities", "inns where travelers could rest", "groups of camels", "guards who protected traders"], "B", "'Roadside inns called caravanserais, where travelers and their animals could rest in safety.'", "ক্যারাভানসরাই ছিল পথের সরাইখানা।"),
  mcq("Why did the overland routes become less important?", ["Silk became less popular.", "Sea transport became cheaper and faster.", "The Black Death closed them.", "China stopped exporting goods."], "B", "'Ships became a cheaper and faster way to transport goods.'", "সমুদ্রপথ সস্তা ও দ্রুত হয়।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Silkworms feed on the leaves of the ___ tree.", "mulberry", "'Feeds on the leaves of the mulberry tree.'", "রেশমপোকা তুঁত গাছের পাতা খায়।"),
  gap("China also exported tea, porcelain and ___.", "lacquer", "'China also exported tea, porcelain and lacquer.'", "চীন চা, চীনামাটি ও লাক্ষাও রপ্তানি করত।"),
  gap("The caves at ___ contain many Buddhist paintings.", "Dunhuang", "'The caves at Dunhuang... contain hundreds of Buddhist paintings.'", "দুনহুয়াংয়ের গুহায় বৌদ্ধ চিত্রকর্ম।"),
  gap("Part of the routes was added to the World Heritage List in ___.", "2014", "'In 2014, a network of sites... was added to the UNESCO World Heritage List.'", "২০১৪ সালে বিশ্ব ঐতিহ্যের তালিকায় যুক্ত হয়।"),
 ]),
]),
]
