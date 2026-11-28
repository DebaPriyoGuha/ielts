from lib import *

TFNG = "Do the following statements agree with the information in the passage? Choose TRUE if the statement agrees with the information, FALSE if the statement contradicts the information, or NOT GIVEN if there is no information on this."
YNNG = "Do the following statements agree with the views of the writer? Choose YES if the statement agrees with the views of the writer, NO if the statement contradicts the views of the writer, or NOT GIVEN if it is impossible to say what the writer thinks about this."

PARTS = [
rpart("The Rise of the Bicycle", [
 ("", "The bicycle is so familiar today that it is easy to forget how recent and how surprising an invention it was. Its history is a story of many inventors, each solving one problem and often creating another."),
 ("", "The first two-wheeled machine was built in 1817 by Karl Drais, a German civil servant. His 'running machine' had no pedals. The rider sat on a wooden frame and pushed along the ground with his feet, rather like a child on a balance bike. Drais hoped it would replace the horse, which had become expensive to feed after a series of poor harvests. The machine was briefly fashionable, but it was heavy, and riders were soon banned from pavements in several cities because they endangered people walking."),
 ("", "Pedals arrived in the 1860s, when French makers fixed cranks directly to the front wheel. These machines were called velocipedes, but the English gave them a more honest name: 'boneshakers'. With iron tires on rough roads, a ride was extremely uncomfortable."),
 ("", "Because the pedals turned the front wheel directly, one turn of the pedals moved the machine only as far as the wheel's circumference. To go faster, makers simply made the front wheel bigger. The result, in the 1870s, was the high-wheeler, later nicknamed the 'penny-farthing' after two British coins of very different sizes. Its front wheel could be one and a half meters across. It was fast, but the rider sat high above the ground, and a stone or a hole in the road could throw him over the handlebars. Riding it was largely a sport for young, wealthy men."),
 ("", "The solution came in 1885 with the Rover 'safety bicycle', designed by John Kemp Starley in England. It had two wheels of similar size and a chain that drove the rear wheel. Gears allowed a small wheel to travel as fast as a large one, and the rider's feet could reach the ground. The basic shape of the Rover is still the shape of most bicycles today."),
 ("", "Comfort improved greatly three years later, when John Boyd Dunlop, a Scottish vet living in Ireland, developed a practical air-filled tire, at first to make his young son's tricycle less bumpy. The pneumatic tire made cycling smooth enough for long journeys."),
 ("", "By the 1890s, cycling had become a craze in Europe and North America. For the first time, ordinary people could travel many kilometers without a horse. The bicycle had a particularly strong effect on women. It gave them freedom to travel alone, and it encouraged a move away from long, heavy skirts towards more practical clothing. In 1896 the American campaigner Susan B. Anthony said that the bicycle had done more to free women than anything else in the world."),
 ("", "Cycling clubs also pushed governments to improve roads. In both Britain and the United States, the demand for smooth surfaces came from cyclists years before the motor car became common, and some of the first car manufacturers had begun as bicycle makers."),
], [
 group(TFNG, [
  tf("Drais hoped his machine would be a cheaper alternative to horses.", "TRUE", "'Drais hoped it would replace the horse, which had become expensive to feed after a series of poor harvests.'", "ড্রাইস ঘোড়ার সস্তা বিকল্প চেয়েছিলেন: সত্য।"),
  tf("Drais's running machine was popular for many decades.", "FALSE", "It was 'briefly fashionable', so not for many decades.", "ড্রাইসের যন্ত্র বহু দশক জনপ্রিয় ছিল: মিথ্যা, অল্প সময়ের জন্য।"),
  tf("The name 'boneshaker' came from French makers.", "FALSE", "'The English gave them a more honest name: boneshakers.' The French called them velocipedes.", "'বোনশেকার' নাম দিয়েছিল ইংরেজরা, ফরাসিরা নয়: মিথ্যা।"),
  tf("Penny-farthing riders were often injured in accidents.", "NOT GIVEN", "The passage says a rider could be thrown over the handlebars, but gives no information on how often riders were injured.", "পেনি-ফার্দিং চালকরা প্রায়ই আহত হতো কিনা বলা নেই: উল্লেখ নেই।"),
  tf("The Rover safety bicycle had a chain connected to the rear wheel.", "TRUE", "'A chain that drove the rear wheel.'", "রোভার সাইকেলে চেইন পেছনের চাকা চালাত: সত্য।"),
  tf("Dunlop first made air-filled tires for racing bicycles.", "FALSE", "He made them 'at first to make his young son's tricycle less bumpy.'", "ডানলপ প্রথমে রেসিং সাইকেলের জন্য টায়ার বানান: মিথ্যা, ছেলের ট্রাইসাইকেলের জন্য।"),
  tf("Bicycles were more popular in Europe than in North America in the 1890s.", "NOT GIVEN", "The passage says cycling was a craze in both places but does not compare them.", "1890-এর দশকে ইউরোপে উত্তর আমেরিকার চেয়ে বেশি জনপ্রিয় ছিল কিনা: উল্লেখ নেই।"),
 ]),
 group("Complete the sentences below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("Riders of the running machine were banned from ___ in some cities.", "pavements", "'Riders were soon banned from pavements in several cities.'", "রানিং মেশিন চালকদের কিছু শহরে ফুটপাতে নিষিদ্ধ করা হয়।"),
  gap("Velocipedes were uncomfortable because they had ___ on rough roads.", ["iron tires", "iron tires"], "'With iron tires on rough roads, a ride was extremely uncomfortable.'", "ভেলোসিপিড অস্বস্তিকর ছিল লোহার টায়ারের কারণে।"),
  gap("The penny-farthing was named after two British ___.", "coins", "'Nicknamed... after two British coins of very different sizes.'", "পেনি-ফার্দিং নামটি দুটি ব্রিটিশ মুদ্রা থেকে।"),
  gap("On the safety bicycle, ___ let a small wheel go as fast as a large one.", "gears", "'Gears allowed a small wheel to travel as fast as a large one.'", "সেফটি সাইকেলে গিয়ার ছোট চাকাকে বড় চাকার মতো দ্রুত করে।"),
  gap("Cycling encouraged women to wear more practical ___.", "clothing", "'Towards more practical clothing.'", "সাইকেল নারীদের আরও ব্যবহারিক পোশাক পরতে উৎসাহিত করে।"),
  gap("In Britain and the US, cyclists demanded better ___ before cars became common.", ["roads", "smooth surfaces", "surfaces"], "'Cycling clubs also pushed governments to improve roads.'", "গাড়ি জনপ্রিয় হওয়ার আগেই সাইকেল চালকরা ভালো রাস্তা দাবি করেছিল।"),
 ]),
]),
rpart("Farming Upwards", [
 ("A", "As the world's population grows and more people move to cities, some scientists and entrepreneurs believe that the future of farming lies not in fields but in buildings. In vertical farms, crops grow in stacked layers inside warehouses or towers, under artificial light, with no soil at all. The idea was popularized around the year 2000 by Dickson Despommier, a professor in New York, who challenged his students to design a skyscraper that could feed a city."),
 ("B", "Most vertical farms use hydroponics, in which plant roots sit in water containing all the nutrients they need. Some use aeroponics, in which a fine mist is sprayed onto the roots. Water that is not taken up by the plants is collected and used again, so these farms can use far less water than traditional agriculture, by some estimates over ninety percent less. Because the buildings are sealed, pests are rare and pesticides are usually unnecessary."),
 ("C", "Light is provided by LEDs, which have become much cheaper and more efficient over the past twenty years. Growers can adjust the color of the light, the temperature and the humidity to suit each crop, and they can harvest all year round, regardless of the weather outside. Leafy greens such as lettuce and basil grow especially well, as they are small, grow quickly and are mostly water, so they sell at a good price for their weight."),
 ("D", "Supporters point out that vertical farms can be built close to the people who eat their produce. Lettuce grown in a city warehouse can reach a supermarket within hours rather than days, so less of it spoils on the way. In countries with little farmland, such as Singapore, or harsh climates, such as the Gulf states, indoor farming may also reduce dependence on imported food."),
 ("E", "The biggest problem is energy. Sunlight is free; electric light is not. A field of wheat receives enormous amounts of energy from the sun, and replacing that with electricity would be extremely costly. This is why vertical farms grow salad leaves and herbs rather than staple crops such as wheat, rice or potatoes, which need a great deal of light and fetch low prices. Critics also note that unless the electricity comes from renewable sources, the carbon footprint of indoor vegetables can be higher than that of field-grown ones."),
 ("F", "The economics have proved difficult. After years of rapid investment, several well-known vertical farming companies closed or went bankrupt around 2023, as energy prices rose and investors lost patience. Others have survived by building smaller farms, using more automation to cut labor costs, or partnering with energy producers. Most experts now see vertical farming not as a replacement for traditional agriculture, but as a useful addition for certain crops in certain places."),
], [
 group("The passage has six paragraphs, A to F. Choose the correct heading for each paragraph from the list of headings below.", [
  m("Paragraph A", "iv", "Paragraph A introduces the idea of farming in buildings and where it came from.", "অনুচ্ছেদ A: ধারণাটি কী এবং কোথা থেকে এসেছে।"),
  m("Paragraph B", "vii", "It explains growing without soil and how water is saved.", "অনুচ্ছেদ B: মাটি ছাড়া চাষ ও পানি সাশ্রয়।"),
  m("Paragraph C", "i", "It describes how growers control light and conditions, and which crops suit this.", "অনুচ্ছেদ C: আলো ও পরিবেশ নিয়ন্ত্রণ।"),
  m("Paragraph D", "viii", "Benefits of being close to consumers and for countries with little farmland.", "অনুচ্ছেদ D: ভোক্তার কাছে থাকার সুবিধা।"),
  m("Paragraph E", "ii", "It explains why energy costs limit what can be grown.", "অনুচ্ছেদ E: শক্তি খরচ ফসলের ধরন সীমিত করে।"),
  m("Paragraph F", "v", "Companies failed and the industry adjusted its ambitions.", "অনুচ্ছেদ F: ব্যবসায়িক কষ্ট ও নতুন বাস্তবতা।"),
 ], options=[("i", "Controlling the growing environment"), ("ii", "Why only some crops are suitable"), ("iii", "Government support for urban farms"),
             ("iv", "A new place to grow food"), ("v", "Business setbacks and a more modest future"), ("vi", "The dangers of pesticides"),
             ("vii", "Growing without soil"), ("viii", "Advantages of being near customers"), ("ix", "The history of greenhouses")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("According to paragraph B, pesticides are rarely needed because", ["the plants are genetically modified.", "the buildings are sealed.", "the water contains chemicals.", "LED light kills insects."], "B",
      "'Because the buildings are sealed, pests are rare and pesticides are usually unnecessary.'", "কীটনাশক লাগে না কারণ ভবনগুলো বন্ধ (sealed)।"),
  mcq("Leafy greens are profitable for vertical farms partly because they", ["need no light.", "sell at a good price for their weight.", "can be stored for months.", "grow in soil."], "B",
      "'They are small, grow quickly and are mostly water, so they sell at a good price for their weight.'", "শাক-পাতা লাভজনক কারণ ওজনের তুলনায় ভালো দামে বিক্রি হয়।"),
  mcq("The writer mentions Singapore as an example of a country with", ["a harsh climate.", "little farmland.", "cheap electricity.", "many vertical farm companies."], "B",
      "'In countries with little farmland, such as Singapore.' The Gulf states are the harsh-climate example.", "সিঙ্গাপুর: কম কৃষিজমির দেশের উদাহরণ।"),
  mcq("What do most experts now think about vertical farming?", ["It will replace traditional agriculture.", "It has no future.", "It is useful for some crops in some places.", "It should only use renewable energy."], "C",
      "'Not as a replacement for traditional agriculture, but as a useful addition for certain crops in certain places.'", "বিশেষজ্ঞদের মত: কিছু জায়গায় কিছু ফসলের জন্য উপযোগী সংযোজন।"),
 ]),
 group("Complete the summary below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("Vertical farms cannot easily grow staple crops such as wheat, because these need a lot of ___ and sell for low prices.", "light", "'Staple crops... which need a great deal of light and fetch low prices.'", "গমের মতো প্রধান ফসলে প্রচুর আলো লাগে।"),
  gap("If the electricity is not from ___ sources, indoor vegetables may have a larger carbon footprint.", "renewable", "'Unless the electricity comes from renewable sources.'", "বিদ্যুৎ নবায়নযোগ্য উৎস থেকে না এলে কার্বন পদচিহ্ন বেশি হতে পারে।"),
  gap("Some companies survived by using more ___ to reduce labor costs.", "automation", "'Using more automation to cut labor costs.'", "কিছু কোম্পানি স্বয়ংক্রিয়তা বাড়িয়ে শ্রম খরচ কমিয়ে টিকে আছে।"),
 ]),
]),
rpart("Too Much Choice?", [
 ("", "Common sense says that more choice is better. If a shop offers twenty kinds of jam instead of five, customers are more likely to find exactly what they want. Yet in 2000 two psychologists, Sheena Iyengar and Mark Lepper, published a study that seemed to show the opposite."),
 ("", "In a California supermarket, they set up a tasting table that offered either twenty-four flavors of jam or only six, changing the display every few hours. The larger display attracted more attention: about sixty percent of passing shoppers stopped, compared with forty percent for the small display. But when it came to buying, the result reversed. Around thirty percent of those who stopped at the small display bought a jar, while only about three percent of those at the large display did so."),
 ("", "The study became famous, and the idea of 'choice overload' spread far beyond psychology. Writers argued that too many options make people anxious, slow to decide and less satisfied with what they finally choose. Businesses cut the number of products they offered; some reported higher sales as a result."),
 ("", "The explanation seemed simple. Comparing options takes mental effort, and the effort grows quickly as the options increase. Faced with twenty-four jams, a shopper might worry about missing the best one and decide not to choose at all. Even after choosing, people may imagine that one of the many rejected options would have been better, and so enjoy their choice less."),
 ("", "In my view, however, the story became simpler than the evidence. When other researchers tried to repeat such experiments, the results were mixed. A 2010 review that combined the results of fifty studies found that, on average, the effect of having more options was close to zero. In some studies large choice sets reduced buying; in others they increased it."),
 ("", "This does not mean that choice overload is a myth. Rather, it appears only under certain conditions. It is more likely when people have no clear preferences, when the options are hard to compare, and when they feel they must make the right choice quickly. An expert who knows exactly what he wants, by contrast, benefits from a large selection, because he is more likely to find it."),
 ("", "There is a lesson here about how scientific findings travel. A striking single study, with a memorable story about jam, spread through books and business advice long before anyone had checked whether it held more generally. I would argue that this is not the fault of the original researchers, who described their findings carefully, but of the rest of us, who preferred a simple rule to a complicated truth."),
 ("", "For shops, the practical advice is therefore not simply to offer fewer products, but to make choosing easier: by grouping items into clear categories, by offering recommendations, and by helping customers understand how the options differ."),
], [
 group(YNNG, [
  yn("The large jam display was more successful at attracting shoppers.", "YES", "The writer reports that sixty percent stopped at the large display compared with forty percent, and accepts this.", "বড় প্রদর্শনী বেশি ক্রেতা আকর্ষণ করেছিল: হ্যাঁ।"),
  yn("Businesses that reduced their product range always increased their sales.", "NO", "'Some reported higher sales', not all; and the writer later argues the effect is not general.", "পণ্য কমানো সব ব্যবসার বিক্রি বেড়েছে: না, কিছু বলেছে।"),
  yn("The popular version of the choice overload idea is simpler than the evidence supports.", "YES", "'In my view, however, the story became simpler than the evidence.'", "জনপ্রিয় ধারণা প্রমাণের চেয়ে সরল: হ্যাঁ।"),
  yn("Choice overload does not exist.", "NO", "'This does not mean that choice overload is a myth. Rather, it appears only under certain conditions.'", "পছন্দের আধিক্য একেবারেই নেই: না, নির্দিষ্ট শর্তে আছে।"),
  yn("The original researchers exaggerated their results.", "NO", "The writer says it is 'not the fault of the original researchers, who described their findings carefully.'", "মূল গবেষকরা ফলাফল বাড়িয়ে বলেছেন: না।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What percentage of shoppers who stopped at the small display bought jam?", ["about 3 percent", "about 30 percent", "about 40 percent", "about 60 percent"], "B",
      "'Around thirty percent of those who stopped at the small display bought a jar.'", "ছোট প্রদর্শনীতে থামা ক্রেতাদের প্রায় 30% কিনেছে।"),
  mcq("According to the passage, people may enjoy their choice less because they", ["paid too much.", "imagine a rejected option was better.", "were given too little information.", "chose too quickly."], "B",
      "'People may imagine that one of the many rejected options would have been better, and so enjoy their choice less.'", "বাদ দেওয়া কোনো বিকল্প ভালো ছিল ভেবে পছন্দে কম আনন্দ পায়।"),
  mcq("What did the 2010 review find?", ["More options always reduce buying.", "More options always increase buying.", "On average, the effect was close to zero.", "The jam study was dishonest."], "C",
      "'On average, the effect of having more options was close to zero.'", "2010 সালের পর্যালোচনা: গড় প্রভাব প্রায় শূন্য।"),
  mcq("Why does an expert benefit from a large selection?", ["He has more time.", "He knows what he wants and is more likely to find it.", "He enjoys comparing options.", "He is less anxious."], "B",
      "'An expert who knows exactly what he wants... benefits from a large selection, because he is more likely to find it.'", "বিশেষজ্ঞ জানেন কী চান, তাই বড় সংগ্রহে তা পাওয়ার সম্ভাবনা বেশি।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("Choice overload is more likely when people", "C", "'When people have no clear preferences.'", "পছন্দ স্পষ্ট না থাকলে পছন্দের আধিক্য বেশি ঘটে।"),
  m("Comparing options becomes harder", "A", "'The effort grows quickly as the options increase.'", "বিকল্প বাড়লে তুলনা দ্রুত কঠিন হয়।"),
  m("The jam study spread through books and business advice", "F", "'Long before anyone had checked whether it held more generally.'", "জ্যাম গবেষণা যাচাইয়ের অনেক আগেই ছড়িয়ে পড়ে।"),
  m("The writer blames the general public for", "E", "'The rest of us, who preferred a simple rule to a complicated truth.'", "লেখক সাধারণ মানুষকে দোষ দেন জটিল সত্যের চেয়ে সরল নিয়ম পছন্দ করার জন্য।"),
  m("Shops can help customers by", "D", "'Grouping items into clear categories, by offering recommendations...'", "দোকান পণ্যকে স্পষ্ট শ্রেণিতে সাজিয়ে সাহায্য করতে পারে।"),
 ], options=[("A", "as the number of options increases."), ("B", "when products are cheap."), ("C", "have no clear preferences."),
             ("D", "grouping products into clear categories."), ("E", "preferring a simple rule to a complicated truth."),
             ("F", "before its results had been widely tested."), ("G", "because psychologists disagreed about it.")]),
]),
]
