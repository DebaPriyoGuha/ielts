from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Summer Courses at Northgate Community Center", [
 ("A", "<b>Beginners' Pottery.</b> Learn to make bowls and cups on the potter's wheel. All clay and tools provided. Six Tuesday evenings, 7 to 9 pm. £90. Please wear old clothes, as it gets messy!"),
 ("B", "<b>Family Cycling Skills.</b> Saturday mornings for parents and children aged 8 and over. Bring your own bike and helmet; we check that every bike is safe before we start. Free, but places are limited, so book early."),
 ("C", "<b>Digital Photography.</b> Get more from your camera or phone. Four Thursday afternoons, 2 to 4 pm. £60. Each week ends with a short walk to practice outdoors. Suitable for complete beginners."),
 ("D", "<b>Cooking on a Budget.</b> Healthy meals for under £2 a portion. Three Monday evenings. £45, which includes all ingredients. Take home what you cook each week."),
 ("E", "<b>Conversational Spanish.</b> For people who already know some basic Spanish and want to speak more confidently. Ten Wednesday evenings. £120. A short test before the course places you in the right group."),
], [
 group("Look at the five course descriptions, A to E. For which course are the following statements true? You may use any letter more than once.", [
  m("Participants need to bring their own equipment.", "B", "'Bring your own bike and helmet.' In A, tools are provided.", "অংশগ্রহণকারীদের নিজেদের সরঞ্জাম আনতে হবে: সাইকেল কোর্স (B)।"),
  m("It costs nothing to take part.", "B", "'Free, but places are limited.'", "বিনামূল্যে অংশগ্রহণ: B।"),
  m("Participants can take food home.", "D", "'Take home what you cook each week.'", "অংশগ্রহণকারীরা খাবার বাড়ি নিতে পারেন: D।"),
  m("It is not suitable for complete beginners.", "E", "'For people who already know some basic Spanish.'", "সম্পূর্ণ নতুনদের জন্য নয়: স্প্যানিশ (E)।"),
  m("It includes some activity outside.", "C", "'Each week ends with a short walk to practice outdoors.'", "বাইরে কিছু কার্যক্রম আছে: ফটোগ্রাফি (C)।"),
  m("It takes place during the day on a weekday.", "C", "'Four Thursday afternoons, 2 to 4 pm.' B is on Saturdays.", "সপ্তাহের কোনো কর্মদিবসে দিনের বেলা: C।"),
  m("Participants are advised about what to wear.", "A", "'Please wear old clothes, as it gets messy!'", "কী পরতে হবে তার পরামর্শ: মৃৎশিল্প (A)।"),
 ], options=[("A", "Beginners' Pottery"), ("B", "Family Cycling Skills"), ("C", "Digital Photography"), ("D", "Cooking on a Budget"), ("E", "Conversational Spanish")]),
]),
rpart("Section 1 (continued): Westfield Library Is Moving", [
 ("", "Westfield Library will close on 30 June for six months while the building is repaired and modernized. From 7 July, a temporary library will open in the former bank on Market Street, just two minutes' walk from the current building."),
 ("", "The temporary library will be smaller, so only a selection of books will be available on the shelves. However, you can still request any book from our full collection online, and it will be ready for you to collect within three working days."),
 ("", "Public computers will be available at the temporary site, but there will be four instead of the usual twelve, so we recommend booking in advance. The children's story time will continue every Saturday, but it will move to the community hall next door because of the lack of space."),
 ("", "Please note that you will not be able to return books at the main building after 30 June. Any books you have borrowed can be returned at the temporary library or at any other library in the city. No late fees will be charged during the move, until the end of July."),
 ("", "When the main library reopens, it will have a new café, a quiet study room and longer opening hours on weekdays."),
], [
 group(TFNG, [
  tf("The library will be closed for half a year.", "TRUE", "'Westfield Library will close on 30 June for six months.'", "লাইব্রেরি ছয় মাস বন্ধ থাকবে: সত্য।"),
  tf("The temporary library is in a building that used to be a bank.", "TRUE", "'In the former bank on Market Street.'", "অস্থায়ী লাইব্রেরি একটি পুরোনো ব্যাংক ভবনে: সত্য।"),
  tf("All of the library's books will be on the shelves at the temporary site.", "FALSE", "'Only a selection of books will be available on the shelves.'", "অস্থায়ী জায়গায় সব বই তাকে থাকবে: মিথ্যা।"),
  tf("Requested books can be delivered to people's homes.", "NOT GIVEN", "Books will be ready 'to collect'; home delivery is not mentioned.", "অনুরোধ করা বই বাড়িতে পৌঁছে দেওয়া হবে কিনা: উল্লেখ নেই।"),
  tf("Children's story time will take place in the temporary library.", "FALSE", "'It will move to the community hall next door.'", "শিশুদের গল্পের সময় অস্থায়ী লাইব্রেরিতে হবে: মিথ্যা, পাশের কমিউনিটি হলে।"),
  tf("Borrowed books can be returned at other libraries in the city.", "TRUE", "'Can be returned at the temporary library or at any other library in the city.'", "ধার করা বই শহরের অন্য লাইব্রেরিতেও ফেরত দেওয়া যাবে: সত্য।"),
  tf("Late fees will not be charged at any time in the future.", "FALSE", "No late fees only 'during the move, until the end of July.'", "ভবিষ্যতে কখনোই জরিমানা নেওয়া হবে না: মিথ্যা, শুধু জুলাইয়ের শেষ পর্যন্ত।"),
 ]),
]),
rpart("Section 2: Starting Work at Brightway Logistics", [
 ("", "<b>Annual leave.</b> Full-time staff are entitled to 25 days of paid holiday each year, plus public holidays. Part-time staff receive the same amount in proportion to the hours they work. Holiday requests must be made through the online staff portal at least two weeks in advance and approved by your line manager. During the busy period before the end of the year, from 1 November to 31 December, holiday is only granted in exceptional circumstances."),
 ("", "Up to five unused days may be carried over to the following year, but they must be taken by the end of March, or they will be lost. Staff who have worked for the company for more than five years receive two additional days of leave."),
 ("", "<b>Sickness absence.</b> If you are unable to come to work because of illness, you must phone your line manager before the start of your shift, or no later than one hour after it begins. A text message or email is not acceptable unless you cannot speak. For absences of up to seven calendar days, you will need to complete a self-certification form on your return. For longer absences, a doctor's note is required."),
 ("", "<b>Safe lifting.</b> Many jobs in our warehouse involve moving heavy items. Before lifting, always check the weight of the load and whether you need help or equipment such as a trolley. Plan your route and make sure it is clear. When lifting, keep your feet apart and bend your knees, not your back. Hold the load close to your body and avoid twisting; turn by moving your feet instead. Never lift anything above shoulder height without a step or platform."),
 ("", "Any injury, however minor, must be recorded in the accident book kept in the supervisors' office. If you have a back problem or any other condition that affects lifting, please tell the health and safety officer, who will arrange a personal assessment."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Holiday requests are made through the online ___.", ["staff portal", "portal"], "'Through the online staff portal.'", "ছুটির আবেদন অনলাইন স্টাফ পোর্টালে করতে হয়।"),
  gap("Holiday must be requested at least ___ in advance.", ["two weeks", "2 weeks"], "'At least two weeks in advance.'", "কমপক্ষে দুই সপ্তাহ আগে ছুটির আবেদন করতে হবে।"),
  gap("Unused days carried over must be taken by the end of ___.", "March", "'They must be taken by the end of March.'", "অব্যবহৃত ছুটি মার্চের শেষের মধ্যে নিতে হবে।"),
  gap("Staff with over five years' service get ___ extra days.", ["two", "2"], "'Two additional days of leave.'", "পাঁচ বছরের বেশি কর্মীরা দুই দিন অতিরিক্ত ছুটি পান।"),
  gap("Sick staff should normally contact their manager by ___.", ["phone", "telephone"], "'You must phone your line manager.' Text or email only if you cannot speak.", "অসুস্থ হলে সাধারণত ফোনে ম্যানেজারকে জানাতে হবে।"),
  gap("Absences of more than seven days need a ___.", "doctor's note", "'For longer absences, a doctor's note is required.'", "সাত দিনের বেশি অনুপস্থিতিতে ডাক্তারের চিঠি লাগে।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Before lifting: check the weight; decide if you need help or a ___", "trolley", "'Equipment such as a trolley.'", "তোলার আগে: ওজন দেখুন, সাহায্য বা ট্রলি লাগবে কিনা।"),
  gap("Plan your ___ and make sure it is clear", "route", "'Plan your route and make sure it is clear.'", "পথ পরিকল্পনা করুন ও পরিষ্কার রাখুন।"),
  gap("Bend your ___, not your back", "knees", "'Bend your knees, not your back.'", "পিঠ নয়, হাঁটু ভাঁজ করুন।"),
  gap("Do not twist: turn by moving your ___", "feet", "'Turn by moving your feet instead.'", "মোচড় দেবেন না, পা নাড়িয়ে ঘুরুন।"),
  gap("Use a step to lift anything above ___ height", "shoulder", "'Never lift anything above shoulder height without a step.'", "কাঁধের উচ্চতার উপরে তুলতে ধাপ ব্যবহার করুন।"),
  gap("Record every injury in the accident ___", "book", "'Must be recorded in the accident book.'", "প্রতিটি আঘাত দুর্ঘটনা খাতায় লিখতে হবে।"),
  gap("People with back problems can have a personal ___", "assessment", "'Will arrange a personal assessment.'", "পিঠের সমস্যা থাকলে ব্যক্তিগত মূল্যায়ন করা হবে।"),
 ]),
]),
rpart("Section 3: The Return of the Tram", [
 ("A", "In the early twentieth century, almost every large city in Europe and North America had a network of trams, electric vehicles running on rails in the street. In the decades after the Second World War, most of them disappeared. Buses were cheaper and more flexible, and city planners wanted to give more space to the growing number of private cars. In Britain, by the early 1960s, only one traditional tram line remained, in the seaside town of Blackpool."),
 ("B", "Since the 1980s, however, trams have made a remarkable comeback. France has built new systems in more than twenty cities, and Spain, Germany and many other countries have followed. In Britain, cities such as Manchester, Nottingham and Edinburgh now have modern tram networks. Usually called 'light rail', these systems use quiet, low-floor vehicles that are easy to board with a pushchair or wheelchair."),
 ("C", "Why the change of heart? One reason is congestion. Cities realized that they could not keep building roads for more cars, and that public transport needed to carry more people in the same space. A single tram can carry two hundred passengers or more, several times as many as a standard bus. Trams are also powered by electricity, so they produce no exhaust fumes in the street, an important advantage as concern about air quality grows."),
 ("D", "There is also a psychological factor. Transport researchers have found that many people who would not take a bus are willing to take a tram. Because the rails are permanent, people trust that the service will still be there in future, and businesses are more willing to invest along the route. Property prices near new tram stops often rise as a result."),
 ("E", "Trams are not cheap, though. Building a new line can cost tens of millions of pounds per kilometer, mainly because pipes and cables under the street have to be moved first. Construction can disrupt shops along the route for months or even years, and some projects have gone far over budget. Edinburgh's tram line opened several years late and cost much more than planned, which caused public anger."),
 ("F", "Supporters argue that, despite these problems, trams are a sound long-term investment. Vehicles last thirty years or more, and the cost per passenger falls as numbers grow. Many cities now combine trams with other measures, such as restrictions on cars in the center and safe routes for cycling, to create a transport system in which the private car is no longer the only practical choice."),
], [
 group("The text has six paragraphs, A to F. Choose the correct heading for each paragraph from the list of headings below.", [
  m("Paragraph A", "iii", "It explains how and why trams disappeared after the war.", "অনুচ্ছেদ A: ট্রামের পতন।"),
  m("Paragraph B", "vii", "New systems built in many countries since the 1980s.", "অনুচ্ছেদ B: ট্রামের প্রত্যাবর্তন।"),
  m("Paragraph C", "i", "Practical reasons: capacity and clean air.", "অনুচ্ছেদ C: যানজট ও পরিবেশগত কারণ।"),
  m("Paragraph D", "v", "Why people and businesses trust trams more than buses.", "অনুচ্ছেদ D: মানুষের আস্থা ও বিনিয়োগ।"),
  m("Paragraph E", "viii", "High costs and disruption during construction.", "অনুচ্ছেদ E: খরচ ও নির্মাণের ভোগান্তি।"),
  m("Paragraph F", "ii", "A long-term view combined with other policies.", "অনুচ্ছেদ F: দীর্ঘমেয়াদি বিনিয়োগ।"),
 ], options=[("i", "Moving more people with less pollution"), ("ii", "Worth it in the long run"), ("iii", "A decline after the war"), ("iv", "The history of the bus"),
             ("v", "The power of permanence"), ("vi", "A tourist attraction"), ("vii", "An unexpected revival"), ("viii", "The price of building")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why did most cities remove their trams after the Second World War?", ["Trams were too dangerous.", "Buses were cheaper and planners wanted more space for cars.", "Electricity was too expensive.", "Passengers stopped using them."], "B", "'Buses were cheaper and more flexible, and city planners wanted to give more space to... private cars.'", "যুদ্ধের পর ট্রাম সরানোর কারণ: বাস সস্তা ও গাড়ির জন্য জায়গা।"),
  mcq("What advantage of modern trams is mentioned in paragraph B?", ["They are faster than trains.", "They are easy to board with a wheelchair.", "They are free to use.", "They run all night."], "B", "'Low-floor vehicles that are easy to board with a pushchair or wheelchair.'", "আধুনিক ট্রামে হুইলচেয়ার নিয়ে সহজে ওঠা যায়।"),
  mcq("Why are building costs so high?", ["Vehicles are imported.", "Underground pipes and cables must be moved.", "Land must be bought.", "Workers are highly paid."], "B", "'Mainly because pipes and cables under the street have to be moved first.'", "নির্মাণ খরচ বেশি, কারণ রাস্তার নিচের পাইপ ও তার সরাতে হয়।"),
 ]),
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("By the early 1960s, Britain's only traditional tram line was in ___.", "Blackpool", "'Only one traditional tram line remained, in the seaside town of Blackpool.'", "1960-এর দশকের শুরুতে ব্রিটেনের একমাত্র ট্রাম লাইন ব্ল্যাকপুলে।"),
  gap("A tram can carry ___ passengers or more.", ["200", "two hundred"], "'A single tram can carry two hundred passengers or more.'", "একটি ট্রাম 200 বা তার বেশি যাত্রী বহন করতে পারে।"),
  gap("Near new tram stops, ___ often rise.", ["property prices", "prices"], "'Property prices near new tram stops often rise.'", "নতুন ট্রাম স্টপের কাছে সম্পত্তির দাম বাড়ে।"),
  gap("Tram vehicles can last ___ years or more.", ["30", "thirty"], "'Vehicles last thirty years or more.'", "ট্রাম গাড়ি 30 বছর বা তার বেশি টেকে।"),
 ]),
]),
]
