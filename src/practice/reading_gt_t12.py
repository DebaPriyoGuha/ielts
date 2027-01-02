from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Cinemas in Eastport", [
 ("A", "<b>The Regal.</b> Built in 1928 and recently restored, the Regal shows classic films on Sunday afternoons and new releases the rest of the week. It has one large screen with a balcony. Tickets $11, or $8 on Mondays. No online booking. Tickets are sold at the door only."),
 ("B", "<b>Starplex Eastport.</b> A twelve-screen multiplex in the Harbor Shopping Center, with the largest screen in the region and reclining seats in every screen. Tickets from $14. Free parking for three hours in the shopping center car park."),
 ("C", "<b>The Lantern.</b> A small independent cinema showing foreign-language and documentary films, all with English subtitles. Members ($40 a year) receive a $3 discount on every ticket. The café-bar serves drinks and light meals, which can be taken into the screen."),
 ("D", "<b>Moonlight Drive-In.</b> Watch films from your car on a giant outdoor screen, with the sound played through your car radio. Open Friday and Saturday nights, May to September. $25 per car, however many people are inside."),
 ("E", "<b>Parkview Family Cinema.</b> Films suitable for children, with special 'relaxed screenings' on the first Saturday of each month, when the lights are left partly on and the sound is turned down for children who find a normal cinema too loud. Tickets $7. Under-2s free."),
], [
 group("Look at the five cinemas, A to E. For which cinema are the following statements true? You may use any letter more than once.", [
  m("The price depends on the vehicle rather than the number of people.", "D", "'$25 per car, however many people are inside.'", "মানুষ নয়, গাড়ি অনুযায়ী দাম: D।"),
  m("Tickets cannot be bought in advance on the internet.", "A", "'No online booking. Tickets are sold at the door only.'", "অনলাইনে অগ্রিম টিকিট কেনা যায় না: A।"),
  m("Food can be eaten while watching the film.", "C", "'Light meals, which can be taken into the screen.'", "ছবি দেখার সময় খাওয়া যায়: C।"),
  m("Some screenings are adapted for children who are sensitive to noise.", "E", "'The sound is turned down for children who find a normal cinema too loud.'", "শব্দে সংবেদনশীল শিশুদের জন্য বিশেষ প্রদর্শনী: E।"),
  m("It is only open for part of the year.", "D", "'May to September.'", "বছরের কিছু সময় খোলা: D।"),
  m("Paying an annual fee makes tickets cheaper.", "C", "'Members ($40 a year) receive a $3 discount on every ticket.'", "বার্ষিক ফি দিলে টিকিট সস্তা: C।"),
  m("Older films are shown on one day of the week.", "A", "'Shows classic films on Sunday afternoons.'", "সপ্তাহে একদিন পুরনো ছবি: A।"),
 ], options=[("A", "The Regal"), ("B", "Starplex Eastport"), ("C", "The Lantern"), ("D", "Moonlight Drive-In"), ("E", "Parkview Family Cinema")]),
]),
rpart("Section 1 (continued): Using a Parcel Locker", [
 ("", "Parcel lockers let you collect deliveries at a time that suits you, instead of waiting at home. There are now more than 300 lockers across the city, in supermarkets, train stations and petrol stations. Most are available 24 hours a day, although lockers inside shops can only be used during opening hours."),
 ("", "When you order online, choose 'Deliver to a locker' at the checkout and select the location you prefer. Once your parcel has arrived, you will receive a text message and an email containing a six-digit code and a QR code. Enter the code on the locker screen, or scan the QR code, and the correct door will open."),
 ("", "Parcels are kept in the locker for three days. If you do not collect your parcel in this time, it will be returned to the sender, who may charge you for sending it again. Items larger than 60 cm by 40 cm, or heavier than 20 kg, cannot be sent to a locker."),
 ("", "You can also use lockers to return items. Print the returns label supplied by the retailer, attach it to the parcel and select 'Send' on the locker screen. There is no charge for this service, although some retailers charge their own returns fee."),
], [
 group(TFNG, [
  tf("All parcel lockers can be used at any time of the day or night.", "FALSE", "'Lockers inside shops can only be used during opening hours.'", "সব লকার দিনরাত যেকোনো সময় ব্যবহার করা যায়: মিথ্যা।"),
  tf("Customers are told by two methods when their parcel arrives.", "TRUE", "'You will receive a text message and an email.'", "দুইভাবে পার্সেল আসার খবর দেওয়া হয়: সত্য।"),
  tf("The locker door can be opened with a code or by scanning.", "TRUE", "'Enter the code on the locker screen, or scan the QR code.'", "কোড বা স্ক্যান করে দরজা খোলা যায়: সত্য।"),
  tf("Parcels are kept in the locker for one week.", "FALSE", "'Parcels are kept in the locker for three days.'", "পার্সেল এক সপ্তাহ লকারে থাকে: মিথ্যা।"),
  tf("Uncollected parcels are always sent again free of charge.", "FALSE", "The sender 'may charge you for sending it again'.", "না নেওয়া পার্সেল সবসময় বিনামূল্যে আবার পাঠানো হয়: মিথ্যা।"),
  tf("Most customers collect their parcels within a day.", "NOT GIVEN", "The text does not say how quickly most customers collect parcels.", "বেশিরভাগ গ্রাহক একদিনেই নেয় কিনা: উল্লেখ নেই।"),
  tf("Some retailers charge for returns even when a locker is used.", "TRUE", "'Some retailers charge their own returns fee.'", "কিছু বিক্রেতা ফেরতের জন্য টাকা নেয়: সত্য।"),
 ]),
]),
rpart("Section 2: Hot-Desking in Our New Office", [
 ("", "When we move to the new office in March, most staff will no longer have their own desk. Instead, we are introducing hot-desking, which means that you can sit at any free desk in your team's zone. Each zone has enough desks for about 80 percent of the team, as on an average day around a fifth of staff work from home or are visiting clients."),
 ("", "Desks can be booked up to two weeks ahead using the desk booking app. If you have not booked, you may use any desk that is shown as free on the screen at the entrance to your zone. Desks that are not occupied by 10 am will be released for others to use."),
 ("", "All desks have the same equipment, namely a monitor, a keyboard and a docking point for your laptop. Staff who need specialist equipment, such as an adjustable chair for medical reasons, will be given a permanent desk and should speak to the facilities team."),
 ("", "At the end of each day, please follow our clear desk policy. Remove all papers and personal items and store them in your personal locker. Confidential documents must be placed in the locked shredding bins, not in ordinary waste bins."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Each zone has desks for about ___ of the team.", ["80 percent", "80%"], "'Enough desks for about 80 percent of the team.'", "প্রতিটি জোনে দলের প্রায় ৮০ শতাংশের জন্য ডেস্ক।"),
  gap("Desks can be reserved up to ___ in advance.", "two weeks", "'Desks can be booked up to two weeks ahead.'", "দুই সপ্তাহ আগে ডেস্ক বুক করা যায়।"),
  gap("Unbooked staff should check the ___ at the zone entrance.", "screen", "'Any desk that is shown as free on the screen at the entrance to your zone.'", "জোনের প্রবেশপথের স্ক্রিন দেখতে হবে।"),
  gap("Empty desks are released at ___.", ["10 am", "10"], "'Desks that are not occupied by 10 am will be released.'", "সকাল ১০টার মধ্যে না বসলে ডেস্ক ছেড়ে দেওয়া হয়।"),
  gap("Staff needing special equipment should contact the ___.", "facilities team", "'Should speak to the facilities team.'", "বিশেষ সরঞ্জামের জন্য ফ্যাসিলিটিজ টিমের সাথে কথা বলুন।"),
  gap("Confidential papers go in the locked ___.", "shredding bins", "'Placed in the locked shredding bins.'", "গোপন কাগজ তালাবদ্ধ শ্রেডিং বিনে।"),
 ]),
]),
rpart("Section 2 (continued): The Staff Training Fund", [
 ("", "The company's training fund helps employees to develop skills that will be useful in their current role or in a future role within the company. Each employee can apply for up to $1,500 a year towards the cost of courses, exams and professional qualifications."),
 ("", "Applications should be made at least six weeks before the course starts, using the form on the staff website. Your application must be supported by your line manager, who will need to confirm that the course is relevant to your work."),
 ("", "The fund pays the course provider directly. It does not cover travel, accommodation or the cost of books, although you may be able to claim travel costs through the normal expenses system."),
 ("", "If you leave the company within one year of completing a course that cost more than $500, you will be asked to repay half of the cost. Courses that take place during working hours must be agreed with your manager so that your work can be covered."),
 ("", "After finishing the course, you will be asked to complete a short feedback form. This helps us to decide which courses to recommend to other staff."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Maximum support per employee: $___ a year", ["1,500", "1500"], "'Up to $1,500 a year.'", "বছরে সর্বোচ্চ ১৫০০ ডলার।"),
  gap("Apply at least ___ weeks before the course", ["six", "6"], "'At least six weeks before the course starts.'", "কোর্সের অন্তত ছয় সপ্তাহ আগে আবেদন।"),
  gap("The manager must confirm the course is ___ to your work", "relevant", "'Confirm that the course is relevant to your work.'", "কোর্সটি কাজের সাথে প্রাসঙ্গিক কিনা ম্যানেজার নিশ্চিত করবেন।"),
  gap("The fund does not pay for travel, accommodation or ___", "books", "'It does not cover travel, accommodation or the cost of books.'", "ভ্রমণ, থাকা বা বইয়ের খরচ দেওয়া হয় না।"),
  gap("Travel may be claimed through the normal ___ system", "expenses", "'Through the normal expenses system.'", "ভ্রমণ খরচ সাধারণ এক্সপেন্স ব্যবস্থায় দাবি করা যায়।"),
  gap("Leaving within a year after an expensive course: repay ___ the cost", "half", "'You will be asked to repay half of the cost.'", "এক বছরের মধ্যে চলে গেলে অর্ধেক ফেরত দিতে হবে।"),
  gap("After the course, complete a ___ form", "feedback", "'Complete a short feedback form.'", "কোর্স শেষে ফিডব্যাক ফর্ম পূরণ করুন।"),
 ]),
]),
rpart("Section 3: The Great Stink", [
 ("", "In the summer of 1858, London experienced one of the hottest Junes on record. The River Thames, which ran through the heart of the city, had for decades received the waste of more than two million people, and as the water level fell and the temperature rose, the smell became unbearable. Newspapers called it 'the Great Stink'. In the Houses of Parliament, which stand beside the river, curtains were soaked in chemicals in an attempt to block out the smell, and members of Parliament considered moving their work out of London altogether."),
 ("", "The problem had been growing for years. In the early nineteenth century, most London homes had cesspits, holes in the ground where human waste collected until it was removed by workers known as night-soil men. As the population grew, and as flushing toilets became more popular among those who could afford them, the cesspits overflowed. In the 1840s, the authorities decided to connect homes to the existing sewers, which had been built mainly to carry rainwater. The sewers emptied directly into the Thames, the same river from which many Londoners took their drinking water."),
 ("", "At the time, most doctors believed that diseases such as cholera were spread by 'miasma', or bad air, rising from rotting material. London suffered several severe outbreaks of cholera in this period, including one in 1848 and 1849 that killed more than ten thousand people. In 1854, a doctor named John Snow studied an outbreak in the Soho district and showed that most of the victims had drawn water from a single public pump in Broad Street. He argued that cholera was carried in contaminated water, not in the air. His ideas were not widely accepted for many years, but the smell of 1858 achieved what his evidence had not. It persuaded Parliament to act."),
 ("", "Within weeks, a law was passed giving the Metropolitan Board of Works the power and the money to build a new sewer system. The board's chief engineer, Joseph Bazalgette, had already prepared a plan. His solution was to build large intercepting sewers running parallel to the river, which would collect waste from the older sewers before it reached the Thames and carry it east, downstream of the city. There, at two outfalls, it was stored and released into the river on the outgoing tide, so that it would be carried out to sea."),
 ("", "The scale of the work was enormous. Bazalgette's system included around 130 kilometers of main intercepting sewers and more than 1,700 kilometers of smaller street sewers, built largely by hand from hundreds of millions of bricks. Because much of London is flat, the waste could not flow by gravity alone, so great pumping stations were built, with steam engines housed in decorated buildings that looked more like churches than factories. Along parts of the river, the sewers were built inside new embankments, which also provided roads and public gardens and narrowed the river, making it flow faster."),
 ("", "Bazalgette is also remembered for his foresight. When calculating the size of the pipes, he worked out the diameter needed for the population of the time and then doubled it. This decision meant that the system was able to cope with London's growth for well over a century. The main network was largely complete by the mid-1870s. The last serious cholera outbreak in London, in 1866, was concentrated in an eastern area that had not yet been connected to the new system."),
 ("", "Bazalgette's sewers are still in use today, but London's population is now about three times larger than it was in 1858. After heavy rain, the old system often overflows, and millions of tons of untreated waste still enter the Thames each year. To solve this, a new tunnel, about 25 kilometers long and running deep beneath the river, was built in the 2010s and 2020s to capture these overflows. More than a century and a half after the Great Stink, London is still dealing with its consequences."),
], [
 group(TFNG, [
  tf("Members of Parliament thought about leaving London because of the smell.", "TRUE", "'Members of Parliament considered moving their work out of London altogether.'", "দুর্গন্ধের কারণে সাংসদরা লন্ডন ছাড়ার কথা ভেবেছিলেন: সত্য।"),
  tf("London's old sewers were originally designed to carry human waste.", "FALSE", "They 'had been built mainly to carry rainwater'.", "পুরোনো নর্দমা মানববর্জ্যের জন্য তৈরি হয়েছিল: মিথ্যা।"),
  tf("John Snow's ideas were quickly accepted by other doctors.", "FALSE", "'His ideas were not widely accepted for many years.'", "জন স্নোর ধারণা দ্রুত গৃহীত হয়: মিথ্যা।"),
  tf("Bazalgette was paid a large bonus for completing the sewers.", "NOT GIVEN", "Nothing is said about Bazalgette's pay.", "বাজালজেট বড় বোনাস পেয়েছিলেন কিনা: উল্লেখ নেই।"),
  tf("The cholera outbreak of 1866 mainly affected an area without the new sewers.", "TRUE", "'Concentrated in an eastern area that had not yet been connected to the new system.'", "১৮৬৬ সালের কলেরা নতুন নর্দমাহীন এলাকায় বেশি হয়: সত্য।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What made the cesspits overflow?", ["a lack of night-soil men", "population growth and more flushing toilets", "heavy rain", "new laws"], "B", "'As the population grew, and as flushing toilets became more popular... the cesspits overflowed.'", "জনসংখ্যা বৃদ্ধি ও ফ্লাশ টয়লেটের কারণে।"),
  mcq("What did John Snow show in 1854?", ["Cholera was caused by bad air.", "Most victims had used water from one pump.", "The Thames was safe to drink.", "Cholera only affected poor areas."], "B", "'Most of the victims had drawn water from a single public pump in Broad Street.'", "বেশিরভাগ রোগী একটি পাম্পের পানি খেয়েছিল।"),
  mcq("Why was waste released into the river on the outgoing tide?", ["to carry it out to sea", "to clean the pumping stations", "to reduce the smell in Parliament", "to test the new sewers"], "A", "'Released into the river on the outgoing tide, so that it would be carried out to sea.'", "ভাটার সময় ছাড়লে বর্জ্য সমুদ্রে চলে যায়।"),
  mcq("Why did London need pumping stations?", ["The sewers were too narrow.", "The land is too flat for gravity alone.", "The river flowed too fast.", "Steam engines were cheap."], "B", "'Because much of London is flat, the waste could not flow by gravity alone.'", "লন্ডন সমতল বলে শুধু ঢালে বর্জ্য সরে না।"),
 ]),
 group("Complete the sentences below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Most doctors believed cholera spread through ___, or bad air.", "miasma", "'Spread by \"miasma\", or bad air.'", "ডাক্তাররা ভাবতেন কলেরা দূষিত বাতাসে (মিয়াজমা) ছড়ায়।"),
  gap("Bazalgette's intercepting sewers ran ___ to the river.", "parallel", "'Large intercepting sewers running parallel to the river.'", "ইন্টারসেপ্টিং নর্দমা নদীর সমান্তরালে।"),
  gap("The new embankments also provided roads and public ___.", "gardens", "'Which also provided roads and public gardens.'", "বাঁধ রাস্তা ও পাবলিক বাগানও দিয়েছে।"),
  gap("Bazalgette ___ the pipe size needed for the population of his time.", "doubled", "'Worked out the diameter needed... and then doubled it.'", "তিনি পাইপের মাপ দ্বিগুণ করেছিলেন।"),
 ]),
]),
]
