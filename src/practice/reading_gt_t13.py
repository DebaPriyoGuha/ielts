from lib import *
from reading_ac_t1 import TFNG

PARTS = [
rpart("Section 1: Part-Time Jobs This Week", [
 ("A", "<b>Café assistant, Bean There.</b> Weekend mornings, 7 am to 1 pm. Serving customers and making coffee. No experience needed, as full training is given. Must be 18 or over. Free lunch on every shift. Apply in person with your CV."),
 ("B", "<b>Dog walker, Happy Paws.</b> Walking dogs for busy owners, Monday to Friday around midday. Flexible hours to suit students. You must be comfortable with large dogs and able to walk for up to three hours a day. Own transport is essential, as clients live across the city."),
 ("C", "<b>Library helper, Central Library.</b> Two evenings a week, helping children with homework and reading. Previous experience of working with children is preferred. A background check will be carried out before you start. Apply online by 30 June."),
 ("D", "<b>Warehouse packer, QuickShip.</b> Evening shifts, 6 pm to 10 pm. Packing online orders. Higher pay for shifts on Sundays. Safety boots provided. Staff discount of 20 percent on all products sold online."),
 ("E", "<b>Tour guide, City Walks.</b> Leading two-hour walking tours for visitors in summer. Good knowledge of local history required. Speakers of a second language are especially welcome. Paid per tour, plus tips."),
], [
 group("Look at the five job advertisements, A to E. For which job are the following statements true? You may use any letter more than once.", [
  m("Applicants need a vehicle.", "B", "'Own transport is essential.'", "নিজের যানবাহন লাগবে: B।"),
  m("The job is seasonal.", "E", "'Walking tours for visitors in summer.'", "মৌসুমি কাজ: E।"),
  m("A meal is provided.", "A", "'Free lunch on every shift.'", "খাবার দেওয়া হয়: A।"),
  m("The pay is better on one day of the week.", "D", "'Higher pay for shifts on Sundays.'", "সপ্তাহের একদিন বেশি বেতন: D।"),
  m("Applicants' backgrounds will be checked.", "C", "'A background check will be carried out.'", "আবেদনকারীর পটভূমি যাচাই করা হবে: C।"),
  m("Workers may earn extra money from customers.", "E", "'Paid per tour, plus tips.'", "গ্রাহকের কাছ থেকে বাড়তি আয়: E।"),
  m("Applicants must visit the business to apply.", "A", "'Apply in person with your CV.'", "আবেদন করতে সরাসরি যেতে হবে: A।"),
 ], options=[("A", "Café assistant"), ("B", "Dog walker"), ("C", "Library helper"), ("D", "Warehouse packer"), ("E", "Tour guide")]),
]),
rpart("Section 1 (continued): Elmwood Community Garden: Rules for Plot Holders", [
 ("", "Welcome to Elmwood Community Garden. Plots are rented for one year at a time, from 1 March. The annual rent is $45 for a half plot and $80 for a full plot. Rent must be paid before you begin using your plot, and it cannot be refunded if you leave early."),
 ("", "Plot holders must keep at least three quarters of their plot cultivated during the growing season. If a plot is not looked after, the committee will send a written warning, and if there is no improvement within four weeks, the plot may be offered to someone on the waiting list."),
 ("", "Water is available from the taps beside the main gate between April and October. Hoses may be used only in the early morning or evening, and only to fill watering cans. Please collect rainwater in a water butt wherever possible."),
 ("", "Bonfires are not allowed at any time. Garden waste should be composted on your own plot or placed in the green bins near the shed. Chemical weedkillers must not be used anywhere in the garden."),
 ("", "Children are welcome but must be supervised by an adult at all times. Dogs must be kept on a lead. The gate code changes every three months and will be sent to all plot holders by email."),
], [
 group(TFNG, [
  tf("Plot holders can get some money back if they leave before the year ends.", "FALSE", "Rent 'cannot be refunded if you leave early'.", "আগে ছেড়ে দিলে কিছু টাকা ফেরত পাওয়া যায়: মিথ্যা।"),
  tf("A full plot costs less than two half plots.", "TRUE", "A full plot is $80. Two half plots would cost $90.", "একটি পূর্ণ প্লট দুটি অর্ধেক প্লটের চেয়ে সস্তা: সত্য।"),
  tf("Plot holders may lose their plot without any warning.", "FALSE", "'The committee will send a written warning' first.", "কোনো সতর্কতা ছাড়াই প্লট হারাতে পারেন: মিথ্যা।"),
  tf("There is a long waiting list for plots.", "NOT GIVEN", "A waiting list is mentioned, but not its length.", "প্লটের জন্য লম্বা অপেক্ষার তালিকা আছে কিনা: উল্লেখ নেই।"),
  tf("Hoses can be used to water plants directly.", "FALSE", "Hoses may be used 'only to fill watering cans'.", "হোস দিয়ে সরাসরি গাছে পানি দেওয়া যায়: মিথ্যা।"),
  tf("Bonfires are allowed in winter.", "FALSE", "'Bonfires are not allowed at any time.'", "শীতকালে আগুন জ্বালানো যায়: মিথ্যা।"),
  tf("Plot holders are told the new gate code by email.", "TRUE", "'Will be sent to all plot holders by email.'", "নতুন গেট কোড ইমেইলে জানানো হয়: সত্য।"),
 ]),
]),
rpart("Section 2: Working Alone: Safety Guidance", [
 ("", "Some staff, such as cleaners, security officers and maintenance engineers, may have to work alone, either in our buildings outside normal hours or at customers' premises. Working alone is not in itself against the law, but it can increase certain risks, and this guidance explains how we reduce them."),
 ("", "Before anyone works alone for the first time, their manager must carry out a risk assessment. Some tasks, such as working at height or in confined spaces, must never be carried out by a lone worker."),
 ("", "All lone workers will be given a personal alarm device. If you feel unsafe or have an accident, press the button on the side of the device for three seconds, and the security control room will be alerted to your location."),
 ("", "At the start and end of every lone working period, you must check in with the control room by phone. If you do not check in within 30 minutes of the expected time, the control room will try to contact you, and if there is no answer, a supervisor will be sent to your location."),
 ("", "Lone workers who have a medical condition that could cause them to become suddenly unwell, such as epilepsy or diabetes, should inform their manager in confidence so that suitable arrangements can be made."),
], [
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.", [
  gap("Before someone first works alone, a ___ must be carried out.", "risk assessment", "'Their manager must carry out a risk assessment.'", "একা কাজ শুরুর আগে ঝুঁকি মূল্যায়ন করতে হবে।"),
  gap("Working at height or in ___ is never allowed for lone workers.", "confined spaces", "'Working at height or in confined spaces.'", "উঁচুতে বা সংকীর্ণ জায়গায় একা কাজ নিষেধ।"),
  gap("To raise the alarm, press the button for ___.", ["three seconds", "3 seconds"], "'Press the button on the side of the device for three seconds.'", "বোতামটি তিন সেকেন্ড চেপে রাখতে হবে।"),
  gap("Lone workers must check in by ___ at the start and end.", "phone", "'You must check in with the control room by phone.'", "শুরু ও শেষে ফোনে জানাতে হবে।"),
  gap("If a worker cannot be contacted, a ___ will be sent.", "supervisor", "'A supervisor will be sent to your location.'", "যোগাযোগ না হলে একজন সুপারভাইজার পাঠানো হবে।"),
  gap("Medical conditions should be reported to the manager in ___.", "confidence", "'Should inform their manager in confidence.'", "অসুস্থতার কথা গোপনে ম্যানেজারকে জানাতে হবে।"),
 ]),
]),
rpart("Section 2 (continued): Applying for Internal Vacancies", [
 ("", "We believe in developing our own staff, so all vacancies are advertised internally on the staff website for one week before they are advertised to the public. Any employee who has completed their probation period may apply."),
 ("", "You do not need your manager's permission to apply, but we encourage you to let them know, as they may be asked to provide a reference. Applications are made using the standard online form, together with a covering letter of no more than one page explaining why you are suitable for the role."),
 ("", "Internal candidates who meet all the essential requirements listed in the job description will be guaranteed an interview. If you are not offered the job, the interviewer will offer you a feedback session to help you with future applications."),
 ("", "If you are successful, your start date in the new role will be agreed between your current and new managers. The usual notice period for an internal move is four weeks, although this can be shortened if both managers agree."),
], [
 group("Complete the notes below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("Vacancies appear internally for one ___ before public advertising", "week", "'For one week before they are advertised to the public.'", "জনসাধারণের আগে এক সপ্তাহ অভ্যন্তরীণভাবে বিজ্ঞাপন।"),
  gap("Staff must have finished their ___ period", "probation", "'Any employee who has completed their probation period.'", "প্রবেশন পিরিয়ড শেষ করতে হবে।"),
  gap("Manager's ___ is not needed to apply", "permission", "'You do not need your manager's permission.'", "আবেদনে ম্যানেজারের অনুমতি লাগে না।"),
  gap("The covering letter must be no longer than one ___", "page", "'A covering letter of no more than one page.'", "কভার লেটার এক পৃষ্ঠার বেশি নয়।"),
  gap("Candidates meeting the ___ requirements get an interview", "essential", "'Meet all the essential requirements... guaranteed an interview.'", "আবশ্যিক শর্ত পূরণ করলে ইন্টারভিউ নিশ্চিত।"),
  gap("Unsuccessful candidates are offered ___", "feedback", "'The interviewer will offer you a feedback session.'", "ব্যর্থ প্রার্থীদের ফিডব্যাক দেওয়া হয়।"),
  gap("Normal notice period for an internal move: ___ weeks", ["four", "4"], "'The usual notice period for an internal move is four weeks.'", "অভ্যন্তরীণ বদলির নোটিশ চার সপ্তাহ।"),
 ]),
]),
rpart("Section 3: An Idea That Stuck", [
 ("", "In 1941, a Swiss engineer named George de Mestral returned home from a hunting trip in the Alps and noticed that his trousers and his dog's fur were covered in burrs, the small seed heads of the burdock plant. Removing them took a long time, and instead of simply being annoyed, de Mestral became curious. Why did the burrs cling so firmly? He placed one under his microscope and saw that it was covered in hundreds of tiny hooks, which caught on anything with a loop, such as the threads of fabric or the hairs of an animal. The plant, he realized, had evolved a way of spreading its seeds by attaching them to passing animals."),
 ("", "De Mestral wondered whether the same principle could be used to create a fastener, with one strip of material covered in hooks and another covered in loops, which would stick together when pressed and could be pulled apart again. The idea was simple, but turning it into a product proved extremely difficult. Many people he approached, including weavers in the French city of Lyon, a center of the textile industry, doubted that it could be done. One weaver agreed to help, and together they produced strips of cotton with hooks and loops, but the cotton wore out quickly and the hooks lost their shape."),
 ("", "The solution came with nylon, a synthetic material that had been invented in the 1930s. De Mestral found that nylon thread could be woven into small loops which, when cut at the right point, formed hooks that were stiff enough to grip but flexible enough not to break. Producing the loops and hooks in large quantities required machines that did not yet exist, and it took him years of experiments to design them. He applied for a patent in Switzerland in 1951, and it was granted in 1955."),
 ("", "He called his invention Velcro, combining the French words velours, meaning velvet, and crochet, meaning hook. Although the name is now used informally for any hook-and-loop fastener, it is in fact a registered trademark, and the company that owns it has asked the public to use the general term 'hook and loop' instead, to protect the brand. De Mestral set up a company to manufacture the product, and factories were later opened in several countries."),
 ("", "Success was not immediate. De Mestral hoped that Velcro would replace the zip in clothing, but the fashion industry was unimpressed. Early Velcro looked cheap, and the tearing sound it made when opened was considered unattractive. Its breakthrough came instead from a very different field. In the 1960s, the American space agency used it to keep objects from floating away in the weightless conditions of spacecraft, and astronauts used it in their suits and helmets. The association with space exploration gave the product a modern image."),
 ("", "From then on, the uses of hook-and-loop fasteners multiplied. They appeared on ski suits, diving equipment and, most famously, children's shoes, which young children could fasten without having to learn to tie laces. Hospitals used them for blood pressure cuffs and medical supports, and the military used them on uniforms and equipment. De Mestral's original patent expired in the late 1970s, allowing other companies to produce similar fasteners, and prices fell."),
 ("", "Today, Velcro is often given as a classic example of biomimicry, the practice of solving human problems by copying designs found in nature. The story also shows that an invention requires more than a good idea. De Mestral's moment of curiosity lasted only a few minutes, but it took him more than a decade of work to find the right material, design the machinery and persuade people that his fastener was useful."),
], [
 group(TFNG, [
  tf("De Mestral was annoyed by the burrs and threw them away.", "FALSE", "'Instead of simply being annoyed, de Mestral became curious' and examined one under his microscope.", "দে মেস্ত্রাল বিরক্ত হয়ে কাঁটা ফেলে দেন: মিথ্যা।"),
  tf("Some experts in textiles doubted that the fastener could be produced.", "TRUE", "Many people, 'including weavers in the French city of Lyon... doubted that it could be done'.", "কিছু বস্ত্র বিশেষজ্ঞ সন্দেহ করতেন এটি তৈরি সম্ভব কিনা: সত্য।"),
  tf("Cotton was found to be unsuitable for the fastener.", "TRUE", "'The cotton wore out quickly and the hooks lost their shape.'", "কাপড়ের জন্য সুতি উপযুক্ত ছিল না: সত্য।"),
  tf("De Mestral invented nylon.", "FALSE", "Nylon 'had been invented in the 1930s'. De Mestral only used it.", "দে মেস্ত্রাল নাইলন আবিষ্কার করেন: মিথ্যা।"),
  tf("The Velcro company is happy for people to call all similar fasteners 'Velcro'.", "FALSE", "The company 'has asked the public to use the general term \"hook and loop\" instead'.", "কোম্পানি সব ফাস্টেনারকে ভেলক্রো বলায় খুশি: মিথ্যা।"),
  tf("Astronauts disliked using Velcro in their helmets.", "NOT GIVEN", "The text says astronauts used it, but not how they felt about it.", "নভোচারীরা ভেলক্রো অপছন্দ করতেন কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What did de Mestral see under the microscope?", ["tiny loops on the fabric", "many small hooks on the burr", "seeds inside the burr", "damage to the dog's fur"], "B", "'It was covered in hundreds of tiny hooks.'", "কাঁটায় অসংখ্য ছোট হুক।"),
  mcq("Why did the fashion industry reject Velcro at first?", ["It was too expensive.", "It looked cheap and was noisy to open.", "It damaged clothes.", "It was only available in Switzerland."], "B", "'Early Velcro looked cheap, and the tearing sound... was considered unattractive.'", "দেখতে সস্তা ও খোলার শব্দ অপছন্দনীয় ছিল।"),
  mcq("What happened after the original patent expired?", ["Velcro stopped being made.", "Other companies made similar products and prices fell.", "De Mestral sold his company.", "Velcro was banned in shoes."], "B", "'Allowing other companies to produce similar fasteners, and prices fell.'", "অন্যরা একই জিনিস বানায়, দাম কমে।"),
 ]),
 group("Complete the summary below. Choose ONE WORD AND/OR A NUMBER from the text for each answer.", [
  gap("De Mestral had the idea after a ___ trip in 1941.", "hunting", "'Returned home from a hunting trip in the Alps.'", "১৯৪১ সালে শিকার ভ্রমণের পর ধারণা আসে।"),
  gap("The word 'velours' means ___.", "velvet", "'Velours, meaning velvet.'", "'ভেলুর' মানে মখমল।"),
  gap("The patent was granted in ___.", "1955", "'It was granted in 1955.'", "পেটেন্ট ১৯৫৫ সালে মঞ্জুর হয়।"),
  gap("Copying designs from nature is called ___.", "biomimicry", "'Biomimicry, the practice of solving human problems by copying designs found in nature.'", "প্রকৃতি থেকে নকশা নকল করাকে বায়োমিমিক্রি বলে।"),
 ]),
]),
]
