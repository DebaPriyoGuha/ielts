from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Where to Eat in Harbor Town", [
 ("A", "<b>The Anchor.</b> A traditional pub on the seafront serving fish and chips and local beers. Large outdoor terrace with sea views. Gets very busy at weekends, and bookings are not accepted, so arrive early."),
 ("B", "<b>Lotus Garden.</b> Excellent Thai food in a quiet street behind the market. Many vegetarian and vegan dishes. Closed on Mondays. Takeaway available, with free delivery for orders over £25."),
 ("C", "<b>Bella Napoli.</b> Family-run Italian restaurant famous for its pizzas, baked in a wood-fired oven. Children's menu and high chairs available. Open for lunch and dinner every day."),
 ("D", "<b>The Lighthouse Grill.</b> Elegant restaurant at the top of the old lighthouse, reached by a lift. Expensive, but perfect for special occasions. Smart dress required. Booking essential."),
 ("E", "<b>Morning Glory Café.</b> Popular breakfast and brunch café, open 7 am to 3 pm only. Homemade cakes and the best coffee in town. Dogs welcome inside."),
], [
 group("Look at the five reviews, A to E. For which place are the following statements true? You may use any letter more than once.", [
  m("Customers cannot reserve a table.", "A", "'Bookings are not accepted, so arrive early.'", "টেবিল আগে থেকে বুক করা যায় না: A।"),
  m("It is not open in the evening.", "E", "'Open 7 am to 3 pm only.'", "সন্ধ্যায় খোলা থাকে না: E।"),
  m("Customers must follow a dress code.", "D", "'Smart dress required.'", "পোশাকের নিয়ম মানতে হয়: D।"),
  m("Food can be brought to your home.", "B", "'Takeaway available, with free delivery.'", "খাবার বাড়িতে পৌঁছে দেওয়া হয়: B।"),
  m("It is especially suitable for families with young children.", "C", "'Children's menu and high chairs available.'", "ছোট বাচ্চাসহ পরিবারের জন্য উপযুক্ত: C।"),
  m("It is a good choice for people who do not eat meat.", "B", "'Many vegetarian and vegan dishes.'", "যারা মাংস খান না তাদের জন্য ভালো: B।"),
  m("Pets are allowed.", "E", "'Dogs welcome inside.'", "পোষা প্রাণী নেওয়া যায়: E।"),
 ], options=[("A", "The Anchor"), ("B", "Lotus Garden"), ("C", "Bella Napoli"), ("D", "The Lighthouse Grill"), ("E", "Morning Glory Café")]),
]),
rpart("Section 1 (continued): Changes to Rubbish and Recycling Collections", [
 ("", "From 3 April, the council is changing the way household waste is collected. The aim is to recycle more and send less rubbish to landfill."),
 ("", "General rubbish (black bin) will now be collected every two weeks instead of every week. Recycling (blue bin) will continue to be collected every week. Food waste will be collected weekly in a new small brown caddy, which every household will receive free of charge before the changes begin."),
 ("", "The blue bin can be used for paper, cardboard, plastic bottles, cans and glass jars. Please rinse containers before recycling them. Plastic bags, food-stained pizza boxes and broken glass must not be put in the blue bin."),
 ("", "Garden waste such as grass and leaves can be collected for an annual fee of £45. You can sign up on the council website. Alternatively, it can be taken free of charge to the recycling center on Mill Lane, which is open seven days a week."),
 ("", "Bins should be put out by 7 am on the day of collection and taken back in the same day. If your bin has not been emptied, report it online within two working days. Households with six or more people can apply for a larger black bin."),
], [
 group(TFNG, [
  tf("General rubbish will be collected less often than before.", "TRUE", "'Every two weeks instead of every week.'", "সাধারণ আবর্জনা আগের চেয়ে কম সংগ্রহ হবে: সত্য।"),
  tf("Households must pay for the new food waste caddy.", "FALSE", "'Every household will receive free of charge.'", "খাদ্য বর্জ্যের পাত্রের জন্য টাকা দিতে হবে: মিথ্যা।"),
  tf("Glass jars can be put in the blue bin.", "TRUE", "'The blue bin can be used for... glass jars.'", "কাচের বয়াম নীল বিনে রাখা যায়: সত্য।"),
  tf("Pizza boxes with food on them should go in the blue bin.", "FALSE", "'Food-stained pizza boxes... must not be put in the blue bin.'", "খাবার লেগে থাকা পিজ্জা বাক্স নীল বিনে: মিথ্যা।"),
  tf("The recycling center charges for garden waste.", "FALSE", "'It can be taken free of charge to the recycling center.'", "রিসাইক্লিং কেন্দ্র বাগানের বর্জ্যের জন্য টাকা নেয়: মিথ্যা।"),
  tf("Bins left out overnight after collection will be removed.", "NOT GIVEN", "Bins should be taken in the same day, but no penalty is mentioned.", "সংগ্রহের পর রাতভর বাইরে রাখা বিন সরিয়ে নেওয়া হবে কিনা: উল্লেখ নেই।"),
  tf("Large households can ask for a bigger black bin.", "TRUE", "'Households with six or more people can apply for a larger black bin.'", "বড় পরিবার বড় কালো বিন চাইতে পারে: সত্য।"),
 ]),
]),
rpart("Section 2: Joining Our Team", [
 ("", "<b>How to apply.</b> All applications for jobs at Greenleaf Supermarkets must be made online through our careers page. We do not accept paper application forms or CVs sent by post. After submitting your application, you will receive an automatic email confirming that it has arrived."),
 ("", "<b>The online test.</b> Applicants for customer-facing roles will be asked to complete a short online test, which presents everyday situations in a store and asks how you would respond. There are no right or wrong answers based on knowledge; we are interested in your judgement. The test takes about twenty minutes and must be completed within five days of receiving the link."),
 ("", "<b>The interview.</b> Successful applicants will be invited to an interview with the store manager. Interviews usually last thirty minutes. Please bring your passport or another document showing your right to work in the UK. You may also be asked to take part in a short trial shift, for which you will be paid."),
 ("", "<b>Fire safety for new staff.</b> All new staff must attend a fire safety briefing on their first day. Learn the location of the nearest fire exit and fire alarm point in your work area. If you discover a fire, sound the alarm immediately, and only try to put it out if it is small and you have been trained to use an extinguisher."),
 ("", "When the alarm sounds, stop what you are doing and help customers to leave by the nearest exit. Do not use the lifts, and do not stop to collect personal belongings. Go straight to the assembly point in the car park, where a fire marshal, wearing a yellow jacket, will check that everyone is present. Never go back into the building until the marshal tells you it is safe. Fire drills are held every six months."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Applications must be made through the online ___.", ["careers page", "careers"], "'Must be made online through our careers page.'", "আবেদন অনলাইন ক্যারিয়ার পেজে করতে হবে।"),
  gap("After applying, candidates receive an automatic ___.", "email", "'You will receive an automatic email.'", "আবেদনের পর স্বয়ংক্রিয় ইমেইল আসে।"),
  gap("The online test measures candidates' ___.", "judgement", "'We are interested in your judgement.'", "অনলাইন পরীক্ষা প্রার্থীর বিচারবুদ্ধি দেখে।"),
  gap("The test must be done within ___ of receiving the link.", ["five days", "5 days"], "'Within five days of receiving the link.'", "লিংক পাওয়ার পাঁচ দিনের মধ্যে পরীক্ষা দিতে হবে।"),
  gap("Interviews are with the ___.", "store manager", "'An interview with the store manager.'", "সাক্ষাৎকার নেন স্টোর ম্যানেজার।"),
  gap("Candidates are paid for any ___.", "trial shift", "'A short trial shift, for which you will be paid.'", "ট্রায়াল শিফটের জন্য টাকা দেওয়া হয়।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Fire safety ___ on the first day for all new staff", "briefing", "'Must attend a fire safety briefing on their first day.'", "প্রথম দিনে অগ্নি নিরাপত্তা ব্রিফিং।"),
  gap("Only fight a small fire if trained to use an ___", "extinguisher", "'Trained to use an extinguisher.'", "প্রশিক্ষণ থাকলেই কেবল ছোট আগুন নেভানোর যন্ত্র ব্যবহার করুন।"),
  gap("When the alarm sounds, help ___ leave", "customers", "'Help customers to leave by the nearest exit.'", "অ্যালার্ম বাজলে গ্রাহকদের বের হতে সাহায্য করুন।"),
  gap("Do not use the ___", "lifts", "'Do not use the lifts.'", "লিফট ব্যবহার করবেন না।"),
  gap("Assembly point: in the car ___", "park", "'The assembly point in the car park.'", "সমাবেশস্থল: গাড়ি পার্কিং এলাকায়।"),
  gap("The fire marshal wears a yellow ___", "jacket", "'Wearing a yellow jacket.'", "ফায়ার মার্শাল হলুদ জ্যাকেট পরেন।"),
  gap("Fire drills: every six ___", "months", "'Fire drills are held every six months.'", "অগ্নি মহড়া প্রতি ছয় মাসে।"),
 ]),
]),
rpart("Section 3: The Mystery of the Yawn", [
 ("", "We all do it, often many times a day. Yet the yawn, a long, deep breath with the mouth wide open, remains one of the less understood human behaviors. It is extremely old: most vertebrates, including fish, birds and reptiles, yawn in some form, and human babies start yawning before they are born, at around eleven weeks after conception."),
 ("", "The most common explanation is that we yawn to take in more oxygen when we are tired. Experiments have not supported this idea. When volunteers breathed air with extra oxygen, they did not yawn less, and when they breathed air with extra carbon dioxide, they did not yawn more."),
 ("", "A more recent theory suggests that yawning helps to cool the brain. A deep breath of air and the stretching of the jaw increase blood flow to the head, and the incoming air cools the blood. Supporters of this theory point out that people yawn more when the temperature of the brain is rising, and that in one study, people yawned less when they held a cold pack to their forehead. They also found that people yawned more in spring and summer than in winter, but only up to a point: in very hot weather, when the outside air is warmer than the body, yawning becomes less frequent, as it would no longer cool anything."),
 ("", "Yawning is also strangely contagious. Seeing, hearing or even reading about yawning can make us yawn. Contagious yawning appears in children only from around the age of four or five, and it is stronger between family members and close friends than between strangers. For this reason, some researchers have linked it to empathy, the ability to share other people's feelings, although this link is still debated."),
 ("", "Humans are not the only species to catch yawns. Chimpanzees catch yawns from each other, and several studies have found that pet dogs sometimes yawn after watching their owners yawn."),
 ("", "Yawning may also signal a change of state, for example from sleeping to waking, or from boredom to alertness. Athletes often yawn before a competition, and musicians before a performance, which suggests that the yawn may help prepare the body for action rather than only for sleep."),
 ("", "Whatever its purpose, the yawn is difficult to stop. Trying to suppress one usually fails, and simply thinking about yawning, as you may have noticed while reading this article, is often enough to start one."),
], [
 group(TFNG, [
  tf("Fish and birds are among the animals that yawn.", "TRUE", "'Most vertebrates, including fish, birds and reptiles, yawn.'", "মাছ ও পাখিও হাই তোলে: সত্য।"),
  tf("Experiments showed that people yawn to get more oxygen.", "FALSE", "'Experiments have not supported this idea.'", "পরীক্ষায় প্রমাণিত মানুষ অক্সিজেনের জন্য হাই তোলে: মিথ্যা।"),
  tf("People yawned less while holding a cold pack to their forehead.", "TRUE", "'People yawned less when they held a cold pack to their forehead.'", "কপালে ঠান্ডা প্যাক ধরলে হাই কম হয়: সত্য।"),
  tf("Yawning is most frequent in extremely hot weather.", "FALSE", "'In very hot weather... yawning becomes less frequent.'", "চরম গরমে হাই সবচেয়ে বেশি: মিথ্যা।"),
  tf("Babies catch yawns from their parents.", "FALSE", "Contagious yawning appears 'only from around the age of four or five.'", "শিশুরা বাবা-মায়ের হাই দেখে হাই তোলে: মিথ্যা, চার-পাঁচ বছর বয়সের আগে নয়।"),
  tf("Cats can catch yawns from humans.", "NOT GIVEN", "Only chimpanzees and dogs are mentioned.", "বিড়াল মানুষের হাই দেখে হাই তোলে কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("According to the brain-cooling theory, yawning", ["reduces oxygen in the blood.", "increases blood flow to the head and cools the blood.", "slows the heart.", "warms the brain."], "B", "'Increase blood flow to the head, and the incoming air cools the blood.'", "মস্তিষ্ক শীতলকরণ তত্ত্ব: হাই মাথায় রক্তপ্রবাহ বাড়িয়ে রক্ত ঠান্ডা করে।"),
  mcq("Contagious yawning is strongest between", ["strangers.", "people of the same age.", "family members and close friends.", "children."], "C", "'Stronger between family members and close friends than between strangers.'", "সংক্রামক হাই পরিবার ও ঘনিষ্ঠ বন্ধুদের মধ্যে সবচেয়ে বেশি।"),
  mcq("Why does the writer mention athletes and musicians?", ["to show that yawning is a sign of boredom", "to suggest yawning may prepare the body for action", "to show that yawning is contagious", "to explain the cooling theory"], "B", "'Suggests that the yawn may help prepare the body for action.'", "খেলোয়াড় ও সংগীতশিল্পীর উদাহরণ: হাই শরীরকে কাজের জন্য প্রস্তুত করতে পারে।"),
 ]),
 group("Complete the summary below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Human babies start yawning around eleven ___ after conception.", "weeks", "'At around eleven weeks after conception.'", "মানবভ্রূণ গর্ভধারণের প্রায় এগারো সপ্তাহ পর হাই তুলতে শুরু করে।"),
  gap("Some researchers connect contagious yawning with ___.", "empathy", "'Some researchers have linked it to empathy.'", "কিছু গবেষক সংক্রামক হাইকে সহমর্মিতার সাথে যুক্ত করেন।"),
  gap("Pet ___ sometimes yawn after watching their owners.", "dogs", "'Pet dogs sometimes yawn after watching their owners yawn.'", "পোষা কুকুর মালিককে হাই তুলতে দেখে হাই তোলে।"),
  gap("Trying to ___ a yawn usually fails.", "suppress", "'Trying to suppress one usually fails.'", "হাই চেপে রাখার চেষ্টা সাধারণত ব্যর্থ হয়।"),
 ]),
]),
]
