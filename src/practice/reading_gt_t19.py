from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Volunteering Opportunities in Westmere", [
 ("A", "<b>Westmere Food Bank.</b> Help sort donations and pack food parcels for local families. Shifts of three hours, weekday mornings or Saturday afternoons. No experience needed. Volunteers must be able to lift boxes of up to 10 kg."),
 ("B", "<b>Reading Buddies.</b> Spend one hour a week listening to children read at a local primary school. Training is provided, and a background check is required before you start. You must commit to at least one school term."),
 ("C", "<b>Riverbank Conservation Group.</b> Outdoor work such as planting trees, clearing rubbish and building paths. Meets on the second Sunday of every month. Tools, gloves and lunch are provided. Suitable for families with children over 8, who must be accompanied by an adult."),
 ("D", "<b>Befriending Service.</b> Visit an older person who lives alone, for a chat and a cup of tea, once a week at a time that suits you both. Volunteers are matched with someone who shares their interests. Travel expenses are paid."),
 ("E", "<b>Community Radio Westmere.</b> Help present, produce or record programs for our local radio station. No experience needed, as full training in using the equipment is given. Evening and weekend slots available. Volunteers must be 16 or over."),
], [
 group("Look at the five volunteering opportunities, A to E. For which opportunity are the following statements true? You may use any letter more than once.", [
  m("Volunteers can get back the money they spend on travel.", "D", "'Travel expenses are paid.'", "যাতায়াত খরচ ফেরত পাওয়া যায়: D।"),
  m("Volunteers need to be physically able to carry heavy items.", "A", "'Must be able to lift boxes of up to 10 kg.'", "ভারী জিনিস বহনের সামর্থ্য লাগে: A।"),
  m("Young people can take part with a parent.", "C", "'Suitable for families with children over 8, who must be accompanied by an adult.'", "অভিভাবকের সাথে শিশুরা অংশ নিতে পারে: C।"),
  m("Volunteers must agree to a minimum period of involvement.", "B", "'You must commit to at least one school term.'", "ন্যূনতম সময়ের প্রতিশ্রুতি লাগে: B।"),
  m("Volunteers learn how to use technical equipment.", "E", "'Full training in using the equipment is given.'", "প্রযুক্তিগত যন্ত্র চালানো শেখানো হয়: E।"),
  m("It happens once a month.", "C", "'Meets on the second Sunday of every month.'", "মাসে একবার হয়: C।"),
  m("Volunteers are paired with someone with similar interests.", "D", "'Volunteers are matched with someone who shares their interests.'", "একই আগ্রহের কারও সাথে মেলানো হয়: D।"),
 ], options=[("A", "Westmere Food Bank"), ("B", "Reading Buddies"), ("C", "Riverbank Conservation Group"), ("D", "Befriending Service"), ("E", "Community Radio Westmere")]),
]),
rpart("Section 1 (continued): Booking a Library Study Room", [
 ("", "Central Library has six study rooms on the second floor, which can be booked by library members for individual or group study. Rooms 1 to 4 seat up to four people, and Rooms 5 and 6 seat up to eight. Each room has a large screen that can be connected to a laptop, and a whiteboard."),
 ("", "Rooms can be booked online or at the information desk up to two weeks in advance. Each member may book a maximum of two hours per day. If you have not arrived within 15 minutes of the start of your booking, the room may be given to someone else."),
 ("", "Study rooms are free for students and for members over 60. Other members pay $3 per hour. Payment can be made by card at the information desk."),
 ("", "Please keep noise to a reasonable level, as the rooms are not soundproof. Food is not permitted in the study rooms, but you may bring drinks in closed bottles. Please clean the whiteboard and switch off the screen when you leave."),
 ("", "Rooms cannot be used for business meetings or paid tutoring. Groups wishing to hold regular meetings should contact the library manager about hiring the community room on the ground floor."),
], [
 group(TFNG, [
  tf("All the study rooms are the same size.", "FALSE", "Rooms 1 to 4 seat four and Rooms 5 and 6 seat eight.", "সব স্টাডি রুম একই আকারের: মিথ্যা।"),
  tf("Rooms can be booked a month ahead.", "FALSE", "'Up to two weeks in advance.'", "এক মাস আগে বুক করা যায়: মিথ্যা।"),
  tf("Members who arrive late may lose their booking.", "TRUE", "'If you have not arrived within 15 minutes... the room may be given to someone else.'", "দেরিতে এলে বুকিং হারাতে পারেন: সত্য।"),
  tf("Members aged over 60 do not have to pay for the rooms.", "TRUE", "'Study rooms are free for students and for members over 60.'", "৬০ বছরের বেশি সদস্যদের টাকা লাগে না: সত্য।"),
  tf("The study rooms are the most popular service in the library.", "NOT GIVEN", "Popularity is not mentioned.", "স্টাডি রুম লাইব্রেরির সবচেয়ে জনপ্রিয় সেবা কিনা: উল্লেখ নেই।"),
  tf("Snacks may be eaten in the study rooms.", "FALSE", "'Food is not permitted in the study rooms.'", "স্টাডি রুমে খাবার খাওয়া যায়: মিথ্যা।"),
  tf("Private tutors may use the rooms for paid lessons.", "FALSE", "'Rooms cannot be used for... paid tutoring.'", "প্রাইভেট টিউটররা টাকার বিনিময়ে পড়াতে পারেন: মিথ্যা।"),
 ]),
]),
rpart("Section 2: Working Safely at a Computer", [
 ("", "Many of our staff spend most of the day working at a computer. Poor posture and long periods without a break can lead to back and neck pain, eye strain and problems with the wrists and hands. These guidelines will help you to work comfortably."),
 ("", "Adjust your chair so that your feet rest flat on the floor and your thighs are roughly horizontal. If your feet do not reach the floor, ask for a footrest. Your lower back should be supported by the back of the chair."),
 ("", "The top of your screen should be at about eye level and around an arm's length away. If you use a laptop for long periods, you should use a separate keyboard and mouse, and place the laptop on a stand so that the screen is at the correct height."),
 ("", "Take short, frequent breaks rather than occasional long ones. We recommend a break of five to ten minutes every hour, during which you move away from the screen. To reduce eye strain, look at something in the distance from time to time."),
 ("", "All staff who regularly use a computer are entitled to a free eye test, paid for by the company, every two years. Please also complete the online workstation assessment within your first week. If you have any discomfort, report it to your manager as soon as possible, because problems are easier to solve at an early stage."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Staff whose feet do not reach the floor should ask for a ___.", "footrest", "'If your feet do not reach the floor, ask for a footrest.'", "পা মেঝেতে না পৌঁছালে ফুটরেস্ট চাইতে হবে।"),
  gap("The top of the screen should be at about ___.", "eye level", "'The top of your screen should be at about eye level.'", "স্ক্রিনের উপরের অংশ চোখের সমান উচ্চতায়।"),
  gap("Laptop users should place the laptop on a ___.", "stand", "'Place the laptop on a stand.'", "ল্যাপটপ স্ট্যান্ডে রাখতে হবে।"),
  gap("Staff should take a break of five to ten minutes every ___.", "hour", "'A break of five to ten minutes every hour.'", "প্রতি ঘণ্টায় পাঁচ থেকে দশ মিনিট বিরতি।"),
  gap("A free eye test is available every ___.", ["two years", "2 years"], "'A free eye test... every two years.'", "প্রতি দুই বছরে বিনামূল্যে চোখ পরীক্ষা।"),
  gap("The workstation assessment should be completed in the ___.", "first week", "'Within your first week.'", "প্রথম সপ্তাহে ওয়ার্কস্টেশন মূল্যায়ন।"),
 ]),
]),
rpart("Section 2 (continued): Staff Discounts and Benefits", [
 ("", "All permanent employees receive a 20 percent discount on our products, both in our shops and on our website. The discount can be used for purchases for yourself and your immediate family, but not for goods that will be resold. Temporary staff receive the discount after completing three months of service."),
 ("", "To use the discount in shops, show your staff card at the checkout. For online purchases, register your work email address on the website, and the discount will be applied automatically."),
 ("", "Employees can also join our cycle-to-work scheme, which allows you to buy a bicycle and safety equipment up to a value of $1,000. The cost is taken from your salary in equal monthly payments over one year, before tax is deducted, which means you save money."),
 ("", "In addition, the company has arranged discounted membership at several local gyms. Details can be found on the benefits page of the staff website. Staff who have worked for the company for five years or more receive an extra day of paid holiday each year."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Staff discount: ___ percent", ["20", "twenty"], "'A 20 percent discount on our products.'", "কর্মী ছাড় ২০ শতাংশ।"),
  gap("Discount cannot be used for goods to be ___", "resold", "'But not for goods that will be resold.'", "পুনরায় বিক্রির জিনিসে ছাড় নেই।"),
  gap("Temporary staff: discount after ___ months", ["three", "3"], "'After completing three months of service.'", "অস্থায়ী কর্মীরা তিন মাস পর ছাড় পান।"),
  gap("In shops, show your staff ___", "card", "'Show your staff card at the checkout.'", "দোকানে স্টাফ কার্ড দেখাতে হবে।"),
  gap("Cycle scheme maximum value: $___", ["1,000", "1000"], "'Up to a value of $1,000.'", "সাইকেল স্কিমে সর্বোচ্চ ১০০০ ডলার।"),
  gap("Payments are taken before ___ is deducted", "tax", "'Before tax is deducted.'", "কর কাটার আগে কিস্তি নেওয়া হয়।"),
  gap("Extra holiday after ___ years of service", ["five", "5"], "'Five years or more receive an extra day of paid holiday.'", "পাঁচ বছর পর বাড়তি ছুটি।"),
 ]),
]),
rpart("Section 3: The Store Where Customers Served Themselves", [
 ("", "A hundred years ago, shopping for groceries was a very different experience from the one most of us know today. In a typical grocery store, the goods were kept on shelves behind a long counter. Customers would hand a list to a clerk, or ask for items one by one, and the clerk would fetch each product, weigh or measure it if necessary, and wrap it. Prices were often not displayed, and regular customers might buy on credit, paying at the end of the week or month. Shopping could take a long time, especially when the store was busy, and the number of clerks a shop needed made groceries relatively expensive."),
 ("", "On 6 September 1916, a businessman named Clarence Saunders opened a store in Memphis, Tennessee, that worked in a completely new way. He called it Piggly Wiggly, a name he never fully explained, perhaps because he knew that people would remember it and talk about it. When customers entered, they picked up a basket and walked along a set route between shelves, choosing goods for themselves. Every item had its price clearly marked. At the end of the route, they paid a cashier at a checkout and left. Saunders patented his design for a 'self-serving store' the following year."),
 ("", "The new system had important advantages for the store owner. Because customers served themselves, far fewer staff were needed, and the savings could be passed on in the form of lower prices. Saunders also realized that customers who walked past every shelf would see products they had not planned to buy, and that attractive packaging could persuade them to pick things up. Manufacturers soon began to pay more attention to the design of their packages and to the names of their brands, since a product now had to sell itself without a clerk's recommendation. Customers liked the low prices and the freedom to examine goods before buying them, and many enjoyed not having to wait."),
 ("", "Piggly Wiggly grew with astonishing speed. Saunders allowed other businessmen to open stores under the Piggly Wiggly name in return for a fee, an early example of franchising, and within a few years there were hundreds of stores across the United States. Saunders himself, however, did not remain in charge for long. In 1923, after some Piggly Wiggly stores in the north-east failed, speculators began selling the company's shares in the expectation that their price would fall. Saunders borrowed heavily to buy up shares and push the price back up. The plan went wrong, he was unable to repay his debts, and he lost control of the company. He later tried several new ventures, including a store in which goods were delivered to customers by machines, but none achieved the success of his first idea."),
 ("", "Self-service spread rapidly to other grocery chains, and in the 1930s it was combined with another idea, the very large store. In 1930, a former grocery manager named Michael Cullen opened a store called King Kullen in New York, selling a wide range of food at low prices in a large building with plenty of parking. It is often described as the first true supermarket. Supermarkets grew quickly during the 1930s, when the economic depression made low prices especially attractive, and they benefited from the growing number of families who owned cars and refrigerators, which allowed them to buy more food less often."),
 ("", "Other inventions followed. In 1937, a grocery store owner in Oklahoma City, Sylvan Goldman, noticed that customers stopped shopping when their baskets became too heavy. He designed a folding chair on wheels with two baskets attached, the first shopping cart. At first, customers were reluctant to use it. Men thought it made them look weak, and women said it reminded them of pushing a baby carriage. Goldman hired models to push the carts around his store, and they soon became accepted. Decades later, in 1974, a packet of chewing gum became the first product to be sold using a barcode scanner, in a supermarket in Ohio, allowing checkouts to work far more quickly."),
 ("", "Today, self-service is so normal that it is difficult to imagine shopping any other way, and many supermarkets now ask customers to scan and pack their own goods as well. Yet it all began with one man's idea of letting customers walk through a store and help themselves."),
], [
 group(TFNG, [
  tf("In traditional grocery stores, prices were always clearly displayed.", "FALSE", "'Prices were often not displayed.'", "প্রচলিত দোকানে দাম সবসময় লেখা থাকত: মিথ্যা।"),
  tf("Saunders explained the meaning of the name Piggly Wiggly in detail.", "FALSE", "'A name he never fully explained.'", "সন্ডার্স নামটির অর্থ বিস্তারিত ব্যাখ্যা করেন: মিথ্যা।"),
  tf("Customers in the first Piggly Wiggly followed a fixed path through the store.", "TRUE", "'Walked along a set route between shelves.'", "প্রথম পিগলি উইগলিতে ক্রেতারা নির্দিষ্ট পথে হাঁটতেন: সত্য।"),
  tf("Self-service made packaging less important to manufacturers.", "FALSE", "'Manufacturers soon began to pay more attention to the design of their packages.'", "আত্মসেবায় প্যাকেজিংয়ের গুরুত্ব কমে: মিথ্যা।"),
  tf("Saunders became wealthy again after losing Piggly Wiggly.", "NOT GIVEN", "His later ventures did not match his first success, but his later wealth is not discussed.", "পিগলি উইগলি হারানোর পর সন্ডার্স আবার ধনী হন কিনা: উল্লেখ নেই।"),
  tf("Car and refrigerator ownership helped supermarkets to grow.", "TRUE", "'They benefited from the growing number of families who owned cars and refrigerators.'", "গাড়ি ও ফ্রিজের মালিকানা সুপারমার্কেটের বৃদ্ধিতে সাহায্য করে: সত্য।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why could Piggly Wiggly offer lower prices?", ["It bought directly from farms.", "It needed fewer staff.", "It sold only its own brands.", "It paid no rent."], "B", "'Far fewer staff were needed, and the savings could be passed on in the form of lower prices.'", "কম কর্মী লাগায় দাম কম রাখা যায়।"),
  mcq("How did Saunders lose control of his company?", ["He sold it to Michael Cullen.", "A plan to push up the share price failed.", "His stores in Memphis closed.", "He retired."], "B", "'Saunders borrowed heavily to buy up shares... The plan went wrong... he lost control of the company.'", "শেয়ারের দাম বাড়ানোর পরিকল্পনা ব্যর্থ হয়।"),
  mcq("How did Goldman persuade customers to use shopping carts?", ["He gave them away free.", "He hired models to push them around the store.", "He banned baskets.", "He advertised on the radio."], "B", "'Goldman hired models to push the carts around his store.'", "মডেল দিয়ে কার্ট ঠেলিয়ে দেখান।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("The first Piggly Wiggly opened in the city of ___.", "Memphis", "'Opened a store in Memphis, Tennessee.'", "প্রথম পিগলি উইগলি মেমফিসে।"),
  gap("Letting others open stores under the same name for a fee is an early example of ___.", "franchising", "'An early example of franchising.'", "ফি নিয়ে একই নামে দোকান খুলতে দেওয়া ফ্র্যাঞ্চাইজিং।"),
  gap("King Kullen opened in ___.", "1930", "'In 1930... Michael Cullen opened a store called King Kullen.'", "কিং কুলেন ১৯৩০ সালে খোলে।"),
  gap("The first product sold with a barcode scanner was a packet of chewing ___.", "gum", "'A packet of chewing gum became the first product to be sold using a barcode scanner.'", "প্রথম বারকোডে বিক্রি চুইংগামের প্যাকেট।"),
 ]),
]),
]
