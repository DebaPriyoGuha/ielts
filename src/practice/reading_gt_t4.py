from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Day Trips from Kingsbridge", [
 ("A", "<b>Castle and Gardens Tour.</b> Visit the 14th-century Ashby Castle and its famous rose gardens. Coach leaves at 9 am and returns at 5 pm. Lunch is included in the price. Some steep steps inside the castle."),
 ("B", "<b>Island Boat Trip.</b> A two-hour boat trip around the seal colony on Puffin Island. Departs three times daily from the harbor. Not suitable on rough days; trips may be canceled at short notice. Warm, waterproof clothing recommended."),
 ("C", "<b>Village Walking Tour.</b> A gentle 8-kilometer guided walk through three historic villages, finishing at a traditional tea room. Bring a packed lunch. Dogs on leads are welcome."),
 ("D", "<b>City Lights Evening Tour.</b> See the city's monuments lit up at night from an open-top bus. Departs 8 pm. Fully accessible for wheelchair users. Under-12s travel free."),
 ("E", "<b>Cheese and Cider Farm Visit.</b> Tour a working farm, watch cheese being made and enjoy a tasting session. Minimum age 18 for cider tasting. Advance booking required, at least 48 hours before."),
], [
 group("Look at the five tours, A to E. For which tour are the following statements true? You may use any letter more than once.", [
  m("A midday meal is included in the price.", "A", "'Lunch is included in the price.'", "খাবার দামের মধ্যে অন্তর্ভুক্ত: A।"),
  m("It may not go ahead because of the weather.", "B", "'Not suitable on rough days; trips may be canceled.'", "আবহাওয়ার কারণে বাতিল হতে পারে: B।"),
  m("Participants should bring their own food.", "C", "'Bring a packed lunch.'", "নিজের খাবার আনতে হবে: C।"),
  m("It takes place after dark.", "D", "'See the city's monuments lit up at night.'", "অন্ধকারের পরে হয়: D।"),
  m("Young children do not have to pay.", "D", "'Under-12s travel free.'", "ছোট শিশুদের টাকা লাগে না: D।"),
  m("It must be booked two days in advance.", "E", "'At least 48 hours before.'", "দুই দিন আগে বুক করতে হবে: E।"),
  m("It may be difficult for people who cannot climb.", "A", "'Some steep steps inside the castle.'", "যারা সিঁড়ি বাইতে পারেন না তাদের জন্য কঠিন: A।"),
 ], options=[("A", "Castle and Gardens Tour"), ("B", "Island Boat Trip"), ("C", "Village Walking Tour"), ("D", "City Lights Evening Tour"), ("E", "Cheese and Cider Farm Visit")]),
]),
rpart("Section 1 (continued): Information for Hospital Visitors", [
 ("", "Visiting hours on general wards are from 2 pm to 8 pm every day. Visitors to the maternity ward are welcome between 10 am and 8 pm, but partners may visit at any time."),
 ("", "To allow patients to rest, no more than two visitors may be at a bed at the same time. Children under 12 may visit, but they must be accompanied by an adult at all times."),
 ("", "Please clean your hands with the gel provided at the entrance to every ward. If you have had a cold, sickness or diarrhoea in the last 48 hours, please do not visit, as you could pass on an infection to patients."),
 ("", "Flowers are not allowed on any ward, because water left standing in vases can carry bacteria. Cards and small gifts are welcome. Please check with staff before bringing food for a patient, as some patients are on special diets."),
 ("", "Car parking is available in the multi-story car park opposite the main entrance. The first 30 minutes are free. Visitors to patients staying in hospital for more than a week can buy a weekly parking ticket at a reduced price from the main reception."),
], [
 group(TFNG, [
  tf("Visitors can come to general wards in the morning.", "FALSE", "General ward hours are '2 pm to 8 pm'.", "সাধারণ ওয়ার্ডে সকালে দেখা করা যায়: মিথ্যা।"),
  tf("Partners of maternity patients have no time limits on visiting.", "TRUE", "'Partners may visit at any time.'", "মাতৃত্ব ওয়ার্ডে সঙ্গীরা যে কোনো সময় আসতে পারেন: সত্য।"),
  tf("Three visitors may sit with a patient at once.", "FALSE", "'No more than two visitors may be at a bed at the same time.'", "একসাথে তিনজন দর্শনার্থী বসতে পারেন: মিথ্যা।"),
  tf("Children under 12 are not allowed to visit.", "FALSE", "'Children under 12 may visit, but they must be accompanied by an adult.'", "12 বছরের কম শিশুরা দেখা করতে পারবে না: মিথ্যা।"),
  tf("People who were sick yesterday should not visit.", "TRUE", "'If you have had... sickness... in the last 48 hours, please do not visit.'", "গতকাল অসুস্থ ছিলেন এমন কেউ দেখা করতে আসবেন না: সত্য।"),
  tf("Patients may receive flowers if staff agree.", "FALSE", "'Flowers are not allowed on any ward.' Staff checks apply to food, not flowers.", "কর্মীরা রাজি হলে ফুল আনা যায়: মিথ্যা।"),
  tf("The weekly parking ticket can be bought online.", "NOT GIVEN", "It is bought 'from the main reception'; online purchase is not mentioned.", "সাপ্তাহিক পার্কিং টিকিট অনলাইনে কেনা যায় কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Workplace Procedures", [
 ("", "<b>Claiming expenses.</b> Employees who spend their own money on work-related costs, such as travel to meetings, can claim it back. Claims must be submitted through the expenses system within 30 days of the expense, with a photograph or scan of the receipt attached. Claims without receipts will not be paid, except for parking meters that do not issue them, up to a limit of £10."),
 ("", "Rail travel should be booked in standard class, and booked in advance where possible to keep costs low. If you use your own car, you can claim 45p per mile, but you cannot claim for your normal journey between home and the office. Meals are only covered when you are away from your usual workplace for more than five hours."),
 ("", "Claims over £500 must be approved by a department director as well as your line manager. Approved expenses are paid with your monthly salary."),
 ("", "<b>Handling customer complaints.</b> Every complaint, whether made in person, by phone or in writing, should be taken seriously and logged on the customer database on the same day. Listen to the customer without interrupting, and thank them for telling us about the problem."),
 ("", "If you can solve the problem immediately, do so. If not, explain what will happen next and give the customer a reference number. We aim to send a full written response within ten working days. If a complaint involves a possible safety issue, inform your supervisor straight away."),
 ("", "If the customer is not satisfied with our response, they may ask for the complaint to be reviewed by the customer relations manager. Staff should never argue with a customer or make promises about compensation; only managers can agree to refunds over £50."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Expense claims must be made within ___ of spending the money.", ["30 days", "thirty days"], "'Within 30 days of the expense.'", "খরচের 30 দিনের মধ্যে দাবি জানাতে হবে।"),
  gap("Without receipts, only ___ costs up to £10 can be paid.", ["parking meter", "parking"], "'Except for parking meters that do not issue them, up to a limit of £10.'", "রসিদ ছাড়া শুধু পার্কিং মিটারের খরচ 10 পাউন্ড পর্যন্ত দেওয়া হয়।"),
  gap("Train tickets should be in ___.", "standard class", "'Rail travel should be booked in standard class.'", "ট্রেনের টিকিট স্ট্যান্ডার্ড ক্লাসে কাটতে হবে।"),
  gap("Car travel can be claimed at ___ per mile.", "45p", "'You can claim 45p per mile.'", "নিজের গাড়ির জন্য প্রতি মাইলে 45 পেন্স দাবি করা যায়।"),
  gap("Meals are covered only after more than ___ away from the usual workplace.", ["five hours", "5 hours"], "'More than five hours.'", "পাঁচ ঘণ্টার বেশি বাইরে থাকলে খাবারের খরচ দেওয়া হয়।"),
  gap("Claims over £500 also need approval from a ___.", "department director", "'Must be approved by a department director as well as your line manager.'", "500 পাউন্ডের বেশি দাবিতে বিভাগীয় পরিচালকের অনুমোদন লাগে।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Log every complaint on the customer ___ on the same day", "database", "'Logged on the customer database on the same day.'", "প্রতিটি অভিযোগ একই দিনে গ্রাহক ডেটাবেজে লিখতে হবে।"),
  gap("Listen without ___", "interrupting", "'Listen to the customer without interrupting.'", "বাধা না দিয়ে শুনতে হবে।"),
  gap("If the problem cannot be solved at once, give the customer a ___ number", "reference", "'Give the customer a reference number.'", "সমাধান না হলে গ্রাহককে একটি রেফারেন্স নম্বর দিন।"),
  gap("Full written response within ten working ___", "days", "'Within ten working days.'", "দশ কর্মদিবসের মধ্যে লিখিত উত্তর।"),
  gap("Possible ___ issues: tell your supervisor immediately", "safety", "'If a complaint involves a possible safety issue.'", "নিরাপত্তা সংক্রান্ত হলে সঙ্গে সঙ্গে সুপারভাইজারকে জানান।"),
  gap("Never argue or promise ___", "compensation", "'Never argue with a customer or make promises about compensation.'", "তর্ক বা ক্ষতিপূরণের প্রতিশ্রুতি দেবেন না।"),
  gap("Only managers can agree to ___ over £50", "refunds", "'Only managers can agree to refunds over £50.'", "50 পাউন্ডের বেশি ফেরত শুধু ম্যানেজার দিতে পারেন।"),
 ]),
]),
rpart("Section 3: How the Weekend Was Invented", [
 ("", "Today, most people in the world's richer countries take a two-day weekend for granted. Yet the weekend, as we know it, is little more than a hundred years old, and its history is a story of religion, industry and hard-fought campaigns by workers."),
 ("", "Many ancient cultures set aside one day in seven for rest. In Jewish tradition, the Sabbath, from Friday evening to Saturday evening, is a day on which work is forbidden. Early Christians later chose Sunday as their holy day, and in 321 CE the Roman emperor Constantine declared Sunday an official day of rest for people in towns, although farm work was still allowed."),
 ("", "For centuries, one day off a week was the norm in Europe, at least in theory. During the early Industrial Revolution in Britain, however, factory workers often worked six long days a week. Many responded by simply not turning up on Monday, a custom known as 'Saint Monday'. Workers used the day to recover from Sunday's drinking, to play sport or to do their own work at home. Employers disliked the habit, but found it hard to stop."),
 ("", "In the mid-nineteenth century, a compromise began to appear in Britain: the Saturday half-holiday. Factories closed at around two o'clock on Saturday afternoon, and in return workers were expected to arrive on time on Monday. Saturday afternoons soon became a time for leisure, and the new free time helped popular sports, especially football, to grow rapidly. Many matches were, and still are, played on Saturday afternoons."),
 ("", "The full two-day weekend arrived in the twentieth century. In the United States, some factories adopted a five-day week partly so that Jewish workers could observe the Sabbath on Saturday and Christian workers could rest on Sunday. In 1926 the car maker Henry Ford introduced a five-day, forty-hour week in his factories without reducing wages. Ford argued that workers with more free time would buy and use more goods, including cars."),
 ("", "Government action followed. In 1938, a US law limited the standard working week and required extra pay for longer hours, and by 1940 the forty-hour week had become the standard. Over the following decades, similar changes spread to much of Europe and beyond."),
 ("", "The weekend is still not universal. In some countries, the weekend falls on Friday and Saturday, while many workers around the world, including those in shops, hospitals and the growing 'gig economy', work on weekend days. And as working from home blurs the line between work and free time, some people wonder whether the weekend, so recently won, may slowly lose its meaning."),
], [
 group(TFNG, [
  tf("The Jewish Sabbath begins on Friday evening.", "TRUE", "'The Sabbath, from Friday evening to Saturday evening.'", "ইহুদি সাবাথ শুক্রবার সন্ধ্যায় শুরু হয়: সত্য।"),
  tf("Constantine's law stopped all work on Sundays, including farm work.", "FALSE", "'Although farm work was still allowed.'", "কনস্টান্টাইনের আইনে রবিবার কৃষিকাজসহ সব কাজ বন্ধ ছিল: মিথ্যা।"),
  tf("Employers encouraged the custom of 'Saint Monday'.", "FALSE", "'Employers disliked the habit.'", "মালিকরা 'সেন্ট মানডে' প্রথাকে উৎসাহ দিত: মিথ্যা।"),
  tf("The Saturday half-holiday helped football become popular.", "TRUE", "'The new free time helped popular sports, especially football, to grow rapidly.'", "শনিবারের অর্ধ-ছুটি ফুটবলকে জনপ্রিয় করতে সাহায্য করে: সত্য।"),
  tf("Henry Ford reduced wages when he shortened the working week.", "FALSE", "'Without reducing wages.'", "হেনরি ফোর্ড কর্মসপ্তাহ কমিয়ে বেতনও কমিয়েছিলেন: মিথ্যা।"),
  tf("Workers in the gig economy earn more at weekends.", "NOT GIVEN", "The text says gig workers work at weekends but nothing about their pay.", "গিগ অর্থনীতির কর্মীরা সপ্তাহান্তে বেশি আয় করেন কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What did workers have to do in exchange for the Saturday half-holiday?", ["work longer on Fridays", "arrive on time on Monday", "give up Sunday", "accept lower pay"], "B", "'In return workers were expected to arrive on time on Monday.'", "শনিবারের অর্ধ-ছুটির বিনিময়ে সোমবার সময়মতো আসতে হতো।"),
  mcq("One reason some US factories adopted a five-day week was to", ["save electricity.", "allow workers of different religions to rest on their holy days.", "reduce wages.", "follow European law."], "B", "'So that Jewish workers could observe the Sabbath on Saturday and Christian workers could rest on Sunday.'", "ভিন্ন ধর্মের কর্মীদের নিজ নিজ পবিত্র দিনে বিশ্রামের সুযোগ দিতে।"),
  mcq("What concern does the writer mention at the end of the text?", ["The weekend may become longer.", "Working from home may weaken the meaning of the weekend.", "Sports are losing popularity.", "Religion is less important."], "B", "'As working from home blurs the line between work and free time... the weekend... may slowly lose its meaning.'", "লেখকের শেষ উদ্বেগ: বাড়ি থেকে কাজ সপ্তাহান্তের অর্থ দুর্বল করতে পারে।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Henry Ford introduced a five-day week in ___.", "1926", "'In 1926 the car maker Henry Ford introduced a five-day, forty-hour week.'", "হেনরি ফোর্ড 1926 সালে পাঁচ দিনের সপ্তাহ চালু করেন।"),
  gap("He believed workers with more free time would buy more ___.", "goods", "'Would buy and use more goods, including cars.'", "তিনি ভাবতেন বেশি অবসর পেলে শ্রমিকরা বেশি পণ্য কিনবে।"),
  gap("A US law of 1938 required extra ___ for longer hours.", "pay", "'Required extra pay for longer hours.'", "1938 সালের আইনে বেশি ঘণ্টার জন্য অতিরিক্ত বেতন বাধ্যতামূলক হয়।"),
  gap("In some countries the weekend is on ___ and Saturday.", "Friday", "'The weekend falls on Friday and Saturday.'", "কিছু দেশে সপ্তাহান্ত শুক্র ও শনিবার।"),
 ]),
]),
]
