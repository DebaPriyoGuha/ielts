from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Apartments to Rent", [
 ("A", "<b>Park View, 2 bedrooms.</b> Bright second-floor apartment overlooking the city park. Newly painted. Shared garden. Pets considered. $1,250 per month, bills not included. Available now."),
 ("B", "<b>Station Road, studio.</b> Compact studio, two minutes' walk from the train station. Furnished, including washing machine. $780 per month including water and internet. No pets. Minimum let 12 months."),
 ("C", "<b>Old Mill, 1 bedroom.</b> Stylish apartment in a converted 19th-century mill by the river. Private parking space. $1,050 per month. Available from 1 June."),
 ("D", "<b>Hillside Close, 3 bedrooms.</b> Spacious family apartment near two primary schools. Large balcony. Unfurnished. $1,600 per month. References from a previous landlord required."),
 ("E", "<b>Market Square, 1 bedroom.</b> Above a bakery in the town center. Lively area; may be noisy in the early morning. $850 per month, all bills included. Suitable for a single professional."),
], [
 group("Look at the five apartments, A to E. For which apartment are the following statements true? You may use any letter more than once.", [
  m("It is not available immediately.", "C", "'Available from 1 June.'", "এখনই পাওয়া যাবে না: C।"),
  m("The rent covers all utility bills.", "E", "'All bills included.'", "ভাড়ার মধ্যে সব বিল আছে: E।"),
  m("Tenants must agree to stay for at least a year.", "B", "'Minimum let 12 months.'", "কমপক্ষে এক বছর থাকতে হবে: B।"),
  m("It may suit someone with a dog.", "A", "'Pets considered.'", "কুকুর আছে এমন কারো জন্য উপযোগী: A।"),
  m("The tenant will need to bring their own furniture.", "D", "'Unfurnished.'", "ভাড়াটিয়াকে নিজের আসবাব আনতে হবে: D।"),
  m("There may be noise early in the day.", "E", "'May be noisy in the early morning.'", "ভোরে শব্দ হতে পারে: E।"),
  m("A car can be parked at the property.", "C", "'Private parking space.'", "গাড়ি রাখার জায়গা আছে: C।"),
 ], options=[("A", "Park View"), ("B", "Station Road"), ("C", "Old Mill"), ("D", "Hillside Close"), ("E", "Market Square")]),
]),
rpart("Section 1 (continued): Greenfield Public Library: Membership", [
 ("", "Membership is free for anyone who lives, works or studies in Greenfield. To join, bring a photo ID and a document showing your address, such as a recent bill or bank statement."),
 ("", "Adult members may borrow up to 12 items at a time. Books can be kept for three weeks and DVDs for one week. Items can be renewed twice, online or by phone, unless another member has reserved them."),
 ("", "There are no late fees on children's books. For adult items, a charge of 20 cents per day is made, up to a maximum of $5 per item."),
 ("", "Members can use the computers for up to two hours a day free of charge. Printing costs 10 cents per page. Wi-Fi is available throughout the building and does not require a password."),
 ("", "If you lose your library card, a replacement costs $2. Lost or damaged items must be paid for at the full replacement price."),
], [
 group(TFNG, [
  tf("People who work in Greenfield but live elsewhere can join.", "TRUE", "'Free for anyone who lives, works or studies in Greenfield.'", "গ্রিনফিল্ডে কাজ করেন কিন্তু অন্যত্র থাকেন, তারা সদস্য হতে পারেন: সত্য।"),
  tf("A bank statement can be used as proof of address.", "TRUE", "'Such as a recent bill or bank statement.'", "ঠিকানার প্রমাণ হিসেবে ব্যাংক স্টেটমেন্ট চলে: সত্য।"),
  tf("DVDs can be borrowed for three weeks.", "FALSE", "DVDs can be kept 'for one week'.", "ডিভিডি তিন সপ্তাহের জন্য নেওয়া যায়: মিথ্যা।"),
  tf("Items can always be renewed twice.", "FALSE", "Not if 'another member has reserved them'.", "সব সময় দুবার নবায়ন করা যায়: মিথ্যা।"),
  tf("A late adult book could cost more than $5 in fines.", "FALSE", "Fines are 'up to a maximum of $5 per item'.", "দেরির জরিমানা ৫ ডলারের বেশি হতে পারে: মিথ্যা।"),
  tf("Using the library Wi-Fi requires a password.", "FALSE", "Wi-Fi 'does not require a password'.", "ওয়াই-ফাই ব্যবহারে পাসওয়ার্ড লাগে: মিথ্যা।"),
  tf("The library is open on Sundays.", "NOT GIVEN", "Opening days are not mentioned.", "লাইব্রেরি রবিবার খোলা কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Safe Lifting at Work", [
 ("", "Back injuries are among the most common injuries at work, and many are caused by lifting heavy or awkward loads incorrectly. Before lifting anything, think about whether you need to lift it at all. Could you use a trolley or ask a colleague to help?"),
 ("", "If you must lift, check the load first. Test its weight by lifting one corner, and make sure the route is clear of obstacles. Stand close to the load with your feet apart, one slightly in front of the other, to give a stable base."),
 ("", "Bend your knees, not your back, and keep the load close to your waist as you lift. Avoid twisting your body: if you need to turn, move your feet instead. Do not lift a load above shoulder height, as this greatly increases the strain on your back."),
 ("", "All staff who regularly lift loads must attend manual handling training, which lasts half a day and must be repeated every three years. Report any pain or injury to your supervisor immediately, even if it seems minor."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Before lifting, consider using a ___ or asking for help.", "trolley", "'Could you use a trolley or ask a colleague to help?'", "তোলার আগে ট্রলি ব্যবহার বা সাহায্য চাওয়ার কথা ভাবুন।"),
  gap("Test a load's weight by lifting one ___.", "corner", "'Test its weight by lifting one corner.'", "এক কোণ তুলে ওজন পরীক্ষা করুন।"),
  gap("Keep your feet apart to give a ___.", "stable base", "'To give a stable base.'", "পা ফাঁক রাখলে স্থির ভিত্তি হয়।"),
  gap("Keep the load close to your ___ while lifting.", "waist", "'Keep the load close to your waist as you lift.'", "তোলার সময় বোঝা কোমরের কাছে রাখুন।"),
  gap("Never lift a load above ___.", "shoulder height", "'Do not lift a load above shoulder height.'", "কাঁধের উচ্চতার উপরে বোঝা তুলবেন না।"),
  gap("Manual handling training must be repeated every ___ years.", ["3", "three"], "'Must be repeated every three years.'", "প্রশিক্ষণ প্রতি তিন বছরে আবার নিতে হবে।"),
 ]),
]),
rpart("Section 2 (continued): Requesting Annual Leave", [
 ("", "Full-time employees receive 25 days of paid annual leave each year, plus public holidays. Part-time staff receive leave in proportion to the hours they work."),
 ("", "All leave requests must be made through the online staff portal. Requests for one week or longer should be submitted at least four weeks in advance; shorter requests need one week's notice."),
 ("", "Your manager will approve or reject your request within five working days. Requests are generally approved in the order they are received, so early requests are more likely to succeed, especially for popular periods such as school holidays."),
 ("", "Up to five unused days may be carried over into the following year, but they must be taken by the end of March. Any other unused leave will be lost."),
 ("", "In an emergency, such as a family illness, contact your manager by phone as early as possible. Emergency leave is unpaid unless the HR department agrees otherwise."),
], [
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Part-time staff get leave in ___ to their hours.", "proportion", "'Leave in proportion to the hours they work.'", "খণ্ডকালীন কর্মীরা কাজের ঘণ্টার অনুপাতে ছুটি পান।"),
  gap("Make all requests through the staff ___.", "portal", "'Through the online staff portal.'", "সব অনুরোধ স্টাফ পোর্টালে করতে হবে।"),
  gap("Shorter requests need one week's ___.", "notice", "'Shorter requests need one week's notice.'", "ছোট ছুটির জন্য এক সপ্তাহ আগে জানাতে হবে।"),
  gap("Requests are usually approved in the ___ they arrive.", "order", "'Approved in the order they are received.'", "অনুরোধ আসার ক্রম অনুযায়ী অনুমোদন হয়।"),
  gap("School holidays are a ___ period for leave.", "popular", "'Popular periods such as school holidays.'", "স্কুলের ছুটি জনপ্রিয় সময়।"),
  gap("Carried-over days must be used by the end of ___.", "March", "'They must be taken by the end of March.'", "বাকি দিনগুলো মার্চের শেষে নিতে হবে।"),
  gap("Emergency leave is normally ___.", "unpaid", "'Emergency leave is unpaid unless the HR department agrees otherwise.'", "জরুরি ছুটি সাধারণত বেতনহীন।"),
 ]),
]),
rpart("Section 3: The Journey of Tea", [
 ("", "Tea is the world's most widely consumed drink after water. Its story begins in China, where, according to legend, an emperor discovered it when leaves blew into a pot of boiling water. Whatever its true origins, tea was being drunk in China at least two thousand years ago, first as a medicine and later as an everyday drink."),
 ("", "From China, tea spread to Japan, carried by Buddhist monks who had studied there and who valued it for keeping them alert during long hours of meditation. Over the centuries, the Japanese developed the tea ceremony, a slow and carefully ordered ritual for preparing and serving powdered green tea."),
 ("", "Tea reached Europe in the early seventeenth century, brought by Dutch traders. It was expensive at first and drunk mainly by the wealthy. In England, it became fashionable after the Portuguese princess Catherine of Braganza, who was already fond of tea, married King Charles II in 1662. Within a century, tea had become a national drink, and heavy taxes on it encouraged widespread smuggling."),
 ("", "Tea also played a part in American history. In 1773, colonists in Boston, angry at being taxed by a parliament in which they had no representatives, threw chests of tea into the harbor. The 'Boston Tea Party' became one of the events leading to the American Revolution."),
 ("", "For a long time, China was almost the only source of tea, and Britain paid for it largely in silver. To break this dependence, the British East India Company sent a Scottish botanist, Robert Fortune, to China in 1848 to collect tea plants and learn how tea was processed. The plants and knowledge he took helped to establish large tea plantations in India, where a native variety of the tea plant had also been found in Assam."),
 ("", "The twentieth century brought the tea bag. According to a popular story, a New York merchant sent customers samples of tea in small silk bags, and some put the bags straight into hot water. Today, tea bags account for the great majority of tea drunk in many countries."),
], [
 group(TFNG, [
  tf("Tea was first used in China as a medicine.", "TRUE", "'First as a medicine and later as an everyday drink.'", "চীনে চা প্রথমে ওষুধ হিসেবে ব্যবহৃত হত: সত্য।"),
  tf("Buddhist monks drank tea to help them stay awake while meditating.", "TRUE", "'Valued it for keeping them alert during long hours of meditation.'", "ধ্যানের সময় জেগে থাকতে সন্ন্যাসীরা চা পান করতেন: সত্য।"),
  tf("The Japanese tea ceremony uses black tea leaves.", "FALSE", "It uses 'powdered green tea'.", "জাপানি চা অনুষ্ঠানে কালো চা পাতা ব্যবহৃত হয়: মিথ্যা।"),
  tf("When tea first arrived in Europe, it was cheap.", "FALSE", "'It was expensive at first.'", "ইউরোপে প্রথম এসে চা সস্তা ছিল: মিথ্যা।"),
  tf("Catherine of Braganza introduced tea to the Netherlands.", "FALSE", "Dutch traders brought tea to Europe; Catherine made it fashionable in England.", "ক্যাথরিন নেদারল্যান্ডসে চা এনেছিলেন: মিথ্যা।"),
  tf("Robert Fortune was paid a large sum for his work in China.", "NOT GIVEN", "His payment is not mentioned.", "রবার্ট ফরচুন বড় অঙ্কের টাকা পেয়েছিলেন কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why did colonists in Boston throw tea into the harbor?", ["The tea was of poor quality.", "They were taxed without representation.", "They preferred coffee.", "The tea had been smuggled."], "B", "'Angry at being taxed by a parliament in which they had no representatives.'", "প্রতিনিধিত্ব ছাড়া কর আরোপের প্রতিবাদে।"),
  mcq("Why did the East India Company send Robert Fortune to China?", ["to sell British goods", "to reduce Britain's dependence on Chinese tea", "to study Chinese medicine", "to buy silver"], "B", "'To break this dependence.'", "চীনের চায়ের উপর নির্ভরতা কমাতে।"),
  mcq("According to the popular story, how was the tea bag invented?", ["A scientist designed it in a laboratory.", "Customers put sample bags straight into hot water.", "Tea farmers in India created it.", "It was invented to save tea from tax."], "B", "'Some put the bags straight into hot water.'", "গ্রাহকরা নমুনার থলি সরাসরি গরম পানিতে দিয়েছিলেন।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Catherine of Braganza married Charles II in ___.", "1662", "'Married King Charles II in 1662.'", "ক্যাথরিন ১৬৬২ সালে দ্বিতীয় চার্লসকে বিয়ে করেন।"),
  gap("Heavy taxes on tea led to widespread ___.", "smuggling", "'Heavy taxes on it encouraged widespread smuggling.'", "চায়ের উপর ভারী কর চোরাচালান বাড়িয়েছিল।"),
  gap("Britain paid for Chinese tea largely in ___.", "silver", "'Britain paid for it largely in silver.'", "ব্রিটেন মূলত রুপা দিয়ে চায়ের দাম দিত।"),
  gap("A native tea plant was found in ___ in India.", "Assam", "'A native variety of the tea plant had also been found in Assam.'", "ভারতের আসামে দেশীয় চা গাছ পাওয়া গিয়েছিল।"),
 ]),
]),
]
