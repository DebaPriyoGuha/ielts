from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Holiday Cottages in the Lake District", [
 ("A", "<b>Willow Barn.</b> Sleeps 6. Converted farm building with a wood-burning stove. Ten minutes' walk to the village shop and pub. Dogs welcome (maximum two). Short breaks available outside school holidays."),
 ("B", "<b>Lakeside Lodge.</b> Sleeps 4. Modern lodge right on the shore, with its own small boat for guests to use. Not suitable for children under 8, as there is no fence by the water."),
 ("C", "<b>Rose Cottage.</b> Sleeps 2. Romantic stone cottage with a hot tub in the garden. Complimentary welcome basket of local food. No pets. Minimum stay one week."),
 ("D", "<b>The Old School House.</b> Sleeps 10. Ideal for large families or groups of friends. Games room with table tennis. Large garden and parking for four cars. Bed linen and towels included."),
 ("E", "<b>Fell View Apartment.</b> Sleeps 4. Ground-floor apartment with step-free access throughout and a wet room, suitable for wheelchair users. Close to the bus stop for walks without a car."),
], [
 group("Look at the five holiday cottages, A to E. For which cottage are the following statements true? You may use any letter more than once.", [
  m("Guests can go out on the water.", "B", "'Its own small boat for guests to use.'", "অতিথিরা পানিতে নৌকা নিয়ে যেতে পারেন: B।"),
  m("It is suitable for someone who uses a wheelchair.", "E", "'Step-free access throughout... suitable for wheelchair users.'", "হুইলচেয়ার ব্যবহারকারীর উপযোগী: E।"),
  m("Guests receive free food on arrival.", "C", "'Complimentary welcome basket of local food.'", "পৌঁছালে বিনামূল্যে খাবার: C।"),
  m("It is not recommended for young children.", "B", "'Not suitable for children under 8.'", "ছোট শিশুদের জন্য উপযুক্ত নয়: B।"),
  m("Guests do not need to bring sheets.", "D", "'Bed linen and towels included.'", "বিছানার চাদর আনতে হয় না: D।"),
  m("Guests can bring their dog.", "A", "'Dogs welcome (maximum two).'", "কুকুর আনা যায়: A।"),
  m("You cannot book it for just a weekend.", "C", "'Minimum stay one week.'", "শুধু সপ্তাহান্তের জন্য বুক করা যায় না: C।"),
 ], options=[("A", "Willow Barn"), ("B", "Lakeside Lodge"), ("C", "Rose Cottage"), ("D", "The Old School House"), ("E", "Fell View Apartment")]),
]),
rpart("Section 1 (continued): Grand Harbor Hotel: Guest Information", [
 ("", "Check-in is from 3 pm and check-out is by 11 am. Late check-out until 2 pm can be arranged at reception for a charge of $25, subject to availability."),
 ("", "Breakfast is served in the Harbor Restaurant from 6.30 to 10 am on weekdays and until 11 am at weekends. Room service is available 24 hours a day."),
 ("", "Free Wi-Fi is available in all rooms and public areas. Guests can use the fitness room on the top floor at any time with their room key."),
 ("", "Each room has a safe for valuables. The hotel cannot accept responsibility for items left elsewhere in the room."),
 ("", "Parking is available in the underground car park at $18 per night. Electric vehicle charging points are available; please ask at reception for a charging card."),
 ("", "This is a non-smoking hotel. Guests who smoke in their rooms will be charged a cleaning fee of $200."),
], [
 group(TFNG, [
  tf("Guests can always stay in their room until 2 pm if they pay.", "FALSE", "Late check-out is 'subject to availability'.", "টাকা দিলে সবসময় দুপুর ২টা পর্যন্ত থাকা যায়: মিথ্যা।"),
  tf("Breakfast finishes later on Saturdays than on Mondays.", "TRUE", "Weekdays until 10 am; weekends until 11 am.", "শনিবার নাশতা সোমবারের চেয়ে দেরিতে শেষ হয়: সত্য।"),
  tf("Guests must pay to use the Wi-Fi in their rooms.", "FALSE", "'Free Wi-Fi is available in all rooms.'", "রুমে ওয়াই-ফাই ব্যবহারে টাকা লাগে: মিথ্যা।"),
  tf("The fitness room closes at night.", "FALSE", "Guests can use it 'at any time'.", "ফিটনেস রুম রাতে বন্ধ থাকে: মিথ্যা।"),
  tf("The hotel is responsible for valuables left on a bedside table.", "FALSE", "It 'cannot accept responsibility for items left elsewhere in the room'.", "বিছানার পাশের টেবিলে রাখা মূল্যবান জিনিসের দায় হোটেলের: মিথ্যা।"),
  tf("Electric car charging is free.", "NOT GIVEN", "The cost of charging is not stated.", "ইলেকট্রিক গাড়ি চার্জ বিনামূল্যে কিনা: উল্লেখ নেই।"),
  tf("Smoking in a room results in a $200 charge.", "TRUE", "'Will be charged a cleaning fee of $200.'", "রুমে ধূমপান করলে ২০০ ডলার চার্জ: সত্য।"),
 ]),
]),
rpart("Section 2: Staff Parking Permits", [
 ("", "Parking spaces at our head office are limited, so staff must hold a valid permit to park on site. Permits are allocated according to need, and not everyone who applies will receive one."),
 ("", "Priority is given to staff with a disability, staff who care for a dependent relative, and those whose journey by public transport would take more than 90 minutes each way. Staff who share a car with at least one colleague are also given priority."),
 ("", "Applications must be made using the online form by 31 August each year. You will need your vehicle registration number and, if you are applying on the grounds of disability or caring responsibilities, a supporting letter."),
 ("", "Permits cost $10 a month, which is taken from your salary. They are valid for one year from 1 October and must be displayed clearly behind the windscreen."),
 ("", "Staff without a permit may use the public car park on Bridge Street, about five minutes' walk away, where the company has arranged a discount of 20% for employees."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Permits are given according to ___.", "need", "'Permits are allocated according to need.'", "প্রয়োজন অনুযায়ী পারমিট দেওয়া হয়।"),
  gap("Staff whose public transport journey is over ___ minutes each way get priority.", ["90", "ninety"], "'More than 90 minutes each way.'", "একদিকে ৯০ মিনিটের বেশি যাত্রায় অগ্রাধিকার।"),
  gap("Staff who ___ with a colleague also get priority.", "share a car", "'Staff who share a car with at least one colleague.'", "সহকর্মীর সাথে গাড়ি ভাগ করলে অগ্রাধিকার।"),
  gap("Some applicants must include a ___.", "supporting letter", "'A supporting letter.'", "কিছু আবেদনকারীকে সমর্থনপত্র দিতে হবে।"),
  gap("The monthly cost is taken from staff members' ___.", "salary", "'Taken from your salary.'", "মাসিক খরচ বেতন থেকে কাটা হয়।"),
  gap("Employees get a ___ discount at the Bridge Street car park.", ["20%", "20 percent"], "'A discount of 20% for employees.'", "ব্রিজ স্ট্রিট পার্কিংয়ে কর্মীরা ২০% ছাড় পান।"),
 ]),
]),
rpart("Section 2 (continued): Fire Safety Procedures", [
 ("", "If you discover a fire, raise the alarm immediately by breaking the glass of the nearest fire alarm point. Do not try to fight the fire unless you have been trained and it is safe to do so."),
 ("", "When the alarm sounds, leave the building by the nearest exit. Do not stop to collect personal belongings and never use the lifts."),
 ("", "Go directly to the assembly point in the car park opposite the main entrance. Fire wardens, who wear yellow jackets, will check that everyone has left their area."),
 ("", "Do not go back into the building until a fire warden or the fire service tells you it is safe."),
 ("", "Fire drills are held twice a year without warning. Visitors must be accompanied by the member of staff they are visiting during any evacuation."),
], [
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("To raise the alarm, break the ___ at the alarm point.", "glass", "'By breaking the glass of the nearest fire alarm point.'", "অ্যালার্ম বাজাতে কাচ ভাঙতে হবে।"),
  gap("Only fight a fire if you are ___ and it is safe.", "trained", "'Unless you have been trained.'", "প্রশিক্ষিত হলে ও নিরাপদ হলে আগুন নেভানোর চেষ্টা করুন।"),
  gap("Do not collect personal ___.", "belongings", "'Do not stop to collect personal belongings.'", "ব্যক্তিগত জিনিস নিতে থামবেন না।"),
  gap("Never use the ___.", "lifts", "'Never use the lifts.'", "কখনো লিফট ব্যবহার করবেন না।"),
  gap("The assembly point is in the car park opposite the main ___.", "entrance", "'The car park opposite the main entrance.'", "সমাবেশস্থল মূল প্রবেশপথের বিপরীতে পার্কিংয়ে।"),
  gap("Fire wardens wear ___ jackets.", "yellow", "'Fire wardens, who wear yellow jackets.'", "ফায়ার ওয়ার্ডেনরা হলুদ জ্যাকেট পরেন।"),
  gap("Fire drills take place ___ a year.", "twice", "'Fire drills are held twice a year.'", "বছরে দুবার ফায়ার ড্রিল হয়।"),
 ]),
]),
rpart("Section 3: Lights Along the Coast", [
 ("", "For as long as people have sailed, coasts have been dangerous places. Rocks, sandbanks and strong currents have wrecked countless ships, especially at night or in bad weather. The earliest warnings were simply fires lit on hilltops, but over time these developed into the lighthouses that still guard many coasts today."),
 ("", "The most famous lighthouse of the ancient world was the Pharos of Alexandria in Egypt, completed in the third century BCE. Ancient writers described it as extraordinarily tall, and it was counted among the Seven Wonders of the Ancient World. It stood for many centuries before being damaged by earthquakes and finally disappearing in the Middle Ages."),
 ("", "Building lighthouses on rocks far out at sea was a much greater challenge. The story of the Eddystone Lighthouse, off the coast of southwest England, shows how difficult it was. The first tower, made of wood, was completed in 1698, but it was destroyed in a great storm in 1703, killing its designer, who was on the rock at the time. A second wooden tower burned down. The third, designed by the engineer John Smeaton and completed in 1759, was built of granite blocks cut to lock together, and it stood for over a century. Smeaton's methods influenced lighthouse building around the world."),
 ("", "Making the light stronger was equally important. Early lighthouses burned wood, coal or candles, which gave a weak light that was often hidden by smoke. In 1822, the French physicist Augustin Fresnel designed a new kind of lens made of rings of glass prisms. It collected light from a lamp and concentrated it into a powerful beam that could be seen from many kilometers away, while using far less glass than an ordinary lens of the same size."),
 ("", "For centuries, lighthouses were run by keepers, who lived in or beside the tower, trimmed the lamps and kept watch through the night. The work was lonely and sometimes dangerous. In the twentieth century, electric lights and automatic equipment gradually replaced them. In the United Kingdom, the last lighthouse keepers left their posts in 1998."),
 ("", "Today, satellite navigation means that most ships no longer depend on lighthouses to find their way. Yet many lighthouses still operate as a back-up in case electronic systems fail, and others have become museums, holiday homes or popular places for visitors."),
], [
 group(TFNG, [
  tf("The first coastal warnings were fires on hilltops.", "TRUE", "'The earliest warnings were simply fires lit on hilltops.'", "প্রথম উপকূলীয় সতর্কতা ছিল পাহাড়ের চূড়ায় আগুন: সত্য।"),
  tf("The Pharos of Alexandria was destroyed by a war.", "FALSE", "It was 'damaged by earthquakes'.", "আলেকজান্দ্রিয়ার ফারোস যুদ্ধে ধ্বংস হয়: মিথ্যা।"),
  tf("The designer of the first Eddystone Lighthouse died in a storm.", "TRUE", "'Destroyed in a great storm in 1703, killing its designer.'", "প্রথম এডিস্টোন বাতিঘরের নকশাকার ঝড়ে মারা যান: সত্য।"),
  tf("Smeaton's tower was made of wood.", "FALSE", "It 'was built of granite blocks'.", "স্মিটনের টাওয়ার কাঠের তৈরি: মিথ্যা।"),
  tf("Fresnel's lens used more glass than an ordinary lens of the same size.", "FALSE", "It used 'far less glass than an ordinary lens of the same size'.", "ফ্রেনেলের লেন্সে বেশি কাচ লাগত: মিথ্যা।"),
  tf("Lighthouse keepers were well paid for their work.", "NOT GIVEN", "Keepers' pay is not mentioned.", "বাতিঘর রক্ষকরা ভালো বেতন পেতেন কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What made Smeaton's tower strong?", ["It was very tall.", "Its granite blocks were cut to lock together.", "It was built on sand.", "It had a metal frame."], "B", "'Granite blocks cut to lock together.'", "পরস্পর আটকানো গ্রানাইট ব্লকের কারণে মজবুত।"),
  mcq("What was a problem with early lighthouse lights?", ["They were too bright.", "Their light was weak and often hidden by smoke.", "They used electricity.", "They could only be lit in summer."], "B", "'Gave a weak light that was often hidden by smoke.'", "আলো দুর্বল ও প্রায়ই ধোঁয়ায় ঢাকা পড়ত।"),
  mcq("Why are many lighthouses still in operation?", ["as a back-up if electronic systems fail", "because ships have no navigation", "because keepers still live in them", "to produce electricity"], "A", "'Many lighthouses still operate as a back-up in case electronic systems fail.'", "ইলেকট্রনিক ব্যবস্থা ব্যর্থ হলে বিকল্প হিসেবে।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("The Pharos was one of the Seven ___ of the Ancient World.", "Wonders", "'Counted among the Seven Wonders of the Ancient World.'", "ফারোস প্রাচীন বিশ্বের সপ্তাশ্চর্যের একটি।"),
  gap("Smeaton's lighthouse was completed in ___.", "1759", "'Completed in 1759.'", "স্মিটনের বাতিঘর ১৭৫৯ সালে সম্পন্ন হয়।"),
  gap("Fresnel's lens was made of rings of glass ___.", "prisms", "'Made of rings of glass prisms.'", "ফ্রেনেলের লেন্স কাচের প্রিজমের বলয় দিয়ে তৈরি।"),
  gap("The last UK lighthouse keepers left in ___.", "1998", "'The last lighthouse keepers left their posts in 1998.'", "যুক্তরাজ্যের শেষ বাতিঘর রক্ষকরা ১৯৯৮ সালে চলে যান।"),
 ]),
]),
]
