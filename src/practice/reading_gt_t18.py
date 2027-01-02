from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Evening Tours in the Old City", [
 ("A", "<b>Ghosts and Legends Walk.</b> A 90-minute walk through narrow lanes, with stories of the city's most famous ghosts told by a guide in costume. Starts 8 pm nightly from the cathedral steps. $15. Not recommended for children under 10."),
 ("B", "<b>Riverside Food Tour.</b> Taste local dishes at five family-run restaurants along the river. The price of $65 includes all food and one drink at each stop. Vegetarian options available if requested when booking. Tuesdays to Saturdays, 6 pm. Maximum 12 people."),
 ("C", "<b>Night Sky Boat Trip.</b> A one-hour cruise on the river to see the city's illuminated bridges and buildings. Departs 9 pm from Pier 3, April to October. $20 for adults, $10 for children. Warm blankets provided on board."),
 ("D", "<b>Old City by Bicycle.</b> A relaxed two-hour ride on quiet streets and cycle paths, stopping at six historic sites. Bikes, helmets and lights included. Riders must be at least 14 years old. Fridays and Saturdays, 7 pm. $35."),
 ("E", "<b>Hidden Courtyards Tour.</b> Visit private courtyards and gardens not normally open to the public, with a local historian. Tours run on the first Thursday of each month only and sell out quickly. $25. Book at the tourist office."),
], [
 group("Look at the five tours, A to E. For which tour are the following statements true? You may use any letter more than once.", [
  m("It takes place only once a month.", "E", "'On the first Thursday of each month only.'", "মাসে একবারই হয়: E।"),
  m("Customers with special diets should mention this in advance.", "B", "'Vegetarian options available if requested when booking.'", "বিশেষ খাদ্যাভ্যাস আগে জানাতে হয়: B।"),
  m("The guide wears special clothing.", "A", "'Told by a guide in costume.'", "গাইড বিশেষ পোশাক পরেন: A।"),
  m("Participants must be teenagers or older.", "D", "'Riders must be at least 14 years old.'", "অংশগ্রহণকারীর বয়স অন্তত কিশোর: D।"),
  m("Something is provided to keep customers warm.", "C", "'Warm blankets provided on board.'", "উষ্ণ রাখার ব্যবস্থা আছে: C।"),
  m("The number of participants is limited.", "B", "'Maximum 12 people.'", "অংশগ্রহণকারীর সংখ্যা সীমিত: B।"),
  m("Visitors can see places that are usually closed.", "E", "'Private courtyards and gardens not normally open to the public.'", "সাধারণত বন্ধ জায়গা দেখা যায়: E।"),
 ], options=[("A", "Ghosts and Legends Walk"), ("B", "Riverside Food Tour"), ("C", "Night Sky Boat Trip"), ("D", "Old City by Bicycle"), ("E", "Hidden Courtyards Tour")]),
]),
rpart("Section 1 (continued): Changes to the Northline Train Timetable", [
 ("", "From Sunday 2 June, a new timetable will be introduced on all Northline services. The changes follow a public consultation last year, in which more than four thousand passengers took part."),
 ("", "The main change is an increase in evening services. Trains between Carlton and Westford will now run every 20 minutes until 10 pm, instead of every 30 minutes, and the last train from Westford will leave at 11.45 pm, half an hour later than at present."),
 ("", "To make room for the extra evening trains, some early morning services will be reduced. The first train from Carlton on weekdays will now leave at 5.50 am instead of 5.30 am. Sunday services will start at 8 am."),
 ("", "Trains will no longer stop at Elm Park station between 10 am and 3 pm on weekdays, because very few passengers use it at these times. A replacement bus will run every hour during these periods, and train tickets will be accepted on it."),
 ("", "Ticket prices will not change as a result of the new timetable. Printed timetables will be available at stations from 20 May, and the journey planner on our website will be updated on the same day."),
], [
 group(TFNG, [
  tf("The timetable changes were influenced by passengers' opinions.", "TRUE", "'The changes follow a public consultation... in which more than four thousand passengers took part.'", "যাত্রীদের মতামতে পরিবর্তন: সত্য।"),
  tf("Evening trains between Carlton and Westford will run more frequently.", "TRUE", "'Every 20 minutes until 10 pm, instead of every 30 minutes.'", "সন্ধ্যার ট্রেন আরও ঘন ঘন চলবে: সত্য।"),
  tf("The last train from Westford will leave earlier than it does now.", "FALSE", "It will leave 'half an hour later than at present'.", "ওয়েস্টফোর্ডের শেষ ট্রেন আগে ছাড়বে: মিথ্যা।"),
  tf("The first weekday train from Carlton will leave 20 minutes later than before.", "TRUE", "5.50 am instead of 5.30 am.", "প্রথম ট্রেন ২০ মিনিট দেরিতে ছাড়বে: সত্য।"),
  tf("Elm Park station will close completely.", "FALSE", "Trains will only stop calling there between 10 am and 3 pm on weekdays.", "এলম পার্ক স্টেশন পুরোপুরি বন্ধ হবে: মিথ্যা।"),
  tf("Passengers will need a separate ticket for the replacement bus.", "FALSE", "'Train tickets will be accepted on it.'", "বিকল্প বাসে আলাদা টিকিট লাগবে: মিথ্যা।"),
  tf("The new timetable will reduce the company's costs.", "NOT GIVEN", "Costs to the company are not mentioned.", "নতুন সময়সূচিতে কোম্পানির খরচ কমবে কিনা: উল্লেখ নেই।"),
 ]),
]),
rpart("Section 2: The Staff Suggestion Scheme", [
 ("", "Our staff suggestion scheme gives every employee the chance to propose ideas that could improve the way we work, save money or make our workplace safer or more pleasant. Some of our most successful changes, such as the new booking system for delivery vans, began as staff suggestions."),
 ("", "Suggestions can be submitted at any time using the online form on the staff website, or on paper using the forms available in the staff room. You may submit ideas on your own or as part of a group. Please describe the problem your idea would solve, explain how it would work and, if possible, estimate any costs or savings."),
 ("", "All suggestions are reviewed by a panel of managers and staff representatives, which meets on the last Wednesday of each month. You will receive a written reply within six weeks of submitting your idea, explaining whether it has been accepted and why."),
 ("", "If your suggestion is put into practice, you will receive a reward. Ideas that improve safety or working conditions earn a gift voucher worth $100. For ideas that save the company money, the reward is 10 percent of the savings achieved in the first year, up to a maximum of $5,000. Suggestions about matters that are already part of your own job responsibilities are not eligible for rewards."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("A new ___ for delivery vans began as a staff suggestion.", "booking system", "'The new booking system for delivery vans.'", "ডেলিভারি ভ্যানের নতুন বুকিং ব্যবস্থা কর্মীর পরামর্শ থেকে।"),
  gap("Paper forms can be found in the ___.", "staff room", "'Forms available in the staff room.'", "কাগজের ফর্ম স্টাফ রুমে।"),
  gap("The review panel meets on the last ___ of each month.", "Wednesday", "'Meets on the last Wednesday of each month.'", "প্যানেল মাসের শেষ বুধবার বসে।"),
  gap("A written reply is sent within ___.", ["six weeks", "6 weeks"], "'Within six weeks of submitting your idea.'", "ছয় সপ্তাহের মধ্যে লিখিত উত্তর।"),
  gap("Safety ideas earn a ___ worth $100.", "gift voucher", "'A gift voucher worth $100.'", "নিরাপত্তা বিষয়ক পরামর্শে ১০০ ডলারের গিফট ভাউচার।"),
  gap("The maximum reward for money-saving ideas is ___.", ["$5,000", "5,000", "$5000", "5000"], "'Up to a maximum of $5,000.'", "সর্বোচ্চ পুরস্কার ৫০০০ ডলার।"),
 ]),
]),
rpart("Section 2 (continued): Guidelines for Hybrid Meetings", [
 ("", "Many of our meetings now include some people in the meeting room and others joining by video. To make sure everyone can take part equally, please follow these guidelines."),
 ("", "The person organizing the meeting should send the agenda and any documents at least one day in advance, so that remote participants do not have to read them on screen during the meeting. Rooms with a large camera and speaker system should be booked for meetings with more than four people in the room."),
 ("", "Everyone in the room should join the video call on their own laptop, with the sound turned off, so that remote participants can see their faces clearly. Remote participants should keep their cameras on where possible and mute their microphones when they are not speaking."),
 ("", "The chairperson should ask remote participants for their views first when discussing each item, since they can easily be overlooked. A second person should be given the role of watching the chat box and raising any questions that appear there."),
 ("", "Meetings should not last longer than one hour without a break, as concentrating on a screen for long periods is tiring. Finally, a short written summary of decisions and actions should be shared with all participants within 24 hours."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Send the agenda at least one ___ in advance", "day", "'At least one day in advance.'", "অন্তত এক দিন আগে এজেন্ডা পাঠান।"),
  gap("Book a room with a camera system if more than ___ people are in the room", ["four", "4"], "'For meetings with more than four people in the room.'", "চারজনের বেশি হলে ক্যামেরা ব্যবস্থাসহ রুম।"),
  gap("People in the room join on their own ___ with the sound off", "laptop", "'Join the video call on their own laptop, with the sound turned off.'", "রুমে থাকা সবাই নিজের ল্যাপটপে যোগ দেবেন।"),
  gap("Remote participants should ___ microphones when not speaking", "mute", "'Mute their microphones when they are not speaking.'", "কথা না বললে মাইক্রোফোন বন্ধ রাখুন।"),
  gap("Remote participants should be asked for their ___ first", "views", "'Ask remote participants for their views first.'", "দূরবর্তী অংশগ্রহণকারীদের মত আগে নিন।"),
  gap("A second person should watch the ___ box", "chat", "'Watching the chat box.'", "আরেকজন চ্যাট বক্স দেখবেন।"),
  gap("A written summary should be shared within ___ hours", "24", "'Within 24 hours.'", "২৪ ঘণ্টার মধ্যে লিখিত সারাংশ।"),
 ]),
]),
rpart("Section 3: The First Ambulances", [
 ("", "Today, in most countries, anyone who is seriously injured or suddenly taken ill can expect an ambulance to arrive within minutes, staffed by people trained to begin treatment on the spot. This is a surprisingly recent development. For most of history, the sick and injured were carried by family members, neighbors or whoever happened to be nearby, often in a cart or on a door used as a stretcher, and medical help arrived, if at all, long after it was needed."),
 ("", "The idea of a dedicated vehicle for the wounded emerged on the battlefield. In the armies of the eighteenth century, injured soldiers were usually left where they fell until the fighting was over, which could be a day or more. Many died from bleeding or infection before anyone reached them. In the 1790s, a young French army surgeon named Dominique-Jean Larrey decided that this was unacceptable. Inspired by the speed of the light horse-drawn carriages used by the artillery, he designed what he called 'flying ambulances', light, well-sprung vehicles that could travel quickly across rough ground and collect the wounded while the battle was still going on. Each vehicle was staffed by trained men who could give first aid before the soldiers were carried to a field hospital."),
 ("", "Larrey, who later became the chief surgeon of Napoleon's armies, introduced another principle that is still central to emergency medicine. He insisted that the wounded should be treated in order of the seriousness of their injuries, not according to their military rank or nationality. Enemy soldiers were treated alongside French ones. This system of deciding priorities, now known as triage, from a French word meaning to sort, is used in every modern emergency department."),
 ("", "Other armies gradually adopted similar ideas. During the American Civil War in the 1860s, the medical director of one of the main armies, Jonathan Letterman, created an organized ambulance corps, with dedicated wagons, drivers and stretcher bearers who had been specially trained. His system greatly reduced the time it took to remove the wounded from the battlefield and was later adopted across the army."),
 ("", "Civilian ambulance services developed in the same period. In the 1860s, hospitals in some American cities, including Cincinnati and New York, began to operate horse-drawn ambulances to bring patients to the hospital. In New York, the ambulances carried a doctor, and the horses were trained to stand ready so that they could be harnessed quickly. In Europe, similar services were often organized by charities or volunteer groups rather than by hospitals."),
 ("", "The twentieth century brought motor vehicles, which could travel much faster and further than horses, and the First World War saw motor ambulances used on a large scale. Communication was another key development. In 1937, London introduced the world's first emergency telephone number, 999, after a fire in which neighbors trying to call for help had been unable to get through to the operator. Other countries followed, although the United States did not introduce its national number, 911, until 1968."),
 ("", "For many years, however, ambulances remained little more than a means of transport. Staff were often trained only in basic first aid, and the aim was to get the patient to hospital as quickly as possible. This began to change in the 1960s, when a doctor in Belfast, Frank Pantridge, showed that many deaths from heart attacks occurred before patients reached hospital. He developed a mobile coronary care unit equipped with a portable defibrillator, a machine that can restore a normal heartbeat, so that treatment could begin in the patient's home or in the street. His work led to the development of the paramedic, a professional trained to provide advanced care before a patient arrives at hospital. Today, the first few minutes after an emergency call are understood to be among the most important in the whole of a patient's treatment."),
], [
 group(TFNG, [
  tf("In eighteenth-century armies, wounded soldiers were usually collected during the fighting.", "FALSE", "They 'were usually left where they fell until the fighting was over'.", "আঠারো শতকে যুদ্ধ চলাকালেই আহতদের সরানো হত: মিথ্যা।"),
  tf("Larrey's idea for the flying ambulance came from vehicles used by the artillery.", "TRUE", "'Inspired by the speed of the light horse-drawn carriages used by the artillery.'", "লারের ধারণা গোলন্দাজ বাহিনীর গাড়ি থেকে: সত্য।"),
  tf("Larrey treated enemy soldiers only after French soldiers had been treated.", "FALSE", "'Enemy soldiers were treated alongside French ones', in order of seriousness.", "লারে আগে ফরাসি, পরে শত্রু সৈন্যদের চিকিৎসা করতেন: মিথ্যা।"),
  tf("Letterman's system was eventually used throughout the army.", "TRUE", "'Was later adopted across the army.'", "লেটারম্যানের ব্যবস্থা পুরো বাহিনীতে চালু হয়: সত্য।"),
  tf("New York's first ambulances were paid for by a charity.", "NOT GIVEN", "The text says hospitals operated them, but not who paid. Charities are mentioned only for Europe.", "নিউ ইয়র্কের অ্যাম্বুলেন্সের খরচ দাতব্য সংস্থা দিত কিনা: উল্লেখ নেই।"),
  tf("The United States introduced a national emergency number before Britain.", "FALSE", "London introduced 999 in 1937. The US introduced 911 in 1968.", "যুক্তরাষ্ট্র ব্রিটেনের আগে জরুরি নম্বর চালু করে: মিথ্যা।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What does 'triage' mean in its original French?", ["to carry", "to sort", "to heal", "to hurry"], "B", "'From a French word meaning to sort.'", "ফরাসিতে ট্রায়াজ মানে বাছাই করা।"),
  mcq("Why was London's 999 number introduced?", ["to reduce the cost of calls", "after people could not reach the operator during a fire", "because of the First World War", "to copy the American system"], "B", "'After a fire in which neighbors trying to call for help had been unable to get through to the operator.'", "আগুনের সময় অপারেটরকে না পাওয়ার ঘটনার পর।"),
  mcq("What did Frank Pantridge show?", ["Ambulances were too slow.", "Many heart attack deaths happened before patients reached hospital.", "Defibrillators were dangerous.", "Paramedics were unnecessary."], "B", "'Many deaths from heart attacks occurred before patients reached hospital.'", "অনেক হৃদরোগী হাসপাতালে পৌঁছানোর আগেই মারা যেত।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Larrey designed light, well-sprung vehicles called 'flying ___'.", "ambulances", "'What he called \"flying ambulances\".'", "লারে 'উড়ন্ত অ্যাম্বুলেন্স' নকশা করেন।"),
  gap("In New York, early ambulances carried a ___.", "doctor", "'In New York, the ambulances carried a doctor.'", "নিউ ইয়র্কের অ্যাম্বুলেন্সে একজন ডাক্তার থাকতেন।"),
  gap("The US emergency number was introduced in ___.", "1968", "'The United States did not introduce its national number, 911, until 1968.'", "যুক্তরাষ্ট্রে ১৯৬৮ সালে জরুরি নম্বর।"),
  gap("Pantridge's unit carried a portable ___.", "defibrillator", "'Equipped with a portable defibrillator.'", "প্যানট্রিজের ইউনিটে বহনযোগ্য ডিফিব্রিলেটর ছিল।"),
 ]),
]),
]
