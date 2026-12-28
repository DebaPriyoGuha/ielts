from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Weekend Markets in Riverton", [
 ("A", "<b>Old Town Farmers' Market.</b> Saturdays, 8 am to 1 pm. Fruit, vegetables, cheese and bread, all from farms within 50 kilometers. Bring your own bags, as stallholders do not provide plastic ones."),
 ("B", "<b>Harbor Street Food Market.</b> Fridays and Saturdays, 5 pm to 11 pm. Over 40 food stalls from around the world, with live music on Saturday nights. Seating is limited, so arrive early."),
 ("C", "<b>Station Square Antiques Fair.</b> First Sunday of every month, 9 am to 4 pm. Furniture, jewelry, old books and records. Most traders accept cards, but some take cash only."),
 ("D", "<b>Green Park Crafts Market.</b> Sundays, 10 am to 5 pm, April to October only. Handmade gifts, pottery and clothing by local artists. Free face painting for children."),
 ("E", "<b>Riverside Flea Market.</b> Saturdays and Sundays, 7 am to 2 pm. Secondhand clothes, tools and household goods. Anyone can rent a table to sell their own items for $15 a day."),
], [
 group("Look at the five markets, A to E. For which market are the following statements true? You may use any letter more than once.", [
  m("It only takes place once a month.", "C", "'First Sunday of every month.'", "মাসে একবারই হয়: C।"),
  m("It is closed for part of the year.", "D", "'April to October only.'", "বছরের কিছু সময় বন্ধ থাকে: D।"),
  m("Members of the public can sell things there.", "E", "'Anyone can rent a table to sell their own items.'", "সাধারণ মানুষ জিনিস বিক্রি করতে পারে: E।"),
  m("It is open in the evening.", "B", "'5 pm to 11 pm.'", "সন্ধ্যায় খোলা থাকে: B।"),
  m("All the food is produced locally.", "A", "'All from farms within 50 kilometers.'", "সব খাবার স্থানীয়ভাবে উৎপাদিত: A।"),
  m("Visitors may need to bring money in notes and coins.", "C", "'Some take cash only.'", "নগদ টাকা আনতে হতে পারে: C।"),
  m("There is free entertainment for children.", "D", "'Free face painting for children.'", "শিশুদের জন্য বিনামূল্যে বিনোদন: D।"),
 ], options=[("A", "Old Town Farmers' Market"), ("B", "Harbor Street Food Market"), ("C", "Station Square Antiques Fair"), ("D", "Green Park Crafts Market"), ("E", "Riverside Flea Market")]),
]),
rpart("Section 1 (continued): CityBike: How the Scheme Works", [
 ("", "CityBike lets you rent a bicycle from any of our 120 docking stations across the city. To use the scheme, download the CityBike app and register with a credit or debit card. You must be at least 16 years old."),
 ("", "Choose between a pay-as-you-go plan, which costs $2 to unlock a bike plus 10 cents per minute, and an annual membership for $90, which includes unlimited rides of up to 45 minutes each."),
 ("", "When you finish your ride, return the bike to any docking station and wait for the green light, which confirms that it has been locked. If a station is full, the app will show you the nearest station with free spaces and give you an extra 15 minutes at no cost."),
 ("", "Helmets are not provided, but we strongly recommend wearing one. Bikes have lights that switch on automatically when you start riding."),
 ("", "If you notice a fault, report it in the app before you start your ride. Bikes not returned within 24 hours will be treated as stolen, and a charge of up to $500 may be made."),
], [
 group(TFNG, [
  tf("A 15-year-old can register for CityBike.", "FALSE", "'You must be at least 16 years old.'", "১৫ বছর বয়সী নিবন্ধন করতে পারে: মিথ্যা।"),
  tf("Pay-as-you-go riders pay a fee to unlock each bike.", "TRUE", "'Costs $2 to unlock a bike plus 10 cents per minute.'", "পে-অ্যাজ-ইউ-গো গ্রাহকরা প্রতিবার আনলক ফি দেন: সত্য।"),
  tf("Annual members can ride for as long as they like without extra charges.", "FALSE", "Membership includes rides 'of up to 45 minutes each'.", "বার্ষিক সদস্যরা যতক্ষণ খুশি বিনা খরচে চালাতে পারেন: মিথ্যা।"),
  tf("A green light shows that the bike has been locked correctly.", "TRUE", "'Wait for the green light, which confirms that it has been locked.'", "সবুজ আলো দেখায় সাইকেল ঠিকমতো লক হয়েছে: সত্য।"),
  tf("Riders are charged for the extra time needed to find a free station.", "FALSE", "The app gives 'an extra 15 minutes at no cost'.", "খালি স্টেশন খুঁজতে বাড়তি সময়ের জন্য টাকা লাগে: মিথ্যা।"),
  tf("Helmets can be borrowed at the larger docking stations.", "FALSE", "'Helmets are not provided.'", "বড় স্টেশনে হেলমেট ধার পাওয়া যায়: মিথ্যা।"),
  tf("Most CityBike users are commuters.", "NOT GIVEN", "Who uses the scheme most is not stated.", "বেশিরভাগ ব্যবহারকারী অফিসযাত্রী কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Setting Up Your IT Account", [
 ("", "On your first day, the IT service desk will give you a temporary password for your computer account. You must change it the first time you log in. Your new password must be at least 12 characters long and must not include your name."),
 ("", "For security, all staff use two-step verification. After entering your password, you will be asked to confirm your identity using the authenticator app on your work phone. If you do not have a work phone, a code can be sent to your personal mobile instead."),
 ("", "Your account gives you access to email, the shared drive and the staff website. Access to other systems, such as the finance or customer databases, must be requested by your line manager."),
 ("", "Never share your password with anyone, including IT staff, who will never ask for it. If you receive a suspicious email asking for your details, do not click any links; forward it to the security team and then delete it."),
 ("", "Files should be saved on the shared drive rather than on your computer, as the shared drive is backed up every night."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("The temporary password must be changed the first time you ___.", ["log in", "login", "log on"], "'You must change it the first time you log in.'", "প্রথমবার লগ ইন করেই অস্থায়ী পাসওয়ার্ড বদলাতে হবে।"),
  gap("New passwords need at least ___ characters.", ["12", "twelve"], "'At least 12 characters long.'", "নতুন পাসওয়ার্ডে কমপক্ষে ১২টি অক্ষর।"),
  gap("Staff confirm their identity with the ___ on their work phone.", "authenticator app", "'Using the authenticator app on your work phone.'", "কাজের ফোনের অথেন্টিকেটর অ্যাপ দিয়ে পরিচয় নিশ্চিত করতে হয়।"),
  gap("Access to the finance database must be requested by your ___.", "line manager", "'Must be requested by your line manager.'", "ফাইন্যান্স ডেটাবেসে প্রবেশের অনুরোধ করবেন লাইন ম্যানেজার।"),
  gap("Suspicious emails should be forwarded to the ___.", "security team", "'Forward it to the security team.'", "সন্দেহজনক ইমেইল সিকিউরিটি টিমে পাঠাতে হবে।"),
  gap("The shared drive is backed up every ___.", "night", "'The shared drive is backed up every night.'", "শেয়ার্ড ড্রাইভ প্রতি রাতে ব্যাকআপ হয়।"),
 ]),
]),
rpart("Section 2 (continued): Claiming Travel Expenses", [
 ("", "Staff traveling on company business can claim back reasonable costs. All trips must be approved by your manager before you book."),
 ("", "Train travel should be in standard class. First-class tickets are allowed only for journeys of more than three hours, or if they cost no more than a standard ticket."),
 ("", "If you use your own car, you can claim 45 cents per kilometer. Parking and road tolls can also be claimed, but parking fines cannot."),
 ("", "Hotels should be booked through the company's travel portal, which offers agreed rates. The maximum allowance for an evening meal is $40, and alcohol cannot be claimed."),
 ("", "Submit your claim within one month of the trip, attaching photographs of all receipts. Claims are paid with your monthly salary."),
], [
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("All trips need the manager's ___ before booking", "approval", "'Must be approved by your manager before you book.'", "বুকিংয়ের আগে ম্যানেজারের অনুমোদন লাগে।"),
  gap("Train travel should normally be in ___ class", "standard", "'Train travel should be in standard class.'", "ট্রেনে সাধারণত স্ট্যান্ডার্ড ক্লাসে যেতে হবে।"),
  gap("Own car: 45 cents per ___", "kilometer", "'You can claim 45 cents per kilometer.'", "নিজের গাড়ি: প্রতি কিলোমিটারে ৪৫ সেন্ট।"),
  gap("Parking ___ cannot be claimed", "fines", "'Parking fines cannot.'", "পার্কিং জরিমানা দাবি করা যায় না।"),
  gap("Book hotels through the travel ___", "portal", "'Through the company's travel portal.'", "হোটেল ট্রাভেল পোর্টালে বুক করতে হবে।"),
  gap("___ cannot be claimed with an evening meal", "Alcohol", "'Alcohol cannot be claimed.'", "রাতের খাবারের সাথে মদ দাবি করা যায় না।"),
  gap("Attach photographs of all ___", "receipts", "'Attaching photographs of all receipts.'", "সব রসিদের ছবি সংযুক্ত করুন।"),
 ]),
]),
rpart("Section 3: Reading with the Fingers", [
 ("", "Louis Braille was born in 1809 in a small town near Paris, the son of a leather worker. When he was three years old, he was playing in his father's workshop when a sharp tool slipped and injured his eye. The wound became infected, the infection spread to his other eye, and by the age of five he was completely blind."),
 ("", "At ten, Braille won a place at the Royal Institute for Blind Youth in Paris, one of the first schools of its kind. Students there learned to read from books printed with large raised letters. These books were heavy and expensive, and reading them was slow, because it was difficult to tell many of the letters apart by touch. Writing was almost impossible."),
 ("", "In 1821, a former army captain named Charles Barbier visited the school. He had developed a system called 'night writing', which used raised dots and dashes so that soldiers could read messages in the dark without using a light that might reveal their position. The army had rejected it as too complicated, but Barbier hoped it might help blind people."),
 ("", "Braille, then only twelve, immediately saw the value of raised dots, but also the weaknesses of Barbier's system, whose symbols used up to twelve dots and represented sounds rather than letters. Over the next three years, he simplified it into a code based on a cell of just six dots, arranged in two columns of three. Each letter could be felt with a single touch of the fingertip. He published his system in 1829."),
 ("", "Surprisingly, the school was slow to accept it. Some teachers, who were themselves sighted, preferred raised letters that they could read with their eyes, and for a time the new system was even banned. Students, however, continued to use it secretly. Braille, who became a teacher at the school, died of tuberculosis in 1852, aged 43. Two years later, his system was officially adopted in France, and it gradually spread around the world."),
 ("", "Today, braille is used in dozens of languages and for music and mathematics. Although audio books and screen readers have reduced its use, many blind people argue that braille remains essential for literacy, because it allows readers to understand spelling and punctuation in a way that listening alone does not."),
], [
 group(TFNG, [
  tf("Braille lost his sight in an accident at his father's workshop.", "TRUE", "A sharp tool injured his eye in his father's workshop, and he became blind after infection.", "বাবার কারখানায় দুর্ঘটনায় ব্রেইল দৃষ্টি হারান: সত্য।"),
  tf("Books with raised letters were cheap to produce.", "FALSE", "'These books were heavy and expensive.'", "উঁচু অক্ষরের বই তৈরি সস্তা ছিল: মিথ্যা।"),
  tf("The army adopted Barbier's night writing system.", "FALSE", "'The army had rejected it as too complicated.'", "সেনাবাহিনী বারবিয়ের পদ্ধতি গ্রহণ করেছিল: মিথ্যা।"),
  tf("Barbier and Braille later worked together on the new code.", "NOT GIVEN", "Whether they worked together later is not mentioned.", "বারবিয়ে ও ব্রেইল পরে একসাথে কাজ করেছিলেন কিনা: উল্লেখ নেই।"),
  tf("Each braille letter can be felt with one touch of a fingertip.", "TRUE", "'Each letter could be felt with a single touch of the fingertip.'", "প্রতিটি ব্রেইল অক্ষর আঙুলের এক স্পর্শে বোঝা যায়: সত্য।"),
  tf("Braille's system was immediately welcomed by all teachers at the school.", "FALSE", "'The school was slow to accept it... for a time the new system was even banned.'", "সব শিক্ষক তৎক্ষণাৎ পদ্ধতিটি গ্রহণ করেন: মিথ্যা।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why did Barbier develop night writing?", ["to help blind children", "so soldiers could read in the dark without a light", "to write music", "to save paper"], "B", "'So that soldiers could read messages in the dark without using a light.'", "যাতে সৈন্যরা আলো ছাড়া অন্ধকারে পড়তে পারে।"),
  mcq("What was one weakness of Barbier's system?", ["It used only two dots.", "Its symbols used up to twelve dots and represented sounds.", "It could not be read at night.", "It was printed in ink."], "B", "'Symbols used up to twelve dots and represented sounds rather than letters.'", "চিহ্নে বারোটি পর্যন্ত বিন্দু ও শব্দ, অক্ষর নয়।"),
  mcq("Why do many blind people say braille is still essential?", ["Audio books are too expensive.", "It helps readers understand spelling and punctuation.", "Screen readers are illegal.", "It is faster than listening."], "B", "'It allows readers to understand spelling and punctuation in a way that listening alone does not.'", "বানান ও যতিচিহ্ন বুঝতে ব্রেইল দরকার।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Braille's father was a ___ worker.", "leather", "'The son of a leather worker.'", "ব্রেইলের বাবা চামড়ার কারিগর ছিলেন।"),
  gap("Braille's code is based on a cell of ___ dots.", ["six", "6"], "'A cell of just six dots.'", "ব্রেইল কোড ছয় বিন্দুর ঘরে ভিত্তি করে।"),
  gap("He published his system in ___.", "1829", "'He published his system in 1829.'", "তিনি ১৮২৯ সালে পদ্ধতিটি প্রকাশ করেন।"),
  gap("Braille died of ___ in 1852.", "tuberculosis", "'Died of tuberculosis in 1852.'", "ব্রেইল ১৮৫২ সালে যক্ষ্মায় মারা যান।"),
 ]),
]),
]
