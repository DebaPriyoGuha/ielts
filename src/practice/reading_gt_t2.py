from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Flats to Rent", [
 ("A", "<b>Park View, 2 bedrooms.</b> Bright second-floor flat overlooking the park. Fully furnished, new kitchen. £950 per month, bills not included. Sorry, no pets. Available from 1 September."),
 ("B", "<b>City Center Studio.</b> Compact studio, ideal for a single professional. Two minutes from the main station. £780 per month including electricity, water and internet. Available now."),
 ("C", "<b>Garden Flat, 1 bedroom.</b> Ground-floor flat with its own private garden. Unfurnished. Pets considered. £820 per month. Twenty minutes by bus from the center."),
 ("D", "<b>Riverside Apartment, 3 bedrooms.</b> Modern top-floor apartment with lift and balcony. Parking space included. £1,400 per month. Suitable for a family or sharers. Minimum contract 12 months."),
 ("E", "<b>Student House Share.</b> Room in a friendly five-person house near the university. Shared kitchen and bathroom. £450 per month including all bills. Students only."),
], [
 group("Look at the five advertisements, A to E. For which flat are the following statements true? You may use any letter more than once.", [
  m("It is very close to a railway station.", "B", "'Two minutes from the main station.'", "রেলস্টেশনের খুব কাছে: B।"),
  m("Tenants may be able to keep an animal.", "C", "'Pets considered.' A says 'no pets'.", "পোষা প্রাণী রাখা যেতে পারে: C।"),
  m("It is only available to people studying.", "E", "'Students only.'", "শুধু শিক্ষার্থীদের জন্য: E।"),
  m("A place to park a car is provided.", "D", "'Parking space included.'", "গাড়ি রাখার জায়গা আছে: D।"),
  m("Tenants cannot move in immediately.", "A", "'Available from 1 September.'", "এখনই ওঠা যাবে না: A।"),
  m("Tenants must sign up for at least one year.", "D", "'Minimum contract 12 months.'", "কমপক্ষে এক বছরের চুক্তি: D।"),
  m("Tenants would need to provide their own furniture.", "C", "'Unfurnished.'", "নিজের আসবাব আনতে হবে: C।"),
 ], options=[("A", "Park View"), ("B", "City Center Studio"), ("C", "Garden Flat"), ("D", "Riverside Apartment"), ("E", "Student House Share")]),
]),
rpart("Section 1 (continued): Your New Travel Card", [
 ("", "The new Metro Travel Card replaces all paper bus and tram tickets from 1 March. You can use it on all buses and trams in the city, but not on regional trains, which still require a separate ticket."),
 ("", "Cards cost £3 and can be bought at any newsagent displaying the Metro sign, or online. You can add money to your card at ticket machines, online or using the Metro app. The maximum balance on a card is £100."),
 ("", "Each time you travel, touch your card on the reader when you board. You do not need to touch out when you leave. The fare for a single journey is £1.80, and the card automatically limits what you pay in a day to £5, however many journeys you make."),
 ("", "If your card is lost or stolen, report it immediately. If you have registered your card online, we can cancel it and transfer your remaining balance to a new card. Unregistered cards cannot be replaced."),
 ("", "Children under five travel free. Students and people over 65 can apply for a discount card, which gives half-price travel, by bringing proof of age or student status to the Metro office."),
], [
 group(TFNG, [
  tf("The travel card can be used on regional trains.", "FALSE", "'But not on regional trains, which still require a separate ticket.'", "ট্রাভেল কার্ড আঞ্চলিক ট্রেনে চলে: মিথ্যা।"),
  tf("Travel cards are sold in some shops.", "TRUE", "'At any newsagent displaying the Metro sign.'", "কিছু দোকানে কার্ড পাওয়া যায়: সত্য।"),
  tf("A card can hold up to £100.", "TRUE", "'The maximum balance on a card is £100.'", "কার্ডে সর্বোচ্চ 100 পাউন্ড রাখা যায়: সত্য।"),
  tf("Passengers must touch their card when they get off.", "FALSE", "'You do not need to touch out when you leave.'", "নামার সময় কার্ড ছোঁয়াতে হবে: মিথ্যা।"),
  tf("Nobody pays more than £5 a day for travel with the card.", "TRUE", "'Limits what you pay in a day to £5, however many journeys you make.'", "দিনে 5 পাউন্ডের বেশি খরচ হবে না: সত্য।"),
  tf("Lost unregistered cards can be replaced for a fee.", "FALSE", "'Unregistered cards cannot be replaced.'", "নিবন্ধনহীন হারানো কার্ড ফি দিয়ে বদলানো যায়: মিথ্যা।"),
  tf("Discount cards are sent by post.", "NOT GIVEN", "Applicants bring proof to the office; how the card is delivered is not stated.", "ছাড়ের কার্ড ডাকে পাঠানো হয় কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: Working From Home: Staff Guidelines", [
 ("", "<b>Who can work from home?</b> Staff may work from home for up to two days a week, provided their role allows it and their manager agrees. New employees must complete a probation period of three months in the office before they can apply."),
 ("", "<b>Your workspace.</b> You must have a suitable place to work, with a proper desk and chair. The company will provide a laptop, a monitor and a keyboard. If you need other equipment, such as a footrest, speak to the facilities team. You must not let other members of your household use company equipment."),
 ("", "<b>Being available.</b> When working from home, you are expected to be available during core hours, 10 am to 3 pm, and to respond to messages within one hour during that time. Keep your online calendar up to date so colleagues know when you are in meetings."),
 ("", "<b>Security.</b> Always connect to the company network through the VPN. Do not print confidential documents at home, and lock your screen whenever you leave your desk, even for a short time. Report any lost or stolen equipment to the IT helpdesk immediately."),
 ("", "<b>Costs.</b> The company pays a monthly allowance of £20 towards heating and electricity for staff who work from home at least one day a week. Internet costs are not covered."),
 ("", "<b>Wellbeing.</b> Working alone can be isolating. Take regular breaks away from the screen, and try to have at least one video call with your team each week. If you feel you are struggling, the employee support line is available 24 hours a day."),
], [
 group("Complete the sentences below. Choose NO MORE THAN THREE WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Staff can work from home for a maximum of ___ a week.", ["two days", "2 days"], "'Up to two days a week.'", "সপ্তাহে সর্বোচ্চ দুই দিন বাড়ি থেকে কাজ।"),
  gap("New staff must first complete a ___ in the office.", ["probation period", "probation"], "'Must complete a probation period of three months in the office.'", "নতুন কর্মীকে প্রথমে অফিসে প্রবেশন মেয়াদ শেষ করতে হবে।"),
  gap("Requests for extra equipment go to the ___.", "facilities team", "'Speak to the facilities team.'", "অতিরিক্ত সরঞ্জামের জন্য ফ্যাসিলিটিজ টিমের সাথে কথা বলুন।"),
  gap("During core hours, staff should reply to messages within ___.", ["one hour", "1 hour"], "'Respond to messages within one hour.'", "মূল সময়ে এক ঘণ্টার মধ্যে বার্তার উত্তর দিতে হবে।"),
  gap("Staff must always connect through the ___.", "VPN", "'Through the VPN.'", "সবসময় VPN দিয়ে সংযোগ করতে হবে।"),
  gap("Staff should lock their ___ whenever they leave their desk.", "screen", "'Lock your screen whenever you leave your desk.'", "ডেস্ক ছাড়লে স্ক্রিন লক করতে হবে।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Who is allowed to use company equipment at home?", ["any family member", "only the employee", "the facilities team", "children for homework"], "B", "'You must not let other members of your household use company equipment.'", "অফিসের সরঞ্জাম শুধু কর্মী নিজে ব্যবহার করতে পারবেন।"),
  mcq("Why should staff keep their calendar up to date?", ["to record their hours", "so colleagues know when they are in meetings", "to claim the allowance", "for security reasons"], "B", "'So colleagues know when you are in meetings.'", "ক্যালেন্ডার হালনাগাদ রাখতে হবে যাতে সহকর্মীরা মিটিংয়ের সময় জানেন।"),
  mcq("What should staff NOT do at home?", ["take breaks", "print confidential documents", "use a monitor", "make video calls"], "B", "'Do not print confidential documents at home.'", "বাড়িতে গোপন নথি প্রিন্ট করা যাবে না।"),
  mcq("The £20 allowance is for", ["internet costs.", "heating and electricity.", "new furniture.", "travel to the office."], "B", "'Towards heating and electricity... Internet costs are not covered.'", "20 পাউন্ড ভাতা গরম ও বিদ্যুতের খরচের জন্য।"),
  mcq("Who can get the allowance?", ["all staff", "staff working from home at least one day a week", "managers only", "new employees"], "B", "'For staff who work from home at least one day a week.'", "যারা সপ্তাহে অন্তত এক দিন বাড়ি থেকে কাজ করেন তারা ভাতা পান।"),
  mcq("What does the text suggest to reduce isolation?", ["working longer hours", "at least one video call with the team each week", "going to the office daily", "calling the IT helpdesk"], "B", "'Try to have at least one video call with your team each week.'", "একাকীত্ব কমাতে প্রতি সপ্তাহে অন্তত একটি দলীয় ভিডিও কল।"),
  mcq("When is the employee support line available?", ["during core hours", "on weekdays only", "at any time", "by appointment"], "C", "'Available 24 hours a day.'", "সহায়তা লাইন দিনে 24 ঘণ্টা খোলা।"),
 ]),
]),
rpart("Section 3: The Humble Potato", [
 ("", "Few foods have changed history as much as the potato. Today it is one of the world's most important crops, grown in more than a hundred countries. Yet for most of human history, it was known only in one region of South America."),
 ("", "The potato was first domesticated in the Andes mountains, in the area of present-day Peru and Bolivia, several thousand years ago. Andean farmers developed hundreds of varieties suited to different altitudes and soils. They also invented a way of preserving potatoes, called chuño, by leaving them out to freeze at night and dry in the sun by day, which allowed them to be stored for years."),
 ("", "Spanish explorers brought the potato to Europe in the second half of the sixteenth century. At first, many Europeans were suspicious of it. It belonged to the same plant family as some poisonous plants, it was not mentioned in the Bible, and it grew underground, which some people found strange. For a long time it was used mainly to feed animals."),
 ("", "Attitudes changed slowly, often with help from rulers who saw its value. In the eighteenth century, the Prussian king Frederick the Great ordered farmers to plant potatoes as protection against famine. In France, the scientist Antoine-Augustin Parmentier, who had eaten potatoes as a prisoner of war, promoted them energetically. According to a popular story, he had a field of potatoes guarded during the day, so that local people would think they were valuable and come to steal them at night."),
 ("", "The potato's great advantage was that it produced far more food per hectare than grain, and it could grow in poor soil and cool climates. Some historians believe that the potato helped the European population grow rapidly in the eighteenth and nineteenth centuries."),
 ("", "Dependence on the potato also brought disaster. In Ireland, by the 1840s, about a third of the population relied on potatoes for almost all their food, and most farmers grew a single variety. When a plant disease called blight arrived in 1845, it destroyed crops across the country for several years. Around one million people died, and about another million emigrated, many of them to the United States."),
 ("", "The Irish famine remains a warning about the dangers of relying on a single crop. Today, scientists are returning to the Andes, where thousands of traditional varieties are still grown, in search of potatoes that can resist disease and cope with a changing climate."),
], [
 group(TFNG, [
  tf("Andean farmers grew only a few types of potato.", "FALSE", "'Andean farmers developed hundreds of varieties.'", "আন্দিজের কৃষকরা অল্প কয়েক ধরনের আলু চাষ করত: মিথ্যা।"),
  tf("Chuño could be stored for a long time.", "TRUE", "'Which allowed them to be stored for years.'", "চুনো দীর্ঘসময় সংরক্ষণ করা যেত: সত্য।"),
  tf("In Europe, potatoes were first used mainly as animal food.", "TRUE", "'For a long time it was used mainly to feed animals.'", "ইউরোপে প্রথমে আলু মূলত পশুখাদ্য ছিল: সত্য।"),
  tf("Frederick the Great personally grew potatoes in his gardens.", "NOT GIVEN", "He 'ordered farmers to plant potatoes'; nothing about his own gardens.", "ফ্রেডেরিক নিজে বাগানে আলু চাষ করতেন কিনা: উল্লেখ নেই।"),
  tf("Parmentier first ate potatoes while he was a prisoner.", "TRUE", "'Who had eaten potatoes as a prisoner of war.'", "পারমঁতিয়ে প্রথম আলু খান যুদ্ধবন্দি অবস্থায়: সত্য।"),
  tf("Potatoes need richer soil than grain.", "FALSE", "'It could grow in poor soil and cool climates.'", "আলুর জন্য শস্যের চেয়ে উর্বর মাটি লাগে: মিথ্যা।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Which reason for European suspicion of the potato is NOT mentioned?", ["It was related to poisonous plants.", "It grew underground.", "It was expensive.", "It was not in the Bible."], "C", "Price is not mentioned; the other three are.", "ইউরোপীয় সন্দেহের কোন কারণটি উল্লেখ নেই? দাম বেশি হওয়া।"),
  mcq("According to the story, why did Parmentier guard his potato field?", ["to stop animals eating the crop", "to make people believe the potatoes were valuable", "because the king ordered him to", "to protect it from disease"], "B", "'So that local people would think they were valuable and come to steal them.'", "পারমঁতিয়ে মাঠ পাহারা দিলেন যাতে মানুষ আলুকে মূল্যবান ভাবে।"),
  mcq("Why are scientists returning to the Andes?", ["to study ancient farming tools", "to find varieties that resist disease and climate change", "to grow chuño commercially", "to study the Irish famine"], "B", "'In search of potatoes that can resist disease and cope with a changing climate.'", "বিজ্ঞানীরা রোগ ও জলবায়ু সহনশীল জাত খুঁজতে আন্দিজে ফিরছেন।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("By the 1840s, about a ___ of Ireland's people depended on potatoes.", "third", "'About a third of the population relied on potatoes.'", "1840-এর দশকে আয়ারল্যান্ডের প্রায় এক-তৃতীয়াংশ মানুষ আলুর উপর নির্ভরশীল ছিল।"),
  gap("Most farmers grew a single ___.", "variety", "'Most farmers grew a single variety.'", "বেশিরভাগ কৃষক একটিমাত্র জাতের আলু চাষ করত।"),
  gap("A disease called ___ arrived in 1845.", "blight", "'A plant disease called blight arrived in 1845.'", "1845 সালে ব্লাইট নামের রোগ আসে।"),
  gap("Many emigrants went to the United ___.", "States", "'Many of them to the United States.'", "অনেক অভিবাসী যুক্তরাষ্ট্রে যান।"),
 ]),
]),
]
