from lib import *
from reading_ac_t1 import TFNG, YNNG

PARTS = [
rpart("The Story of Rubber", [
 ("", "Rubber is so common today, in tires, shoes, gloves and countless other products, that it is easy to forget its origins in the rainforests of Central and South America. Long before Europeans arrived, peoples such as the Olmec and later the Maya collected the milky sap, or latex, of rubber trees and used it to make waterproof cloth, containers and the heavy balls used in their ritual ball games, some of which date back more than three thousand years."),
 ("", "European explorers were fascinated by the bouncing balls, but for centuries rubber had few practical uses in Europe. Natural rubber has a serious weakness: it becomes sticky and smelly in hot weather and hard and brittle in the cold. Early raincoats made with rubber were famously unpleasant to wear in summer."),
 ("", "The breakthrough came in 1839, when the American inventor Charles Goodyear, after years of failed experiments, found that heating rubber with sulfur made it strong, elastic and stable at different temperatures. The process became known as vulcanization, after the Roman god of fire. Goodyear, however, gained little from his discovery; he spent years in legal disputes and died in debt."),
 ("", "Demand for rubber exploded in the late nineteenth century with the invention of the bicycle and then the car, both of which needed rubber tires. At first, almost all rubber came from wild trees in the Amazon, and the trade made some people enormously rich while the workers who collected it were often treated brutally. In 1876, an Englishman named Henry Wickham took tens of thousands of rubber tree seeds from Brazil to London. Seedlings grown from them were sent to British colonies in Southeast Asia, where vast plantations were established, and within a few decades Asia had replaced the Amazon as the world's main source of natural rubber."),
 ("", "During the Second World War, Japan occupied much of Southeast Asia, cutting off most of the Allied countries' supply. In response, the United States launched a huge program to produce synthetic rubber from oil. Today more than half of the rubber used worldwide is synthetic, although natural rubber is still preferred for some products, such as aircraft tires, because of its strength and resistance to heat."),
 ("", "Rubber production now faces new challenges. Plantations have replaced large areas of tropical forest, and most rubber trees grown in Asia are genetically very similar, which makes them vulnerable to disease. Researchers are therefore looking for alternative sources, including a type of dandelion whose roots contain latex."),
], [
 group(TFNG, [
  tf("The Maya used rubber to make waterproof items.", "TRUE", "'Used it to make waterproof cloth, containers...'", "মায়ারা রাবার দিয়ে জলরোধী জিনিস বানাত: সত্য।"),
  tf("Natural rubber performs well in both hot and cold weather.", "FALSE", "'It becomes sticky... in hot weather and hard and brittle in the cold.'", "প্রাকৃতিক রাবার গরম ও ঠান্ডা দুই আবহাওয়ায় ভালো কাজ করে: মিথ্যা।"),
  tf("Goodyear became very rich from vulcanization.", "FALSE", "'Goodyear, however, gained little from his discovery... and died in debt.'", "ভালকানাইজেশন থেকে গুডইয়ার খুব ধনী হন: মিথ্যা।"),
  tf("Rubber workers in the Amazon were often badly treated.", "TRUE", "'The workers who collected it were often treated brutally.'", "আমাজনের রাবার শ্রমিকদের সাথে প্রায়ই খারাপ আচরণ করা হত: সত্য।"),
  tf("Wickham was paid by the British government to collect the seeds.", "NOT GIVEN", "Who paid Wickham is not mentioned.", "উইকহ্যামকে ব্রিটিশ সরকার টাকা দিয়েছিল কিনা: উল্লেখ নেই।"),
  tf("Most rubber used today is synthetic.", "TRUE", "'Today more than half of the rubber used worldwide is synthetic.'", "আজকের বেশিরভাগ রাবার কৃত্রিম: সত্য।"),
  tf("Asian rubber trees have a lot of genetic variety.", "FALSE", "'Most rubber trees grown in Asia are genetically very similar.'", "এশিয়ার রাবার গাছে জিনগত বৈচিত্র্য অনেক: মিথ্যা।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("The milky sap of rubber trees is called ___.", "latex", "'The milky sap, or latex, of rubber trees.'", "রাবার গাছের দুধের মতো রসকে ল্যাটেক্স বলে।"),
  gap("Goodyear heated rubber with ___.", "sulfur", "'Heating rubber with sulfur.'", "গুডইয়ার রাবার সালফারের সাথে গরম করেন।"),
  gap("Vulcanization is named after the Roman god of ___.", "fire", "'After the Roman god of fire.'", "ভালকানাইজেশন রোমান আগুনের দেবতার নামে।"),
  gap("Demand grew with the bicycle and the car, which needed rubber ___.", "tires", "'Both of which needed rubber tires.'", "সাইকেল ও গাড়ির টায়ারের জন্য চাহিদা বেড়েছিল।"),
  gap("In the war, the United States made synthetic rubber from ___.", "oil", "'To produce synthetic rubber from oil.'", "যুদ্ধে যুক্তরাষ্ট্র তেল থেকে কৃত্রিম রাবার তৈরি করে।"),
  gap("One possible new source is a type of ___.", "dandelion", "'A type of dandelion whose roots contain latex.'", "নতুন একটি সম্ভাব্য উৎস এক ধরনের ড্যান্ডেলিয়ন।"),
 ]),
]),
rpart("Science by the Public", [
 ("A", "For most of history, science was done by a small number of professionals and wealthy amateurs. Today, millions of ordinary people contribute to real research through 'citizen science' projects, collecting data, classifying images or solving puzzles on their computers and phones."),
 ("B", "Some of these projects have a long history. In the United States, the Christmas Bird Count, in which volunteers count the birds they see over a single day, began in 1900 and still runs every winter. Its records, gathered over more than a century, have helped scientists show how the ranges of many bird species have shifted northwards as the climate has warmed."),
 ("C", "The internet has made citizen science far larger. In 2007, astronomers launched Galaxy Zoo, a website that asked the public to classify images of galaxies by their shape. They expected the task to take years, but more than a hundred thousand volunteers classified around a million galaxies within the first year. Volunteers also made unexpected discoveries: a Dutch schoolteacher noticed a strange glowing green cloud in one image, which turned out to be a previously unknown type of object."),
 ("D", "Other projects use games. In Foldit, players compete to fold virtual proteins into their most stable shapes. In 2011, players worked out in about three weeks the structure of an enzyme from a virus related to HIV, a problem that had puzzled scientists for many years. Their success showed that human intuition, combined with computers, can sometimes solve problems that computers alone cannot."),
 ("E", "Citizen science has limitations. Data collected by volunteers can be less consistent than data from trained researchers, for example because people count birds with different levels of skill. Scientists deal with this by giving clear instructions, asking several volunteers to classify the same item and using statistical methods to check for errors."),
 ("F", "There are also questions about who takes part. Volunteers tend to be older, better educated and wealthier than the general population, and they often live in particular regions. As a result, some areas, especially in poorer countries, are poorly covered. Projects that use simple mobile phone apps are trying to widen participation."),
 ("G", "Beyond the data, many researchers value the effect citizen science has on participants. Volunteers often report learning a great deal and feeling more connected to nature or to science. In this way, citizen science may help to build public trust in research at a time when that trust cannot be taken for granted."),
], [
 group("The passage has seven paragraphs, A to G. Which paragraph contains the following information? You may use any letter more than once.", [
  m("ways of making volunteer data more reliable", "E", "'Giving clear instructions, asking several volunteers to classify the same item...'", "স্বেচ্ছাসেবকের তথ্য নির্ভরযোগ্য করার উপায়: E।"),
  m("an example of a discovery made by a non-scientist", "C", "'A Dutch schoolteacher noticed a strange glowing green cloud.'", "অবিজ্ঞানীর আবিষ্কারের উদাহরণ: C।"),
  m("evidence of a long-term effect of climate change", "B", "'The ranges of many bird species have shifted northwards as the climate has warmed.'", "জলবায়ু পরিবর্তনের দীর্ঘমেয়াদি প্রমাণ: B।"),
  m("a description of who usually takes part", "F", "'Volunteers tend to be older, better educated and wealthier.'", "সাধারণত কারা অংশ নেয়: F।"),
  m("a benefit for the volunteers themselves", "G", "'Volunteers often report learning a great deal and feeling more connected.'", "স্বেচ্ছাসেবকদের নিজেদের লাভ: G।"),
 ], options=[("A", "Paragraph A"), ("B", "Paragraph B"), ("C", "Paragraph C"), ("D", "Paragraph D"), ("E", "Paragraph E"), ("F", "Paragraph F"), ("G", "Paragraph G")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("When did the Christmas Bird Count begin?", ["in 1900", "in 1950", "in 2007", "in 2011"], "A", "'Began in 1900.'", "ক্রিসমাস বার্ড কাউন্ট ১৯০০ সালে শুরু।"),
  mcq("What surprised the Galaxy Zoo astronomers?", ["Nobody took part.", "Volunteers worked much faster than expected.", "The galaxies were all the same shape.", "The website was too expensive."], "B", "'They expected the task to take years, but... around a million galaxies within the first year.'", "স্বেচ্ছাসেবকরা প্রত্যাশার চেয়ে অনেক দ্রুত কাজ করে।"),
  mcq("What did the Foldit result show?", ["Computers are always better than people.", "Human intuition with computers can solve some hard problems.", "Games are not useful for science.", "HIV has been cured."], "B", "'Human intuition, combined with computers, can sometimes solve problems that computers alone cannot.'", "মানুষের অন্তর্দৃষ্টি ও কম্পিউটার মিলে কঠিন সমস্যা সমাধান করতে পারে।"),
  mcq("Why are some areas poorly covered by citizen science?", ["Birds do not live there.", "Volunteers often come from particular groups and regions.", "Scientists exclude them.", "The internet is banned there."], "B", "'They often live in particular regions... some areas, especially in poorer countries, are poorly covered.'", "স্বেচ্ছাসেবকরা নির্দিষ্ট গোষ্ঠী ও অঞ্চলের হওয়ায়।"),
 ]),
 group("Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("Galaxy Zoo asked the public to classify galaxies by their ___.", "shape", "'Classify images of galaxies by their shape.'", "গ্যালাক্সি জু আকার অনুযায়ী গ্যালাক্সি বাছাই করতে বলে।"),
  gap("Foldit players fold virtual ___.", "proteins", "'Players compete to fold virtual proteins.'", "ফোল্ডইট খেলোয়াড়রা ভার্চুয়াল প্রোটিন ভাঁজ করে।"),
  gap("Volunteer data can be less ___ than professional data.", "consistent", "'Can be less consistent than data from trained researchers.'", "স্বেচ্ছাসেবকের তথ্য কম সামঞ্জস্যপূর্ণ হতে পারে।"),
  gap("Citizen science may help to build public ___ in research.", "trust", "'Help to build public trust in research.'", "নাগরিক বিজ্ঞান গবেষণায় জনআস্থা গড়তে পারে।"),
 ]),
]),
rpart("Do We Still Need Zoos?", [
 ("", "Zoos have changed enormously since the days when animals were kept in bare cages for the entertainment of visitors. Many modern zoos describe themselves as centers for conservation, education and research. Yet critics argue that keeping wild animals in captivity can never be justified. Having considered both sides, I believe that good zoos still have an important role, but that many animals should not be kept in them at all."),
 ("", "The strongest argument for zoos is their contribution to saving species. Several animals that had disappeared from the wild survived only because of breeding programs in captivity. The Arabian oryx, a desert antelope, was hunted to extinction in the wild by 1972, but animals bred in zoos were later released in Oman and other countries. Similarly, the California condor fell to just 22 birds in the 1980s; all of them were taken into captivity, and today there are several hundred, many flying free."),
 ("", "Critics respond that such successes are rare, and that most animals in zoos belong to species that are not endangered. This is a fair criticism. Too many zoos still keep animals mainly because they attract visitors, rather than because their presence helps conservation."),
 ("", "Some animals clearly suffer in captivity. Elephants, which in the wild may walk many kilometers a day and live in large family groups, often show signs of stress in zoos, such as repeated swaying. Large predators that roam widely, such as polar bears, face similar problems. In my view, zoos should stop keeping such animals unless they can provide very large, natural spaces."),
 ("", "The argument from education is weaker than zoos often claim. It is true that seeing a living animal can make a strong impression, especially on children. But studies of what visitors actually learn have produced mixed results, and high-quality documentaries can now show animals' natural behavior far better than any enclosure."),
 ("", "Perhaps the most valuable role of modern zoos is one that visitors rarely see: research and funding for conservation in the wild. Some zoos support projects to protect habitats, train rangers and study diseases that threaten wild populations. If zoos are to have a future, it should be built on this work, with fewer species, better conditions and a clear link to protecting animals in their natural homes."),
], [
 group(YNNG, [
  yn("Keeping wild animals in captivity can never be justified.", "NO", "The writer believes 'good zoos still have an important role'.", "বন্য প্রাণী বন্দি রাখা কখনো যুক্তিসঙ্গত নয়: না।"),
  yn("Breeding programs have saved some species from extinction.", "YES", "'Several animals... survived only because of breeding programs in captivity.'", "প্রজনন কর্মসূচি কিছু প্রজাতিকে বাঁচিয়েছে: হ্যাঁ।"),
  yn("Most animals kept in zoos belong to endangered species.", "NO", "The writer accepts as 'a fair criticism' that most animals in zoos are not endangered.", "চিড়িয়াখানার বেশিরভাগ প্রাণী বিপন্ন প্রজাতির: না।"),
  yn("Zoos should stop keeping elephants unless they can provide very large, natural spaces.", "YES", "'Zoos should stop keeping such animals unless they can provide very large, natural spaces.'", "বড় প্রাকৃতিক জায়গা না থাকলে হাতি রাখা বন্ধ করা উচিত: হ্যাঁ।"),
  yn("Children learn more from zoos than adults do.", "NOT GIVEN", "The writer does not compare what children and adults learn.", "শিশুরা বড়দের চেয়ে বেশি শেখে কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What happened to the Arabian oryx?", ["It was never in danger.", "It was released into the wild after breeding in zoos.", "It still lives only in zoos.", "It was moved from Oman to zoos."], "B", "'Animals bred in zoos were later released in Oman and other countries.'", "চিড়িয়াখানায় জন্মানো অরিক্স পরে বনে ছাড়া হয়।"),
  mcq("How many California condors were left in the 1980s?", ["12", "22", "several hundred", "over a thousand"], "B", "'The California condor fell to just 22 birds in the 1980s.'", "১৯৮০-এর দশকে মাত্র ২২টি কনডর বাকি ছিল।"),
  mcq("What sign of stress in elephants does the writer mention?", ["loss of appetite", "repeated swaying", "aggression toward visitors", "sleeping all day"], "B", "'Such as repeated swaying.'", "বারবার দোলা মানসিক চাপের লক্ষণ।"),
  mcq("Why does the writer consider the education argument weak?", ["Children dislike zoos.", "Research on visitor learning shows mixed results.", "Zoos have no information signs.", "Documentaries are too expensive."], "B", "'Studies of what visitors actually learn have produced mixed results.'", "দর্শনার্থীরা কী শেখে তা নিয়ে গবেষণার ফল মিশ্র।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("Modern zoos often describe themselves", "D", "'Many modern zoos describe themselves as centers for conservation, education and research.'", "আধুনিক চিড়িয়াখানা নিজেদের সংরক্ষণ কেন্দ্র বলে।"),
  m("Many zoos keep animals mainly", "A", "'Mainly because they attract visitors.'", "অনেক চিড়িয়াখানা দর্শক টানতে প্রাণী রাখে।"),
  m("Polar bears", "G", "'Large predators that roam widely, such as polar bears, face similar problems.'", "মেরু ভালুকও একই সমস্যায় পড়ে।"),
  m("High-quality documentaries", "C", "'Can now show animals' natural behavior far better than any enclosure.'", "ভালো প্রামাণ্যচিত্র প্রাণীর স্বাভাবিক আচরণ ভালো দেখায়।"),
  m("The future of zoos should be based on", "F", "'It should be built on this work... a clear link to protecting animals in their natural homes.'", "চিড়িয়াখানার ভবিষ্যৎ বন্য প্রাণী সংরক্ষণের কাজের উপর।"),
 ], options=[("A", "because they attract visitors."), ("B", "are the best way to teach children."), ("C", "can show natural behavior better than enclosures."), ("D", "as centers for conservation, education and research."),
             ("E", "should be released into cities."), ("F", "conservation work in the wild."), ("G", "face problems similar to elephants in captivity.")]),
]),
]
