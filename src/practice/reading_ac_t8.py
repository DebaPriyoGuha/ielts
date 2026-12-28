from lib import *
from reading_ac_t1 import TFNG, YNNG

PARTS = [
rpart("The Humble Pencil", [
 ("", "Few objects are as ordinary as the pencil, yet its history involves geology, war and clever chemistry. The story begins in the sixteenth century in Borrowdale, in the north of England, where local people discovered an unusually pure deposit of a soft, black mineral. Shepherds used it to mark their sheep, and it soon became valued for writing and drawing."),
 ("", "People at the time believed the mineral was a form of lead, and called it 'plumbago', from the Latin word for lead. It was in fact a form of carbon, later named graphite, from a Greek word meaning 'to write'. Nevertheless, the name stuck, and even today people speak of pencil 'lead', although pencils have never contained the metal."),
 ("", "Borrowdale graphite was so valuable that the mine was guarded, and at times it was opened only a few weeks a year to keep prices high. Pure sticks of graphite were wrapped in string or sheepskin, and later inserted into wooden holders, to keep fingers clean."),
 ("", "Elsewhere, graphite was much less pure. The crucial breakthrough came in France in the 1790s. During the wars between France and Britain, French artists and engineers could no longer obtain English graphite. The scientist Nicolas-Jacques Conté solved the problem by grinding lower-quality graphite into powder, mixing it with clay and water, and baking the mixture in a kiln. By changing the proportion of clay, he could make pencils harder or softer, a system that is still used today in grades such as HB."),
 ("", "Pencil making became an industry in the nineteenth century, especially in Germany and later the United States. In 1858, an American inventor received a patent for attaching an eraser to the end of a pencil. Around 1890, a European manufacturer began painting its best pencils yellow, a color that suggested quality and was soon copied by many other companies."),
 ("", "Despite computers and tablets, billions of pencils are still made every year. They are cheap, they work in any temperature and they never need charging. Some astronauts have used them, although broken tips and graphite dust can be a problem in zero gravity."),
], [
 group(TFNG, [
  tf("The Borrowdale mineral was first used by shepherds.", "TRUE", "'Shepherds used it to mark their sheep.'", "বোরোডেলের খনিজ প্রথমে মেষপালকরা ব্যবহার করত: সত্য।"),
  tf("Graphite is a form of lead.", "FALSE", "'It was in fact a form of carbon.'", "গ্রাফাইট সীসার একটি রূপ: মিথ্যা।"),
  tf("Modern pencils contain a small amount of lead.", "FALSE", "'Pencils have never contained the metal.'", "আধুনিক পেন্সিলে সামান্য সীসা থাকে: মিথ্যা।"),
  tf("The Borrowdale mine was sometimes opened for only a few weeks a year.", "TRUE", "'At times it was opened only a few weeks a year to keep prices high.'", "খনিটি কখনো বছরে মাত্র কয়েক সপ্তাহ খোলা থাকত: সত্য।"),
  tf("Conté was trained as an artist before becoming a scientist.", "NOT GIVEN", "His training is not described.", "কন্তে বিজ্ঞানী হওয়ার আগে শিল্পী ছিলেন কিনা: উল্লেখ নেই।"),
  tf("Adding more clay to the mixture changes the hardness of a pencil.", "TRUE", "'By changing the proportion of clay, he could make pencils harder or softer.'", "কাদার পরিমাণ বদলালে পেন্সিলের কাঠিন্য বদলায়: সত্য।"),
  tf("Pencils do not work well in very cold temperatures.", "FALSE", "'They work in any temperature.'", "খুব ঠান্ডায় পেন্সিল ভালো কাজ করে না: মিথ্যা।"),
 ]),
 group("Complete the notes below. Choose ONE WORD ONLY from the passage for each answer.", [
  gap("The name graphite comes from a Greek word meaning 'to ___'.", "write", "'From a Greek word meaning \"to write\".'", "গ্রাফাইট নামটি গ্রিক শব্দ 'লেখা' থেকে।"),
  gap("Early graphite sticks were wrapped in string or ___.", "sheepskin", "'Wrapped in string or sheepskin.'", "প্রথম দিকের কাঠি সুতা বা ভেড়ার চামড়ায় মোড়ানো হত।"),
  gap("Conté baked graphite and clay in a ___.", "kiln", "'Baking the mixture in a kiln.'", "কন্তে গ্রাফাইট ও কাদার মিশ্রণ চুল্লিতে পোড়ান।"),
  gap("In 1858 a patent was given for attaching an ___.", "eraser", "'A patent for attaching an eraser to the end of a pencil.'", "১৮৫৮ সালে পেন্সিলে ইরেজার লাগানোর পেটেন্ট দেওয়া হয়।"),
  gap("Yellow paint was used to suggest ___.", "quality", "'A color that suggested quality.'", "হলুদ রং মান বোঝাতে ব্যবহৃত হত।"),
  gap("In space, graphite ___ can cause problems.", "dust", "'Broken tips and graphite dust can be a problem in zero gravity.'", "মহাকাশে গ্রাফাইটের গুঁড়া সমস্যা করতে পারে।"),
 ]),
]),
rpart("Forests Between Land and Sea", [
 ("A", "Mangroves are trees and shrubs that grow along tropical and subtropical coasts, where the land meets the sea. Unlike most plants, they can survive in salty water and in soil that is flooded twice a day by the tide. They are found in more than a hundred countries, and the largest single mangrove forest, the Sundarbans, stretches across the border between Bangladesh and India."),
 ("B", "Life in such a place requires special adaptations. Some mangroves filter out most of the salt at their roots; others take it in and get rid of it through their leaves. Because waterlogged mud contains very little oxygen, many species send up aerial roots, which stick out of the mud like pencils and allow the roots below to breathe."),
 ("C", "Mangroves protect coastlines. Their dense tangle of roots slows down waves and traps sediment, reducing erosion and the damage caused by storms. After the Indian Ocean tsunami of 2004, several studies reported that villages behind healthy mangrove belts suffered less damage than those on exposed coasts, although scientists continue to debate how large this effect was."),
 ("D", "They are also nurseries for marine life. The calm, sheltered water among the roots provides food and protection for young fish, crabs and shrimp, many of which later move out to the open sea. Local fishing communities therefore depend heavily on mangroves, even if they fish far away from them."),
 ("E", "In recent years, mangroves have attracted attention for their role in climate change. Their waterlogged soils decay very slowly, so carbon from dead leaves and roots can remain buried for centuries. As a result, mangrove forests can store several times more carbon per hectare than many tropical forests on land."),
 ("F", "Despite their value, a large share of the world's mangroves has been lost in recent decades. The main causes have been clearing for shrimp farms and rice fields, and the expansion of coastal cities, ports and tourist resorts. When mangroves are cleared, much of the carbon stored in their soils is released into the atmosphere."),
 ("G", "Restoration projects are now under way in many countries, but they do not always succeed. In the past, many projects planted large numbers of young trees in places, such as open mudflats, where mangroves had never grown naturally, and most of the seedlings died. Experts now advise restoring the natural flow of tides and fresh water first, so that mangroves can return in suitable places on their own."),
], [
 group("The passage has seven paragraphs, A to G. Which paragraph contains the following information? You may use any letter more than once.", [
  m("a reason why some restoration attempts have failed", "G", "'Planted... where mangroves had never grown naturally, and most of the seedlings died.'", "পুনরুদ্ধারের চেষ্টা কেন ব্যর্থ হয়েছে: G।"),
  m("a description of how mangroves deal with low oxygen", "B", "'Aerial roots... allow the roots below to breathe.'", "কম অক্সিজেনে ম্যানগ্রোভ কীভাবে টিকে থাকে: B।"),
  m("an example of a natural disaster", "C", "'The Indian Ocean tsunami of 2004.'", "প্রাকৃতিক দুর্যোগের উদাহরণ: C।"),
  m("the location of the largest mangrove forest", "A", "'The Sundarbans, stretches across the border between Bangladesh and India.'", "সবচেয়ে বড় ম্যানগ্রোভ বনের অবস্থান: A।"),
  m("the effect of clearing mangroves on the atmosphere", "F", "'Much of the carbon stored in their soils is released into the atmosphere.'", "ম্যানগ্রোভ কাটলে বায়ুমণ্ডলে প্রভাব: F।"),
 ], options=[("A", "Paragraph A"), ("B", "Paragraph B"), ("C", "Paragraph C"), ("D", "Paragraph D"), ("E", "Paragraph E"), ("F", "Paragraph F"), ("G", "Paragraph G")]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("How do some mangroves get rid of salt?", ["through their flowers", "through their leaves", "by storing it in their trunks", "by growing only in fresh water"], "B", "'Others take it in and get rid of it through their leaves.'", "কিছু ম্যানগ্রোভ পাতার মাধ্যমে লবণ বের করে দেয়।"),
  mcq("What does paragraph C say about the 2004 tsunami?", ["Mangroves caused more damage.", "Villages behind mangroves may have suffered less, though this is debated.", "Scientists proved mangroves had no effect.", "All mangroves were destroyed."], "B", "'Villages behind healthy mangrove belts suffered less damage... although scientists continue to debate how large this effect was.'", "ম্যানগ্রোভের পেছনের গ্রামে ক্ষতি কম হয়েছিল, যদিও এ নিয়ে বিতর্ক আছে।"),
  mcq("Why do fishing communities depend on mangroves?", ["They fish only among the roots.", "Young sea animals grow up there before moving to the sea.", "Mangroves produce fish food artificially.", "Mangroves keep sharks away."], "B", "'Provides food and protection for young fish... which later move out to the open sea.'", "তরুণ সামুদ্রিক প্রাণী সেখানে বড় হয়ে পরে সাগরে যায়।"),
  mcq("Why do mangrove soils store carbon for a long time?", ["They are very dry.", "Waterlogged soils decay very slowly.", "They contain a lot of salt.", "They are often burned."], "B", "'Their waterlogged soils decay very slowly.'", "জলাবদ্ধ মাটিতে পচন খুব ধীরে হয়।"),
 ]),
 group("Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
  gap("Mangrove roots slow waves and trap ___, reducing erosion.", "sediment", "'Slows down waves and traps sediment.'", "শিকড় ঢেউ ধীর করে ও পলি আটকায়।"),
  gap("The main causes of loss include clearing for ___ and rice fields.", "shrimp farms", "'Clearing for shrimp farms and rice fields.'", "চিংড়ি খামার ও ধানক্ষেতের জন্য কাটা প্রধান কারণ।"),
  gap("Many seedlings were planted on open ___ and died.", "mudflats", "'Such as open mudflats, where mangroves had never grown naturally.'", "খোলা কাদাচরে লাগানো অনেক চারা মারা যায়।"),
  gap("Experts advise restoring the natural flow of ___ and fresh water.", "tides", "'Restoring the natural flow of tides and fresh water first.'", "জোয়ার ও মিঠা পানির স্বাভাবিক প্রবাহ ফেরানোর পরামর্শ।"),
 ]),
]),
rpart("Does Handwriting Still Matter?", [
 ("", "In many schools, children now spend more time typing than writing by hand. Some education systems have reduced the time spent teaching handwriting; Finland, for example, stopped requiring schools to teach joined-up cursive writing in 2016, focusing instead on clear printed letters and keyboard skills. It is easy to see handwriting as an old-fashioned skill that will soon disappear. I believe this would be a mistake."),
 ("", "My first argument concerns learning to read. Several studies with young children have found that those who practice forming letters by hand recognize them more easily than those who learn by typing or tracing. Writing a letter requires a child to plan and produce its shape, and this effort seems to help the brain remember it. Typing, by contrast, produces exactly the same movement for every letter."),
 ("", "The second argument concerns note-taking. A well-known study published in 2014 reported that university students who took notes by hand understood lectures better than those who typed, perhaps because writing is slower and forces students to summarize rather than copy word for word. Later studies have found smaller effects, so the evidence is not as strong as some headlines suggested. Still, I find it significant that typing, despite being faster, did not give students a clear advantage."),
 ("", "Critics argue that time spent on handwriting is time taken away from more useful skills such as coding or touch-typing. This is a fair point, and I am not suggesting that schools should return to hours of copying out sentences. But the choice is not between handwriting and technology. A few minutes of handwriting practice each day in the early years seems a small price for its benefits."),
 ("", "There is also the question of fairness. Many important exams around the world are still taken on paper, and students with slow or illegible handwriting may lose marks, not because they know less, but because they cannot write quickly or clearly enough. Until exams change, neglecting handwriting may disadvantage some students."),
 ("", "None of this means that keyboards are bad for learning. Typing is essential in modern life, and for students with certain disabilities it can be liberating. The point is that handwriting and typing do different jobs. Schools should teach both, and help students choose the right tool for each task."),
], [
 group(YNNG, [
  yn("Handwriting is likely to disappear soon and should not be taught.", "NO", "'It is easy to see handwriting as an old-fashioned skill... I believe this would be a mistake.'", "হাতের লেখা শীঘ্রই হারিয়ে যাবে, শেখানো উচিত নয়: না।"),
  yn("Children who practice writing letters by hand may recognize them more easily.", "YES", "The writer cites studies that support this and uses them as an argument.", "হাতে অক্ষর লেখা অনুশীলন করলে অক্ষর চেনা সহজ হয়: হ্যাঁ।"),
  yn("The evidence about note-taking by hand is weaker than some reports claimed.", "YES", "'The evidence is not as strong as some headlines suggested.'", "হাতে নোট নেওয়ার প্রমাণ কিছু খবরের দাবির চেয়ে দুর্বল: হ্যাঁ।"),
  yn("Schools should spend several hours a day on handwriting.", "NO", "'I am not suggesting that schools should return to hours of copying.' A few minutes a day is suggested.", "স্কুলে প্রতিদিন কয়েক ঘণ্টা হাতের লেখা শেখানো উচিত: না।"),
  yn("Teachers prefer marking typed work to handwritten work.", "NOT GIVEN", "Teachers' preferences are not discussed.", "শিক্ষকরা টাইপ করা কাজ দেখতে বেশি পছন্দ করেন কিনা: উল্লেখ নেই।"),
 ]),
 group("Choose the correct letter, A, B, C or D.", [
  mcq("What did Finland change in 2016?", ["It banned keyboards in schools.", "It stopped requiring cursive writing to be taught.", "It made handwriting exams compulsory.", "It replaced books with tablets."], "B", "'Stopped requiring schools to teach joined-up cursive writing in 2016.'", "২০১৬ সালে ফিনল্যান্ড টানা হাতের লেখা বাধ্যতামূলক শেখানো বন্ধ করে।"),
  mcq("According to the writer, why might handwriting help children remember letters?", ["It is faster than typing.", "Forming a letter's shape requires planning and effort.", "Children enjoy it more.", "It uses less paper."], "B", "'Writing a letter requires a child to plan and produce its shape, and this effort seems to help.'", "অক্ষরের আকার তৈরিতে পরিকল্পনা ও প্রচেষ্টা লাগে, যা মনে রাখতে সাহায্য করে।"),
  mcq("Why might writing notes by hand improve understanding?", ["Students write more words.", "Slower writing forces students to summarize.", "Lecturers speak more slowly.", "Handwritten notes are easier to share."], "B", "'Forces students to summarize rather than copy word for word.'", "ধীরে লেখায় সারাংশ করতে হয়।"),
  mcq("What is the writer's main conclusion?", ["Typing should replace handwriting.", "Schools should teach both and help students choose.", "Exams should all be typed.", "Handwriting matters only for young children."], "B", "'Schools should teach both, and help students choose the right tool for each task.'", "স্কুলে দুটোই শেখানো ও সঠিক মাধ্যম বেছে নিতে সাহায্য করা উচিত।"),
 ]),
 group("Complete each sentence with the correct ending, A to G.", [
  m("Typing produces", "C", "'Typing... produces exactly the same movement for every letter.'", "টাইপ করলে প্রতিটি অক্ষরে একই নড়াচড়া হয়।"),
  m("Critics say time spent on handwriting", "F", "'Time taken away from more useful skills such as coding or touch-typing.'", "সমালোচকদের মতে হাতের লেখার সময় অন্য দক্ষতা থেকে কাটা যায়।"),
  m("Students with slow handwriting", "A", "'May lose marks... because they cannot write quickly or clearly enough.'", "ধীরে লেখা শিক্ষার্থীরা নম্বর হারাতে পারে।"),
  m("For some students with disabilities, typing", "G", "'For students with certain disabilities it can be liberating.'", "কিছু প্রতিবন্ধী শিক্ষার্থীর জন্য টাইপ করা মুক্তিদায়ক।"),
  m("Handwriting and typing", "D", "'Handwriting and typing do different jobs.'", "হাতের লেখা ও টাইপের কাজ আলাদা।"),
 ], options=[("A", "may lose marks in paper exams."), ("B", "always understand lectures better."), ("C", "the same movement for every letter."), ("D", "do different jobs."),
             ("E", "should be banned from schools."), ("F", "takes time away from other useful skills."), ("G", "can be liberating.")]),
]),
]
