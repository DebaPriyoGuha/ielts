from lib import *
from reading_ac_t1 import TFNG, YNNG

PARTS = [
rpart("A Short History of Glass", [
 ("", "Glass is so common today that we rarely think about it, yet for most of history it was a luxury. The earliest known objects made entirely of glass are small beads from Mesopotamia and Egypt, made around 4,500 years ago. Early glassmakers heated sand, plant ash and lime until they melted together, then shaped the hot material around a core of clay or pressed it into molds."),
 ("", "A major change came in the first century BCE, when craftsmen in the eastern Mediterranean discovered that they could blow air into a blob of molten glass through a hollow pipe. Glassblowing allowed workers to make thin, light vessels quickly and cheaply. The Romans spread the technique across their empire, and glass cups, bottles and even small window panes became common in wealthy homes."),
 ("", "In the Middle Ages, Venice became the center of fine glassmaking. In 1291, the city's authorities ordered glassmakers to move their furnaces to the nearby island of Murano, partly because of the risk of fire in a crowded city built largely of wood. The move also helped the city keep its valuable techniques secret, and glassmakers were for a long time forbidden to leave the republic."),
 ("", "For centuries, flat glass for windows was difficult to produce. One method involved blowing a large bubble, spinning it until it opened into a flat disc and then cutting panes from it, which left a thick lump in the middle. Large, perfectly flat sheets were expensive, which is one reason why big windows were a sign of wealth."),
 ("", "The modern solution arrived in the 1950s, when the British engineer Alastair Pilkington developed the float glass process. Molten glass is poured onto a bath of molten tin, where it spreads out and floats, forming a sheet with a smooth, even surface on both sides. Today almost all window glass is made this way."),
 ("", "Glass has also become essential to modern technology. Optical fibers, thin strands of extremely pure glass, carry information as pulses of light across oceans, forming the backbone of the internet. Specially toughened glass protects the screens of billions of mobile phones. Because glass can be melted and reshaped again and again without losing quality, it is also one of the easiest materials to recycle."),
], [
 group(TFNG, [
  tf("The earliest glass objects were drinking cups.", "FALSE", "The earliest known objects made entirely of glass were 'small beads'.", "প্রাচীনতম কাচের বস্তু ছিল পানপাত্র: মিথ্যা, সেগুলো ছিল ছোট পুঁতি।"),
  tf("Glassblowing made it faster and cheaper to produce glass vessels.", "TRUE", "'Glassblowing allowed workers to make thin, light vessels quickly and cheaply.'", "কাচ ফুঁ দিয়ে তৈরির পদ্ধতি পাত্র তৈরি দ্রুত ও সস্তা করেছিল: সত্য।"),
  tf("The Romans invented glassblowing.", "FALSE", "Glassblowing was discovered by craftsmen in the eastern Mediterranean; the Romans 'spread the technique'.", "রোমানরা কাচ ফুঁ দেওয়ার পদ্ধতি আবিষ্কার করেছিল: মিথ্যা, তারা শুধু ছড়িয়েছিল।"),
  tf("One reason for moving glassmakers to Murano was the danger of fire.", "TRUE", "'Partly because of the risk of fire in a crowded city built largely of wood.'", "মুরানোতে সরানোর একটি কারণ ছিল আগুনের ঝুঁকি: সত্য।"),
  tf("Venetian glassmakers were free to work in other countries.", "FALSE", "'Glassmakers were for a long time forbidden to leave the republic.'", "ভেনিসের কাচশিল্পীরা অন্য দেশে কাজ করতে স্বাধীন ছিলেন: মিথ্যা।"),
  tf("Pilkington's float glass process was first used to make car windows.", "NOT GIVEN", "The passage says almost all window glass is now made this way but does not say what it was first used for.", "ফ্লোট গ্লাস প্রথমে গাড়ির জানালায় ব্যবহৃত হয়েছিল কিনা: উল্লেখ নেই।"),
  tf("Recycled glass is of lower quality than new glass.", "FALSE", "Glass 'can be melted and reshaped again and again without losing quality'.", "পুনর্ব্যবহৃত কাচের মান কম: মিথ্যা।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("Early glass: sand, plant ash and ___ were heated together.", "lime", "'Early glassmakers heated sand, plant ash and lime.'", "প্রাথমিক কাচ: বালি, উদ্ভিদের ছাই ও চুন একসাথে গরম করা হত।"),
  gap("Old window method: a bubble was spun into a flat ___.", "disc", "'Spinning it until it opened into a flat disc.'", "পুরনো জানালা পদ্ধতি: বুদবুদ ঘুরিয়ে চ্যাপ্টা চাকতি বানানো হত।"),
  gap("Big windows were a sign of ___.", "wealth", "'Big windows were a sign of wealth.'", "বড় জানালা ছিল সম্পদের চিহ্ন।"),
  gap("Float glass: molten glass floats on a bath of molten ___.", "tin", "'Poured onto a bath of molten tin.'", "ফ্লোট গ্লাস: গলিত কাচ গলিত টিনের উপর ভাসে।"),
  gap("Optical fibers carry information as pulses of ___.", "light", "'Carry information as pulses of light.'", "অপটিক্যাল ফাইবার আলোর স্পন্দন হিসেবে তথ্য বহন করে।"),
  gap("Toughened glass protects phone ___.", "screens", "'Protects the screens of billions of mobile phones.'", "শক্ত করা কাচ মোবাইল ফোনের স্ক্রিন রক্ষা করে।"),
 ]),
]),
rpart("Trees in the City", [
 ("A", "City trees were once planted mainly for their appearance. Today, planners increasingly see them as part of a city's infrastructure, as important in their own way as roads and drains. This change has come from research that measures, in money as well as in health, what trees actually do for urban residents."),
 ("B", "The most obvious benefit is cooling. A large tree shades the ground beneath it and releases water vapor through its leaves, a process called transpiration that absorbs heat. Studies in several cities have found that streets with a full canopy of trees can be several degrees cooler on summer afternoons than similar streets without trees. As heat waves become more frequent, this effect can reduce illness and even deaths among elderly people."),
 ("C", "Trees also help to manage water. Their leaves intercept rain, and their roots open channels in the soil that allow water to soak in rather than rushing into drains. During heavy storms, this can lower the risk of flooding. Some cities now plant trees in specially designed pits beneath pavements that collect and store runoff from the street."),
 ("D", "The effect of trees on air pollution is more complicated than is often claimed. Leaves do trap some fine particles, but in narrow streets lined by tall buildings, a dense canopy can actually trap traffic fumes at ground level by reducing the movement of air. Researchers therefore recommend lower hedges between roads and footpaths in such streets, and taller trees in wider, more open spaces."),
 ("E", "There is growing evidence that trees affect mental health. People living in greener neighborhoods report less stress, and some studies have linked views of trees from hospital windows to shorter recovery times after surgery. Although it is hard to separate the effect of trees from other differences between neighborhoods, many researchers believe the link is real."),
 ("F", "However, the benefits of urban trees are not shared equally. In many cities, wealthier districts have far more tree cover than poorer ones, which often suffer most from heat. Some cities have begun to address this by targeting new planting in neighborhoods with the fewest trees."),
 ("G", "Planting is only the beginning. Young trees in cities face compacted soil, damage from vehicles and long dry periods, and many die within a few years. Experts stress that watering and care during the first three years are crucial, and that it is often better to protect existing large trees, which provide far greater benefits than young ones, than to plant many new ones."),
], [
 group("The passage has seven paragraphs, A to G. Which paragraph contains the following information? You may use any letter more than once.", [
  m("a reason why trees may make air quality worse in some streets", "D", "'A dense canopy can actually trap traffic fumes at ground level.'", "কিছু রাস্তায় গাছ কেন বায়ুর মান খারাপ করতে পারে: D।"),
  m("a comparison between the value of old and young trees", "G", "'Existing large trees... provide far greater benefits than young ones.'", "পুরনো ও নতুন গাছের মূল্যের তুলনা: G।"),
  m("a change in how planners think about trees", "A", "'Planners increasingly see them as part of a city's infrastructure.'", "পরিকল্পনাবিদদের চিন্তার পরিবর্তন: A।"),
  m("an example of unfair distribution of a resource", "F", "'Wealthier districts have far more tree cover than poorer ones.'", "সম্পদের অসম বণ্টনের উদাহরণ: F।"),
  m("a reference to patients in hospital", "E", "'Views of trees from hospital windows... shorter recovery times.'", "হাসপাতালের রোগীর উল্লেখ: E।"),
 ], options=[("A", "Paragraph A"), ("B", "Paragraph B"), ("C", "Paragraph C"), ("D", "Paragraph D"), ("E", "Paragraph E"), ("F", "Paragraph F"), ("G", "Paragraph G")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("According to paragraph B, transpiration cools the air because", ["leaves reflect sunlight.", "the release of water vapor absorbs heat.", "trees block the wind.", "roots take heat from the soil."], "B", "'Releases water vapor through its leaves, a process called transpiration that absorbs heat.'", "বাষ্পমোচন তাপ শোষণ করে বলে বাতাস ঠান্ডা হয়।"),
  mcq("What do some cities plant trees in to reduce flooding?", ["pots on rooftops", "pits beneath pavements that store runoff", "rows along rivers", "parks far from streets"], "B", "'Specially designed pits beneath pavements that collect and store runoff.'", "বন্যা কমাতে ফুটপাতের নিচে বিশেষ গর্তে গাছ লাগানো হয়।"),
  mcq("What do researchers recommend for narrow streets with tall buildings?", ["more tall trees", "lower hedges between roads and footpaths", "no plants at all", "trees only on rooftops"], "B", "'Researchers therefore recommend lower hedges between roads and footpaths in such streets.'", "সরু রাস্তায় নিচু ঝোপের বেড়া সুপারিশ করা হয়।"),
  mcq("What is the writer's view of the link between trees and mental health?", ["It has been completely proven.", "It is probably real, though hard to isolate.", "It is a myth.", "It applies only to children."], "B", "'Although it is hard to separate the effect... many researchers believe the link is real.'", "গাছ ও মানসিক স্বাস্থ্যের সম্পর্ক সম্ভবত সত্য, যদিও আলাদা করে মাপা কঠিন।"),
 ]),
 group("Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("Young city trees often suffer from compacted ___ and damage from vehicles.", "soil", "'Young trees in cities face compacted soil.'", "শহরের নতুন গাছ শক্ত মাটি ও গাড়ির আঘাতে ক্ষতিগ্রস্ত হয়।"),
  gap("Many die within a few ___.", "years", "'Many die within a few years.'", "অনেক গাছ কয়েক বছরের মধ্যেই মারা যায়।"),
  gap("Watering during the first ___ is crucial.", ["three years", "3 years"], "'Watering and care during the first three years are crucial.'", "প্রথম তিন বছর পানি দেওয়া খুব জরুরি।"),
  gap("Experts say protecting existing ___ can be better than planting many new ones.", "large trees", "'It is often better to protect existing large trees.'", "নতুন অনেক গাছের চেয়ে বিদ্যমান বড় গাছ রক্ষা করা প্রায়ই ভালো।"),
 ]),
]),
rpart("Bringing Back the Mammoth?", [
 ("", "For decades, bringing an extinct animal back to life belonged to science fiction. Today, several research groups claim that 'de-extinction' is within reach. One company aims to create elephants that carry woolly mammoth genes and could survive in the Arctic; others are working on the passenger pigeon, a bird that once filled North American skies in flocks of billions but died out in 1914. I believe these projects deserve far more skepticism than they usually receive."),
 ("", "First, it is important to be clear about what would actually be created. Since no living mammoth cells exist, scientists plan to edit the genes of Asian elephants, the mammoth's closest living relative, to give them features such as thick hair and a layer of fat. The result would be a cold-adapted elephant, not a mammoth. It would also lack the behavior that mammoths learned from their herds over thousands of years."),
 ("", "The one animal that has, briefly, been brought back shows the difficulties. In 2003, scientists in Spain cloned a Pyrenean ibex, a type of wild goat whose last member had died three years earlier, using frozen cells. The young animal died within minutes of birth because of a defect in its lungs. Cloning remains inefficient, with many attempts needed for each live birth."),
 ("", "Supporters argue that restored species could help ecosystems. Herds of cold-adapted elephants, they suggest, might trample snow and knock down trees in the Arctic, helping grasslands to return and keeping the frozen ground below from thawing. This is an interesting idea, but it would require thousands of animals and many decades, and elephants grow and reproduce very slowly."),
 ("", "My main concern is cost. Conservation budgets are small, and every dollar spent on reviving the dead is a dollar not spent on protecting the living. Thousands of species are threatened today, often for reasons such as habitat loss that we already know how to address. There is also a risk that the promise of de-extinction will make extinction seem less permanent, and therefore less serious, to the public and to governments."),
 ("", "That said, the research is not without value. The same genetic tools may help endangered species that have lost much of their genetic diversity, for example by restoring variation from preserved samples. Some projects are largely funded by private investors who would not otherwise give money to conservation. If de-extinction research is to continue, its greatest contribution may be the methods it develops for saving species that still exist."),
], [
 group(YNNG, [
  yn("De-extinction projects are often treated with too little doubt.", "YES", "'These projects deserve far more skepticism than they usually receive.'", "ডি-এক্সটিংশন প্রকল্পগুলোকে যথেষ্ট সন্দেহের চোখে দেখা হয় না: হ্যাঁ।"),
  yn("A gene-edited elephant would be a true mammoth.", "NO", "'The result would be a cold-adapted elephant, not a mammoth.'", "জিন-সম্পাদিত হাতি আসল ম্যামথ হবে: না।"),
  yn("The passenger pigeon project is more likely to succeed than the mammoth project.", "NOT GIVEN", "The writer does not compare the chances of the two projects.", "প্যাসেঞ্জার পায়রা প্রকল্প ম্যামথ প্রকল্পের চেয়ে বেশি সফল হবে কিনা: উল্লেখ নেই।"),
  yn("Money spent on de-extinction could be better used to protect living species.", "YES", "'Every dollar spent on reviving the dead is a dollar not spent on protecting the living.'", "এই অর্থ জীবিত প্রজাতি রক্ষায় ভালোভাবে ব্যবহার করা যেত: হ্যাঁ।"),
  yn("De-extinction research has no useful results at all.", "NO", "'The research is not without value.'", "ডি-এক্সটিংশন গবেষণার কোনো উপকার নেই: না।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("Why do scientists plan to use Asian elephants?", ["They are easy to clone.", "They are the mammoth's closest living relative.", "They already live in the Arctic.", "They are endangered."], "B", "'Asian elephants, the mammoth's closest living relative.'", "এশীয় হাতি ম্যামথের নিকটতম জীবিত আত্মীয়।"),
  mcq("What happened to the cloned Pyrenean ibex?", ["It lived for three years.", "It died minutes after birth.", "It was released into the wild.", "It had healthy offspring."], "B", "'The young animal died within minutes of birth.'", "ক্লোন করা আইবেক্স জন্মের কয়েক মিনিটের মধ্যে মারা যায়।"),
  mcq("Why is the writer doubtful about using elephants to protect Arctic grasslands?", ["Elephants cannot live in the cold.", "It would need many animals and a long time.", "Grasslands are not useful.", "Trees would grow faster."], "B", "'It would require thousands of animals and many decades.'", "অনেক প্রাণী ও দীর্ঘ সময় লাগবে বলে লেখক সন্দিহান।"),
  mcq("What does the writer suggest may be the greatest benefit of the research?", ["bringing back the mammoth", "methods that help existing species", "attracting tourists", "making cloning cheaper for farms"], "B", "'Its greatest contribution may be the methods it develops for saving species that still exist.'", "সবচেয়ে বড় লাভ হতে পারে বিদ্যমান প্রজাতি রক্ষার পদ্ধতি।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("Passenger pigeons", "C", "'Once filled North American skies in flocks of billions but died out in 1914.'", "প্যাসেঞ্জার পায়রা একসময় কোটি কোটি সংখ্যায় ছিল, 1914 সালে বিলুপ্ত হয়।"),
  m("A gene-edited elephant would not have", "E", "'It would also lack the behavior that mammoths learned from their herds.'", "জিন-সম্পাদিত হাতির ম্যামথের শেখা আচরণ থাকবে না।"),
  m("Cloning is still", "A", "'Cloning remains inefficient, with many attempts needed for each live birth.'", "ক্লোনিং এখনো অদক্ষ।"),
  m("Elephants are a slow solution because they", "G", "'Elephants grow and reproduce very slowly.'", "হাতি ধীরে বড় হয় ও বংশবৃদ্ধি করে।"),
  m("The promise of de-extinction might make extinction", "D", "'Make extinction seem less permanent, and therefore less serious.'", "ডি-এক্সটিংশনের আশা বিলুপ্তিকে কম গুরুতর মনে করাতে পারে।"),
 ], options=[("A", "inefficient, needing many attempts."), ("B", "cheaper than protecting habitats."), ("C", "once lived in huge flocks."), ("D", "seem less serious."),
             ("E", "the behavior learned in herds."), ("F", "funded mainly by governments."), ("G", "grow and reproduce slowly.")]),
]),
]
