from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Summer Camps for Children", [
 ("A", "<b>Adventure Valley.</b> A week of outdoor activities including kayaking, rock climbing and camping under the stars. For ages 11 to 15. Children sleep in tents and help to cook meals on an open fire. $420 per week, including all meals and equipment."),
 ("B", "<b>Little Scientists.</b> Daytime camp for ages 6 to 10, with experiments, building robots and making slime. Runs Monday to Friday, 9 am to 3 pm, at Northside School. Children should bring a packed lunch. $180 per week. Early drop-off from 8 am is available for an extra $20."),
 ("C", "<b>Stage Stars.</b> Two-week drama camp for ages 8 to 16, ending with a performance of a musical for families and friends. No previous experience needed, but children must attend every day. $350 for two weeks."),
 ("D", "<b>Kickstart Sports.</b> Football, basketball, tennis and swimming for ages 7 to 14. Children can book individual days ($35) or a full week ($150). Coaches are all qualified, and a first aider is present at all times."),
 ("E", "<b>Creative Corner.</b> Art, pottery and photography for ages 9 to 13, led by local artists. Half-day sessions, mornings only. All materials are provided, and children take home everything they make. $25 per session."),
], [
 group("Look at the five camps, A to E. For which camp are the following statements true? You may use any letter more than once.", [
  m("Children stay overnight.", "A", "'Children sleep in tents.'", "শিশুরা রাতে থাকে: A।"),
  m("Children must bring their own food.", "B", "'Children should bring a packed lunch.'", "নিজের খাবার আনতে হয়: B।"),
  m("There is an extra charge for arriving early.", "B", "'Early drop-off from 8 am is available for an extra $20.'", "আগে আসতে বাড়তি খরচ: B।"),
  m("Parents can watch a show at the end.", "C", "'Ending with a performance of a musical for families and friends.'", "শেষে পরিবার অনুষ্ঠান দেখতে পারে: C।"),
  m("It is possible to book for a single day.", "D", "'Children can book individual days ($35).'", "এক দিনের জন্য বুক করা যায়: D।"),
  m("Children keep the things they create.", "E", "'Children take home everything they make.'", "শিশুরা নিজেদের বানানো জিনিস নিয়ে যায়: E।"),
  m("Children are expected not to miss any days.", "C", "'Children must attend every day.'", "কোনো দিন বাদ দেওয়া যাবে না: C।"),
 ], options=[("A", "Adventure Valley"), ("B", "Little Scientists"), ("C", "Stage Stars"), ("D", "Kickstart Sports"), ("E", "Creative Corner")]),
]),
rpart("Section 1 (continued): Planned Interruption to Your Water Supply", [
 ("", "To allow us to connect a new water main, the water supply to homes on Elm Grove, Park Avenue and the northern end of Church Street will be turned off on Wednesday 10 July between 9 am and 4 pm."),
 ("", "We recommend that you fill containers with enough drinking water for the day before 9 am. Please do not use your washing machine or dishwasher while the supply is off. If you have a hot water tank, it should be safe to use, but we advise turning off your boiler if it is a combination boiler, which heats water directly from the main supply."),
 ("", "When the supply is restored, the water may look cloudy or slightly brown for a short time. This is caused by tiny air bubbles or by sediment disturbed in the pipes and is not harmful. Run the cold tap in your kitchen until the water is clear, which usually takes a few minutes."),
 ("", "Customers who are registered on our Priority Services list, for example because of a medical condition that requires water, will be contacted by phone before the work and offered bottled water delivered to their door. If you think you should be on the list, call our customer line."),
 ("", "If the work is canceled because of bad weather, we will put a notice through your door at least 24 hours in advance."),
], [
 group(TFNG, [
  tf("The water will be off for the whole of 10 July.", "FALSE", "Only 'between 9 am and 4 pm'.", "১০ জুলাই সারা দিন পানি বন্ধ থাকবে: মিথ্যা।"),
  tf("Residents should store drinking water before the work starts.", "TRUE", "'Fill containers with enough drinking water for the day before 9 am.'", "কাজ শুরুর আগে পানি জমিয়ে রাখা উচিত: সত্য।"),
  tf("Residents with combination boilers are advised to switch them off.", "TRUE", "'We advise turning off your boiler if it is a combination boiler.'", "কম্বিনেশন বয়লার বন্ধ রাখার পরামর্শ: সত্য।"),
  tf("Cloudy water after the supply returns is a health risk.", "FALSE", "'Is not harmful.'", "পরে ঘোলা পানি স্বাস্থ্যঝুঁকি: মিথ্যা।"),
  tf("Residents should run the hot tap until the water is clear.", "FALSE", "'Run the cold tap in your kitchen.'", "গরম পানির কল চালাতে হবে: মিথ্যা।"),
  tf("Priority customers will be sent a letter about the work.", "FALSE", "They 'will be contacted by phone'.", "অগ্রাধিকার গ্রাহকদের চিঠি পাঠানো হবে: মিথ্যা।"),
  tf("The new water main will reduce water bills.", "NOT GIVEN", "Bills are not mentioned.", "নতুন পাইপে পানির বিল কমবে কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Our Company Volunteering Day", [
 ("", "Every employee is entitled to one paid volunteering day each year, which can be used to support a charity or community project of their choice. The aim is to help local communities while giving staff the chance to develop new skills and to work with colleagues from other departments."),
 ("", "You can volunteer on your own or as part of a team. Each spring, the Community Team organizes group projects, such as painting a school, clearing a nature reserve or helping at a food bank. Places on these projects are limited and are allocated on a first-come, first-served basis, so sign up early on the staff website."),
 ("", "If you prefer to arrange your own volunteering, the organization must be a registered charity or a community group based in the area where you work. Political organizations are not eligible. Please agree the date with your manager at least four weeks in advance and complete the volunteering request form."),
 ("", "The volunteering day cannot be carried over to the following year, and it cannot be taken as extra holiday. After your day, we would be grateful if you could send a short description and, if possible, a photograph to the Community Team, so that we can share stories in the monthly staff newsletter."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Employees get one ___ volunteering day each year.", "paid", "'One paid volunteering day each year.'", "প্রতি বছর এক দিনের সবেতন স্বেচ্ছাসেবা।"),
  gap("Group projects are organized by the ___.", "Community Team", "'The Community Team organizes group projects.'", "কমিউনিটি টিম গ্রুপ প্রকল্প আয়োজন করে।"),
  gap("Group project places are given on a first-come, ___ basis.", "first-served", "'On a first-come, first-served basis.'", "আগে এলে আগে পাবেন ভিত্তিতে।"),
  gap("Organizations chosen by staff must be a registered charity or a ___.", "community group", "'A registered charity or a community group based in the area.'", "নিবন্ধিত দাতব্য বা কমিউনিটি গ্রুপ হতে হবে।"),
  gap("The date must be agreed with a manager ___ in advance.", ["four weeks", "4 weeks"], "'At least four weeks in advance.'", "চার সপ্তাহ আগে তারিখ ঠিক করতে হবে।"),
  gap("Volunteering stories may appear in the monthly ___.", ["staff newsletter", "newsletter"], "'Share stories in the monthly staff newsletter.'", "মাসিক স্টাফ নিউজলেটারে গল্প প্রকাশ।"),
 ]),
]),
rpart("Section 2 (continued): Guidelines for a Greener Office", [
 ("", "As part of our commitment to reducing our environmental impact, we ask all staff to follow these guidelines in the office."),
 ("", "Please print only when it is really necessary. Printers are set to print on both sides of the paper by default, and documents are only released when you swipe your staff card at the printer, which prevents forgotten printouts from being wasted."),
 ("", "Waste must be sorted into the correct bins, which are located in the kitchen areas. Blue bins are for paper and card, yellow for plastic and cans, and brown for food waste. General waste bins are only for items that cannot be recycled. Batteries and old electronic items should be taken to the collection point at reception."),
 ("", "Lights in meeting rooms switch off automatically when the room is empty, but please switch off computer screens at the end of the day. Heating and air conditioning are controlled centrally. If you are too hot or cold, contact the facilities team rather than opening windows."),
 ("", "Disposable cups are no longer provided. Every employee has been given a reusable cup, and replacements can be bought from the staff restaurant for $5. Staff who cycle to work can use the secure bike storage in the basement, which also has showers."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Printers print on both ___ of the paper", "sides", "'Print on both sides of the paper by default.'", "প্রিন্টার কাগজের দুই পাশে ছাপে।"),
  gap("Documents are printed after you swipe your staff ___", "card", "'When you swipe your staff card at the printer.'", "স্টাফ কার্ড সোয়াইপ করলে প্রিন্ট হয়।"),
  gap("Yellow bins: plastic and ___", "cans", "'Yellow for plastic and cans.'", "হলুদ বিনে প্লাস্টিক ও ক্যান।"),
  gap("Batteries go to the collection point at ___", "reception", "'Taken to the collection point at reception.'", "ব্যাটারি রিসেপশনের সংগ্রহস্থলে।"),
  gap("Switch off computer ___ at the end of the day", "screens", "'Please switch off computer screens at the end of the day.'", "দিন শেষে কম্পিউটার স্ক্রিন বন্ধ করুন।"),
  gap("If too hot or cold, contact the ___ team", "facilities", "'Contact the facilities team rather than opening windows.'", "গরম বা ঠান্ডা লাগলে ফ্যাসিলিটিজ টিম।"),
  gap("Replacement reusable cups cost $___", ["5", "five"], "'Replacements can be bought from the staff restaurant for $5.'", "নতুন কাপ ৫ ডলার।"),
 ]),
]),
rpart("Section 3: A Short History of Fireworks", [
 ("", "Fireworks light up the sky at celebrations all over the world, from New Year's Eve to national holidays and religious festivals. Their history stretches back more than a thousand years, to China, and it is closely connected with one of the most important inventions in human history, gunpowder."),
 ("", "Even before gunpowder existed, people in China made loud bangs to celebrate special occasions and, according to tradition, to frighten away evil spirits. They did this by throwing pieces of green bamboo onto a fire. As the bamboo heated, the air and moisture trapped inside its hollow sections expanded until the stem burst with a loud crack. These were, in a sense, the first firecrackers."),
 ("", "Gunpowder itself was probably discovered in the ninth century by Chinese alchemists, who were experimenting with various substances in the hope of finding a medicine that would give eternal life. One of their mixtures, made from saltpeter, charcoal and sulfur, burned with a sudden flash and a great deal of smoke. Within a few centuries, gunpowder was being packed into bamboo tubes and paper cases to make firecrackers, and it was also used by the military in weapons such as fire arrows and, later, early guns and rockets. By the time of the Song dynasty, which ruled from the tenth to the thirteenth century, elaborate firework displays were a popular part of public celebrations, and there were specialist firework makers in the cities."),
 ("", "Knowledge of gunpowder spread westwards, probably along trade routes, reaching the Islamic world and then Europe by the thirteenth century. In Europe, fireworks became particularly popular during the Renaissance. Italian makers, in particular, developed new techniques, including shells that were fired into the air and exploded at a height, producing the kind of aerial display we know today. Kings and princes used fireworks to celebrate victories, weddings and coronations, and to impress their subjects and rivals with their wealth. Many royal courts employed their own firework masters."),
 ("", "One famous display took place in London in 1749, to celebrate the end of a European war. The composer George Frideric Handel was asked to write music for the occasion, and his Music for the Royal Fireworks was performed in public at a rehearsal a few days earlier, attracting a crowd of thousands. The display itself was less successful, as part of the huge wooden building constructed for the event caught fire. Handel's music, however, remains popular today."),
 ("", "For most of their history, fireworks produced only a limited range of colors, mainly orange and gold, from burning charcoal and iron. The bright colors we see today became possible only in the nineteenth century, as a result of advances in chemistry. Firework makers discovered that adding certain metal compounds produced specific colors when heated. Strontium gives red, barium green, sodium yellow and copper blue. They also began to use new chemicals that burned at higher temperatures, which made the colors far more intense. Blue remains the most difficult color to produce, because the copper compounds that create it are destroyed if the temperature is too high."),
 ("", "Today, fireworks are a large international industry, and much of the world's production still takes place in China. However, they are also increasingly controversial. Every year, fireworks cause injuries, particularly among people who use them at home. The loud bangs can frighten pets, farm animals and wildlife, and the smoke contributes to air pollution, especially when many fireworks are set off at the same time in cities. Some places have introduced restrictions on the sale and use of fireworks by the public, and a growing number of events now use displays of lights carried by hundreds of small drones, which are silent and produce no smoke. Yet for many people, nothing can quite replace the excitement of a traditional firework display."),
], [
 group(TFNG, [
  tf("The first firecrackers in China were made from bamboo.", "TRUE", "'Throwing pieces of green bamboo onto a fire... These were, in a sense, the first firecrackers.'", "চীনের প্রথম পটকা বাঁশ দিয়ে: সত্য।"),
  tf("Chinese alchemists were trying to invent a weapon when they discovered gunpowder.", "FALSE", "They were seeking 'a medicine that would give eternal life'.", "রসায়নবিদরা অস্ত্র বানাতে চেয়েছিলেন: মিথ্যা।"),
  tf("There were professional firework makers in Chinese cities during the Song dynasty.", "TRUE", "'There were specialist firework makers in the cities.'", "সং রাজবংশে পেশাদার আতশবাজি নির্মাতা ছিল: সত্য।"),
  tf("Italian makers developed fireworks that exploded in the air.", "TRUE", "'Shells that were fired into the air and exploded at a height.'", "ইতালীয় নির্মাতারা আকাশে বিস্ফোরিত আতশবাজি তৈরি করেন: সত্য।"),
  tf("Handel was paid a large fee for his fireworks music.", "NOT GIVEN", "Handel's payment is not mentioned.", "হ্যান্ডেল বড় অঙ্কের পারিশ্রমিক পান কিনা: উল্লেখ নেই।"),
  tf("The 1749 fireworks display went exactly as planned.", "FALSE", "'The display itself was less successful, as part of the huge wooden building... caught fire.'", "১৭৪৯ সালের প্রদর্শনী পরিকল্পনামতো হয়: মিথ্যা।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What caused bamboo to burst in a fire?", ["gunpowder inside it", "expanding air and moisture in its hollow sections", "chemicals added to it", "its green color"], "B", "'The air and moisture trapped inside its hollow sections expanded until the stem burst.'", "ফাঁপা অংশের বাতাস ও আর্দ্রতা প্রসারিত হয়।"),
  mcq("Why is blue the hardest color to produce?", ["Copper is very expensive.", "Its copper compounds are destroyed at high temperatures.", "It needs strontium and barium together.", "It cannot be seen at night."], "B", "'The copper compounds that create it are destroyed if the temperature is too high.'", "বেশি তাপে তামার যৌগ নষ্ট হয়।"),
  mcq("What advantage do drone displays have over fireworks?", ["They are cheaper.", "They are silent and produce no smoke.", "They last longer.", "They are more colorful."], "B", "'Which are silent and produce no smoke.'", "ড্রোন প্রদর্শনী নিঃশব্দ ও ধোঁয়াহীন।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Gunpowder was made from saltpeter, charcoal and ___.", "sulfur", "'Made from saltpeter, charcoal and sulfur.'", "বারুদ সোরা, কাঠকয়লা ও গন্ধক দিয়ে তৈরি।"),
  gap("Gunpowder reached Europe by the ___ century.", "thirteenth", "'Reaching the Islamic world and then Europe by the thirteenth century.'", "তেরো শতকের মধ্যে বারুদ ইউরোপে পৌঁছায়।"),
  gap("Handel's music was first performed in public at a ___.", "rehearsal", "'Was performed in public at a rehearsal a few days earlier.'", "হ্যান্ডেলের সংগীত প্রথম মহড়ায় পরিবেশিত হয়।"),
  gap("Adding strontium to fireworks produces the color ___.", "red", "'Strontium gives red.'", "স্ট্রনশিয়াম লাল রং দেয়।"),
 ]),
]),
]
