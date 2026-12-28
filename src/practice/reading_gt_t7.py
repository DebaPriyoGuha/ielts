from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Gyms in Northbridge", [
 ("A", "<b>PowerHouse Gym.</b> Open 24 hours, 7 days a week. Large weights area and cardio machines. No classes. $35 per month; no joining fee."),
 ("B", "<b>Northbridge Leisure Club.</b> Gym, 25-meter pool and sauna. Over 40 classes a week, including swimming lessons for children. $60 per month, plus a one-off joining fee of $50."),
 ("C", "<b>Fit Women Studio.</b> A friendly, women-only gym with small classes and personal trainers. Free childcare room in the mornings. $45 per month."),
 ("D", "<b>Pulse Cycling Studio.</b> High-energy indoor cycling classes only. Pay per class ($12) or buy 10 classes for $100. Book online; late cancellations are charged."),
 ("E", "<b>Community Fitness Center.</b> Run by the city council. Basic gym and outdoor running track. $20 per month; half price for students and people over 65."),
], [
 group("Look at the five gyms, A to E. For which gym are the following statements true? You may use any letter more than once.", [
  m("You can exercise there in the middle of the night.", "A", "'Open 24 hours, 7 days a week.'", "মাঝরাতেও ব্যায়াম করা যায়: A।"),
  m("There is an extra cost when you first join.", "B", "'A one-off joining fee of $50.'", "যোগদানের সময় অতিরিক্ত ফি: B।"),
  m("Parents can leave young children there while they train.", "C", "'Free childcare room in the mornings.'", "বাবা-মা শিশুদের রেখে ব্যায়াম করতে পারেন: C।"),
  m("You do not need a monthly membership.", "D", "'Pay per class ($12) or buy 10 classes.'", "মাসিক সদস্যপদ লাগে না: D।"),
  m("Older people can get a discount.", "E", "'Half price for students and people over 65.'", "বয়স্করা ছাড় পান: E।"),
  m("It has facilities for swimming.", "B", "'Gym, 25-meter pool and sauna.'", "সাঁতারের ব্যবস্থা আছে: B।"),
  m("It offers no group classes.", "A", "'No classes.'", "কোনো গ্রুপ ক্লাস নেই: A।"),
 ], options=[("A", "PowerHouse Gym"), ("B", "Northbridge Leisure Club"), ("C", "Fit Women Studio"), ("D", "Pulse Cycling Studio"), ("E", "Community Fitness Center")]),
]),
rpart("Section 1 (continued): Coastline Rail: Ticket Information", [
 ("", "Tickets can be bought online, from ticket machines at stations or from the ticket office. If a station has no ticket machine or office, you may buy a ticket from the conductor on the train without paying extra."),
 ("", "Off-peak tickets are cheaper and can be used on trains departing after 9.30 am on weekdays and at any time at weekends. Using an off-peak ticket on an earlier weekday train will result in a penalty fare."),
 ("", "Children under 5 travel free. Children aged 5 to 15 pay half the adult fare. A Family Card, costing $30 a year, gives 30% off adult fares and 60% off child fares when at least one adult travels with a child."),
 ("", "Bicycles may be taken on most trains free of charge, but space is limited and must be reserved on weekday trains between 7 and 9.30 am."),
 ("", "If your train is more than 30 minutes late, you can claim compensation online within 28 days. Keep your ticket, as you will need its number to make a claim."),
], [
 group(TFNG, [
  tf("Passengers always pay more when they buy a ticket on the train.", "FALSE", "At stations with no machine or office, passengers buy from the conductor 'without paying extra'.", "ট্রেনে টিকিট কিনলে সবসময় বেশি দিতে হয়: মিথ্যা।"),
  tf("An off-peak ticket can be used on a Saturday morning at 8 am.", "TRUE", "Off-peak tickets can be used 'at any time at weekends'.", "শনিবার সকাল ৮টায় অফ-পিক টিকিট চলে: সত্য।"),
  tf("A child aged 4 needs a ticket.", "FALSE", "'Children under 5 travel free.'", "৪ বছরের শিশুর টিকিট লাগে: মিথ্যা।"),
  tf("The Family Card can be used by a child traveling alone.", "FALSE", "Discounts apply 'when at least one adult travels with a child'.", "একা ভ্রমণকারী শিশু ফ্যামিলি কার্ড ব্যবহার করতে পারে: মিথ্যা।"),
  tf("Taking a bicycle on a train costs extra at weekends.", "FALSE", "Bicycles go 'free of charge' on most trains.", "সপ্তাহান্তে সাইকেল নিতে বাড়তি খরচ: মিথ্যা।"),
  tf("Compensation is paid for trains that are 15 minutes late.", "FALSE", "Only if the train is 'more than 30 minutes late'.", "১৫ মিনিট দেরিতে ক্ষতিপূরণ মেলে: মিথ্যা।"),
  tf("First-class tickets are available on all Coastline Rail trains.", "NOT GIVEN", "First-class tickets are not mentioned.", "সব ট্রেনে প্রথম শ্রেণির টিকিট আছে কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Dress Code at Fenwick Bank", [
 ("", "Staff who meet customers in branches must wear business clothing: a suit or a jacket with smart trousers or a skirt. Ties are optional. Your name badge must be worn and clearly visible at all times."),
 ("", "Staff who do not meet customers, including those in the call center and head office, may dress in 'smart casual' clothing. Clean jeans are acceptable, but sportswear, flip-flops and clothing with large slogans are not."),
 ("", "On Fridays, branch staff may also wear smart casual clothing, unless they have a meeting with a business client that day."),
 ("", "Religious and cultural dress, such as headscarves and turbans, is fully welcome in all roles. Staff who need to adapt their clothing for medical reasons should speak to Human Resources, who will agree a suitable arrangement."),
 ("", "Managers who believe an employee is not following the dress code should discuss it privately with them first. Repeated failure to follow the code may lead to formal action."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS from the text for each answer.", [
  gap("For branch staff who meet customers, wearing a tie is ___.", "optional", "'Ties are optional.'", "শাখার কর্মীদের জন্য টাই ঐচ্ছিক।"),
  gap("All branch staff must wear a visible ___.", "name badge", "'Your name badge must be worn and clearly visible.'", "সব শাখা কর্মীকে নাম ব্যাজ পরতে হবে।"),
  gap("Call center staff may wear clean ___.", "jeans", "'Clean jeans are acceptable.'", "কল সেন্টারের কর্মীরা পরিষ্কার জিন্স পরতে পারেন।"),
  gap("Branch staff can dress smart casual on Fridays unless they meet a ___ client.", "business", "'Unless they have a meeting with a business client.'", "ব্যবসায়িক ক্লায়েন্টের সাথে মিটিং না থাকলে শুক্রবার স্মার্ট ক্যাজুয়াল চলে।"),
  gap("For medical needs, staff should speak to ___.", "Human Resources", "'Should speak to Human Resources.'", "চিকিৎসাগত প্রয়োজনে মানবসম্পদ বিভাগের সাথে কথা বলতে হবে।"),
  gap("Managers should first discuss problems with the employee ___.", "privately", "'Should discuss it privately with them first.'", "ম্যানেজার প্রথমে কর্মীর সাথে একান্তে কথা বলবেন।"),
 ]),
]),
rpart("Section 2 (continued): Working from Home: Guidelines", [
 ("", "Employees may work from home for up to two days a week, with their manager's agreement. Tuesdays are team days, when everyone is expected to be in the office."),
 ("", "You must have a quiet space to work and a reliable internet connection. The company will lend you a laptop and a second screen; other equipment, such as a desk or chair, is your own responsibility."),
 ("", "Be available during core hours, from 10 am to 3 pm, and keep your online status up to date so colleagues know when you can be contacted."),
 ("", "Confidential documents must not be printed at home. Always lock your screen when you leave your computer, even for a short time."),
 ("", "Before you start working from home, complete the online safety checklist, which covers lighting, seating and taking regular breaks. The checklist must be repeated if you move house."),
], [
 group("Complete the notes below. Choose ONE WORD ONLY from the text for each answer.", [
  gap("Maximum home working: ___ days a week", ["two", "2"], "'Up to two days a week.'", "সপ্তাহে সর্বোচ্চ দুই দিন বাড়ি থেকে কাজ।"),
  gap("Everyone in the office on ___", "Tuesdays", "'Tuesdays are team days.'", "মঙ্গলবার সবাই অফিসে।"),
  gap("The company lends a laptop and a second ___", "screen", "'A laptop and a second screen.'", "কোম্পানি ল্যাপটপ ও দ্বিতীয় স্ক্রিন দেয়।"),
  gap("Desk and ___ are the employee's responsibility", "chair", "'Such as a desk or chair, is your own responsibility.'", "ডেস্ক ও চেয়ার কর্মীর নিজের দায়িত্ব।"),
  gap("Keep your online ___ up to date", "status", "'Keep your online status up to date.'", "অনলাইন স্ট্যাটাস হালনাগাদ রাখুন।"),
  gap("Never ___ confidential documents at home", "print", "'Confidential documents must not be printed at home.'", "বাড়িতে গোপন নথি প্রিন্ট করবেন না।"),
  gap("Repeat the safety checklist if you move ___", "house", "'The checklist must be repeated if you move house.'", "বাসা বদলালে নিরাপত্তা চেকলিস্ট আবার করতে হবে।"),
 ]),
]),
rpart("Section 3: The Birth of the Red Cross", [
 ("", "In June 1859, a Swiss businessman named Henry Dunant was traveling in northern Italy to meet the French emperor about a business matter. Near the town of Solferino, he arrived just after one of the bloodiest battles of the century, between the armies of France and Sardinia on one side and Austria on the other. Tens of thousands of soldiers lay dead or wounded, with almost no one to care for them."),
 ("", "Dunant was shocked. He organized local people, especially women from the nearby town of Castiglione, to bring water, food and bandages to the wounded, whatever side they had fought on. The volunteers' motto, 'Tutti fratelli', meaning 'all are brothers', expressed this idea of treating every wounded soldier equally."),
 ("", "Back in Geneva, Dunant wrote a short book, <i>A Memory of Solferino</i>, published in 1862. In it, he described the suffering he had seen and made two proposals: that every country should form groups of trained volunteers to help the wounded in war, and that governments should sign an agreement to protect these helpers and the wounded themselves."),
 ("", "The book was widely read, and in 1863 a committee of five Geneva citizens, including Dunant, founded what would become the International Committee of the Red Cross. The following year, twelve countries signed the first Geneva Convention, which required armies to care for wounded soldiers of every nationality and to respect medical workers marked with a red cross on a white background."),
 ("", "Dunant's own life took an unhappy turn. His business affairs failed, he went bankrupt in 1867, and he spent many years in poverty and obscurity. He was rediscovered by a journalist in the 1890s, and in 1901 he was awarded the first Nobel Peace Prize, which he shared with the French peace campaigner Frédéric Passy."),
 ("", "Today the International Red Cross and Red Crescent Movement includes national societies in almost every country in the world. The red crescent emblem, used mainly in Muslim-majority countries, was first adopted in the 1870s. Beyond war, the movement now helps people affected by natural disasters, disease outbreaks and other emergencies."),
], [
 group(TFNG, [
  tf("Dunant traveled to Italy to take part in the battle.", "FALSE", "He was traveling 'to meet the French emperor about a business matter'.", "ডুনান্ট যুদ্ধে অংশ নিতে ইতালি গিয়েছিলেন: মিথ্যা।"),
  tf("The volunteers at Castiglione helped only French soldiers.", "FALSE", "They helped the wounded 'whatever side they had fought on'.", "ক্যাস্তিলিওনের স্বেচ্ছাসেবকরা শুধু ফরাসি সৈন্যদের সাহায্য করেছিলেন: মিথ্যা।"),
  tf("'A Memory of Solferino' was published three years after the battle.", "TRUE", "The battle was in 1859 and the book was published in 1862.", "যুদ্ধের তিন বছর পর বইটি প্রকাশিত হয়: সত্য।"),
  tf("Twelve countries signed the first Geneva Convention.", "TRUE", "'Twelve countries signed the first Geneva Convention.'", "বারোটি দেশ প্রথম জেনেভা কনভেনশনে সই করে: সত্য।"),
  tf("Dunant became wealthy after founding the Red Cross.", "FALSE", "'He went bankrupt in 1867, and he spent many years in poverty.'", "রেড ক্রস প্রতিষ্ঠার পর ডুনান্ট ধনী হন: মিথ্যা।"),
  tf("Frédéric Passy was a member of the original Geneva committee.", "NOT GIVEN", "The passage names Passy only as co-winner of the Nobel Prize.", "পাসি মূল জেনেভা কমিটির সদস্য ছিলেন কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What does the motto 'Tutti fratelli' express?", ["loyalty to one's own army", "treating all wounded soldiers equally", "support for the French emperor", "the need for more doctors"], "B", "'Expressed this idea of treating every wounded soldier equally.'", "সব আহত সৈন্যকে সমানভাবে দেখার ধারণা।"),
  mcq("Which was one of Dunant's proposals?", ["Each country should form groups of trained volunteers.", "Armies should stop fighting in summer.", "Hospitals should be built near battlefields.", "Doctors should be paid more."], "A", "'Every country should form groups of trained volunteers to help the wounded.'", "প্রতিটি দেশে প্রশিক্ষিত স্বেচ্ছাসেবক দল গঠনের প্রস্তাব।"),
  mcq("How was Dunant rediscovered?", ["through his business partners", "by a journalist", "by the Nobel committee", "through his book's second edition"], "B", "'He was rediscovered by a journalist in the 1890s.'", "১৮৯০-এর দশকে এক সাংবাদিক তাঁকে খুঁজে পান।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("The battle took place near the town of ___.", "Solferino", "'Near the town of Solferino.'", "যুদ্ধ হয়েছিল সলফেরিনো শহরের কাছে।"),
  gap("The Red Cross committee was founded in ___.", "1863", "'In 1863 a committee of five Geneva citizens... founded...'", "রেড ক্রস কমিটি গঠিত হয় ১৮৬৩ সালে।"),
  gap("Dunant received the first Nobel Peace Prize in ___.", "1901", "'In 1901 he was awarded the first Nobel Peace Prize.'", "ডুনান্ট ১৯০১ সালে প্রথম নোবেল শান্তি পুরস্কার পান।"),
  gap("The red ___ emblem was first adopted in the 1870s.", "crescent", "'The red crescent emblem... was first adopted in the 1870s.'", "রেড ক্রিসেন্ট প্রতীক ১৮৭০-এর দশকে গৃহীত হয়।"),
 ]),
]),
]
