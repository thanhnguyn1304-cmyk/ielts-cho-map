"""More Duck Circle Reading passages supplied by the user (text pasted or screenshots). Imported by build_recent_extra.py."""


def page(title, sub, paras):
    out = f"<h3>{title}</h3>\n" + (f'<p class="sub"><i>{sub}</i></p>\n' if sub else "")
    for label, text in paras:
        out += (f"<p><b>{label}</b> {text}</p>\n" if label else f"<p>{text}</p>\n")
    return out.strip()


TFNG = ("<br><b>TRUE</b> if the statement agrees with the information<br><b>FALSE</b> if the statement contradicts "
        "the information<br><b>NOT GIVEN</b> if there is no information on this")
CHOICE = ["TRUE", "FALSE", "NOT GIVEN"]


def ex(quote, why):
    return {"quote": quote, "why": why}


# ---------------------------------------------------------------- The Sunlight Soap Story (the list's own version)
sunlight = {
    "passages": [{
        "title": "The Sunlight Soap Story",
        "text": page("The Sunlight Soap Story", "The history of an iconic brand", [
            (None, "The first bars of Sunlight soap rolled off a manufacturing line operated by Lever Brothers in England in January 1886. The company was founded by William and James Lever, the only sons among ten siblings, ranking seventh and eighth in birth order. Their father worked as a shopkeeper, and both boys were trained within the family enterprise from a young age. During this period, William quickly distinguished himself through strong commercial instincts and a flair for enterprise. By his mid-twenties, he had effectively taken control of the business and was eager to pursue more ambitious ventures, which ultimately led him to the soap industry."),
            (None, "At that time, soap was a basic necessity, but it was typically sold in plain, unappealing blocks from general stores. William Lever recognised that there was an opportunity to transform this mundane product into something desirable. He believed that if soap could be manufactured to a consistently high quality, given an attractive name and packaging, and marketed aggressively, it would appeal to a growing middle class eager for products that promised cleanliness and respectability. The name ‘Sunlight’ was chosen to evoke purity, freshness, and the natural bleaching power of the sun."),
            (None, "Lever’s innovation was not merely in branding but also in production. He invested in the latest manufacturing technology, allowing his factory at Port Sunlight, near Liverpool, to produce soap on a scale never seen before. Port Sunlight was more than a factory; it was a purpose-built village for the workers, with good quality housing, schools, libraries, and recreational facilities. Lever believed that contented workers would be productive workers, and his model village became famous around the world as an example of enlightened industrial paternalism."),
            (None, "The marketing of Sunlight soap was equally revolutionary. Lever was one of the first manufacturers to advertise his product nationally. He used eye-catching posters, newspaper advertisements, and even gave away free samples to entice customers. The advertisements emphasised not just the cleaning power of Sunlight but also the social benefits of using it – cleaner clothes meant a cleaner home, and a cleaner home meant a more respectable family. This appeal to aspiration proved enormously successful."),
            (None, "By the 1890s, Sunlight soap was selling in huge quantities across Britain and in export markets around the world. Lever Brothers expanded rapidly, acquiring other soap companies and diversifying into new products. In 1929, the company merged with Dutch margarine producer Margarine Unie to form Unilever, which today is one of the world’s largest consumer goods companies, with products sold in over 190 countries."),
            (None, "William Lever, who was made a baronet in 1911 and later became Viscount Leverhulme, never forgot his principles. He remained committed to the welfare of his workers and to the idea that business should serve society, not just shareholders. He once wrote: ‘I do not believe that commerce can be permanently successful unless it is conducted on ethical principles.’ His legacy lives on not only in the global giant that Unilever has become but also in the continued existence of Port Sunlight village, which remains a thriving community more than a century after it was built."),
            (None, "The story of Sunlight soap is more than a tale of commercial success; it is a story of how vision, innovation, and social responsibility can combine to create something lasting. From a small family grocery business in Victorian England, William Lever built an industrial empire by understanding that even the simplest product could be transformed through quality, branding, and a genuine concern for people."),
        ]),
        "groups": [
            {"instr": "Questions 1–5<br>Do the following statements agree with the information given in Reading Passage 1?" + TFNG,
             "type": "choice", "choices": CHOICE, "items": [
                {"q": 1, "text": "As young adults, William and James Lever were involved in the family grocery business."},
                {"q": 2, "text": "William Lever was the eldest child in his family."},
                {"q": 3, "text": "Soap was considered a luxury product in nineteenth-century England."},
                {"q": 4, "text": "The name ‘Sunlight’ was chosen to suggest purity and freshness."},
                {"q": 5, "text": "Lever Brothers merged with a Dutch company in 1929."}]},
            {"instr": "Questions 6–10<br>Complete the sentences below.<br>Choose <b>ONE WORD ONLY</b> from the passage for each answer.", "type": "html",
             "html": "<p>6. Lever built a factory at Port [[6]], near Liverpool.</p>"
                     "<p>7. The village provided workers with housing, schools, libraries, and [[7]] facilities.</p>"
                     "<p>8. Lever gave away free [[8]] to encourage people to try Sunlight soap.</p>"
                     "<p>9. The advertisements suggested that using Sunlight soap would make a family more [[9]].</p>"
                     "<p>10. William Lever believed that business should be conducted on [[10]] principles.</p>"},
            {"instr": "Questions 11–13<br>Choose the correct letter, <b>A</b>, <b>B</b>, <b>C</b> or <b>D</b>.", "type": "mcq", "items": [
                {"q": 11, "text": "What was William Lever’s main innovation in soap manufacturing?",
                 "options": ["He was the first person to make soap in England.", "He produced soap on a large scale using modern technology.",
                             "He invented a new type of soap that cleaned better than others.", "He sold soap only to wealthy customers."]},
                {"q": 12, "text": "Why did Lever build the village of Port Sunlight?",
                 "options": ["To reduce the cost of transporting workers to the factory", "To create a tourist attraction near Liverpool",
                             "To provide good living conditions for his employees", "To house his own family and relatives"]},
                {"q": 13, "text": "What does the author suggest is William Lever’s lasting legacy?",
                 "options": ["The fortune he left to his descendants", "The numerous soap brands he created",
                             "The combination of commercial success with social responsibility", "The introduction of advertising to the soap industry"]}]},
        ],
    }],
    "answers": {"1": "TRUE", "2": "FALSE", "3": "FALSE", "4": "TRUE", "5": "TRUE", "6": "Sunlight", "7": "recreational",
                "8": "samples", "9": "respectable", "10": "ethical", "11": "B", "12": "C", "13": "C"},
    "explain": {
        "1": ex("“Their father worked as a shopkeeper, and both boys were trained within the family enterprise from a young age.”", "Hai anh em được đào tạo trong cửa hàng tạp hoá của gia đình → TRUE."),
        "2": ex("“the only sons among ten siblings, ranking seventh and eighth in birth order”", "William là con thứ bảy, không phải con cả → FALSE."),
        "3": ex("“At that time, soap was a basic necessity”", "Xà phòng là hàng thiết yếu, trái với ‘luxury product’ → FALSE."),
        "4": ex("“The name ‘Sunlight’ was chosen to evoke purity, freshness …”", "suggest = evoke → TRUE."),
        "5": ex("“In 1929, the company merged with Dutch margarine producer Margarine Unie”", "Sáp nhập với công ty Hà Lan năm 1929 → TRUE."),
        "6": ex("“his factory at Port Sunlight, near Liverpool”", "→ Sunlight."),
        "7": ex("“housing, schools, libraries, and recreational facilities”", "→ recreational."),
        "8": ex("“even gave away free samples to entice customers”", "entice customers = encourage people to try → samples."),
        "9": ex("“a cleaner home meant a more respectable family”", "→ respectable."),
        "10": ex("“unless it is conducted on ethical principles”", "→ ethical."),
        "11": ex("“He invested in the latest manufacturing technology … to produce soap on a scale never seen before.”", "Sản xuất quy mô lớn bằng công nghệ mới → B. Bài không nói ông là người đầu tiên làm xà phòng (A), phát minh loại xà phòng mới (C) hay chỉ bán cho người giàu (D)."),
        "12": ex("“a purpose-built village for the workers, with good quality housing … Lever believed that contented workers would be productive workers”", "Mục đích là điều kiện sống tốt cho công nhân → C."),
        "13": ex("“a story of how vision, innovation, and social responsibility can combine to create something lasting”", "Thành công thương mại kết hợp trách nhiệm xã hội → C."),
    },
}

# ---------------------------------------------------------------- The history of London's coffeehouses
coffee = {
    "passages": [{
        "title": "The history of London’s coffeehouses",
        "text": page("The history of London’s coffeehouses", None, [
            ("A", "London’s coffeehouses were establishments which primarily served prepared coffee or other hot beverages. They differed from restaurants in that only light snacks were available, rather than meals. Coffeehouses largely served as centres where patrons could meet, talk, write, read, entertain one another, or pass the time, whether individually or in groups."),
            ("B", "Coffeehouses are thought to have started in the Ottoman Empire, which ruled much of the eastern Mediterranean from its capital of Constantinople – present-day Istanbul. Various legends circulate about coffee being served in a public place in Istanbul in the late 1400s, but documentation is lacking. In 1530 the first coffeehouse in Damascus was opened, and not long after there were many coffeehouses in Cairo. The first two coffeehouses known to have existed in Constantinople were both established about 1555."),
            ("C", "In the 16th or 17th century, coffee appeared for the first time in western Europe, to be followed by coffeehouses, which quickly became popular. The first, recorded in 1645, was in Venice, due to its trade with the Ottoman Empire."),
            ("D", "England saw its first coffeehouse in 1650. The building, in Oxford, still exists as a trendy cocktail bar. The same city’s Queen’s Lane Coffee House, established in 1654, is also still in existence today. The first coffeehouse in London was opened by Pasqua Rosée, the servant of a trader in Turkish goods named Daniel Edwards, who imported the coffee and assisted Rosée in setting up the establishment. Within 25 years, there were more than 3,000 coffeehouses in England. In 1672 Rosée established the first coffeehouse in Paris, and held a city-wide coffee monopoly until the Café Procope opened 14 years later. The Procope became a major meeting place of the philosophers of the French Enlightenment. America had its first coffeehouse in Boston, in 1676, and Austria’s was opened in Vienna in 1685."),
            ("E", "The banning of women from coffeehouses was not universal, but does appear to have been common in Europe. In Germany, women frequented them, but in England and France they were banned. In an engraving of a Parisian coffeehouse of around 1700, the gentlemen sit at long communal tables strewn with papers and writing implements. Coffee pots are ranged at an open fire, with a hanging cauldron of boiling water. The only woman present presides, separated in a canopied booth, from which she serves coffee in tall cups."),
            ("F", "By the 18th century, coffeehouses were entrenched in London’s cultural landscape, becoming meeting places where business could be transacted, news exchanged and government announcements read. By 1739 there were 551 of these establishments in London; each attracted a particular clientele divided by occupation or attitude, such as lawyers, booksellers and authors, or men of fashion."),
            ("G", "Jonathan’s Coffee House saw the listing of stock and commodity prices for the dealers who formed the majority of its patrons, and this activity later evolved into the Stock Exchange. Meanwhile, the use of salesrooms attached to other coffeehouses provided the start for the great auction houses of Sotheby’s and Christie’s. The Jerusalem was established by 1735, and its address was given in various London directories for a number of merchants active in import and export."),
            ("H", "Edward Lloyd’s coffeehouse, established in the late 17th century, was perhaps one of the best known in London. Before long, the majority of its clients were sailors and others using or working in shipping. Lloyd’s developed an agreement with the Post Office to pass on news of various ships directly to the customers of the coffeehouse, so that those involved would be the first to know of either disaster or success for their ventures. This eventually became the Lloyd’s List, first published in 1734. By the early 19th century, Lloyd’s was less of a coffeehouse and more of an insurance business."),
            ("I", "While some coffeehouses in the 17th and 18th centuries became the offices and meeting rooms of businessmen, others evolved into centres of debate and teaching, the venue for lectures – particularly on scientific subjects."),
            ("J", "Many lecturers put on spectacular shows explaining scientific principles and techniques to a non-specialist audience. They frequently used apparatus they had built themselves, which could then be bought or commissioned from them by members of the audience. A particularly popular demonstration used a planetarium to show the movement of the planets around the sun in our solar system."),
            ("K", "Coffeehouses were often called Penny Universities because of the cheap education they provided. For an entrance fee of one penny, visitors could read the newspapers, listen to lecturers and engage in discussion on any number of topics."),
            ("L", "Coffeehouses declined during the 19th century as other institutions replaced many of their original functions. Businesses now had their own offices, while a whole range of societies developed, catering for every scientific and intellectual interest."),
        ]),
        "groups": [
            {"instr": "Questions 1–6<br>Do the following statements agree with the information given in Reading Passage 1?" + TFNG,
             "type": "choice", "choices": CHOICE, "items": [
                {"q": 1, "text": "Most London coffeehouses served meals as well as hot drinks."},
                {"q": 2, "text": "The main function of London’s coffeehouses was social."},
                {"q": 3, "text": "There is uncertainty over the date when the world’s first coffeehouse was founded."},
                {"q": 4, "text": "The first coffeehouse in England opened in London."},
                {"q": 5, "text": "The building in London where Pasqua Rosée opened his coffeehouse still exists."},
                {"q": 6, "text": "Many people disagreed with the banning of women from coffeehouses in England and France."}]},
            {"instr": "Questions 7–9<br>Complete the table below.<br>Choose <b>NO MORE THAN TWO WORDS</b> from the passage for each answer.", "type": "html",
             "html": "<table><tr><th>Coffeehouse</th><th>Main clientele</th><th>Later development</th></tr>"
                     "<tr><td>Jonathan’s</td><td>dealers</td><td>led to creation of the [[7]]</td></tr>"
                     "<tr><td>The Jerusalem</td><td>[[8]] from trading companies</td><td>–</td></tr>"
                     "<tr><td>Edward Lloyd’s</td><td>at first, men involved in the [[9]] business</td><td>company providing insurance</td></tr></table>"},
            {"instr": "Questions 10–13<br>Complete the notes below.<br>Choose <b>NO MORE THAN TWO WORDS</b> from the passage for each answer.", "type": "html",
             "html": "<h4>Coffeehouses and education</h4><ul><li>lectures generally about [[10]] topics</li>"
                     "<li>lecturers used own [[11]] when speaking about a variety of subjects</li>"
                     "<li>audiences shown how [[12]] move</li><li>coffeehouses known as [[13]]</li></ul>"},
        ],
    }],
    "answers": {"1": "FALSE", "2": "TRUE", "3": "TRUE", "4": "FALSE", "5": "NOT GIVEN", "6": "NOT GIVEN",
                "7": "Stock Exchange", "8": "merchants", "9": "shipping", "10": "scientific", "11": "apparatus",
                "12": "(the) planets", "13": "Penny Universities"},
    "explain": {
        "1": ex("A: “only light snacks were available, rather than meals”", "Chỉ có đồ ăn nhẹ, không có bữa ăn → FALSE."),
        "2": ex("A: “Coffeehouses largely served as centres where patrons could meet, talk, write, read, entertain one another…”", "main = largely; gặp gỡ, trò chuyện = chức năng xã hội → TRUE."),
        "3": ex("B: “Various legends circulate about coffee being served in a public place in Istanbul in the late 1400s, but documentation is lacking.”", "Không có tài liệu chứng minh → không chắc chắn về thời điểm → TRUE."),
        "4": ex("D: “England saw its first coffeehouse in 1650. The building, in Oxford …”", "Quán đầu tiên ở Oxford, không phải London → FALSE."),
        "5": ex("D: “The building, in Oxford, still exists … The first coffeehouse in London was opened by Pasqua Rosée”", "Chỉ toà nhà ở Oxford còn tồn tại; không nói gì về toà nhà của Rosée → NOT GIVEN."),
        "6": ex("E: “in England and France they were banned”", "Bài chỉ nói phụ nữ bị cấm, không nói ai phản đối → NOT GIVEN."),
        "7": ex("G: “this activity later evolved into the Stock Exchange”", "led to creation of = evolved into → Stock Exchange."),
        "8": ex("G: “a number of merchants active in import and export”", "trading companies ≈ import and export → merchants."),
        "9": ex("H: “the majority of its clients were sailors and others using or working in shipping”", "→ shipping."),
        "10": ex("I: “the venue for lectures – particularly on scientific subjects”", "topics = subjects → scientific."),
        "11": ex("J: “They frequently used apparatus they had built themselves”", "own = built themselves → apparatus."),
        "12": ex("J: “to show the movement of the planets around the sun”", "→ planets."),
        "13": ex("K: “Coffeehouses were often called Penny Universities”", "known as = called → Penny Universities."),
    },
}

# ---------------------------------------------------------------- The impact of the potato
potato = {
    "passages": [{
        "title": "The impact of the potato",
        "text": page("The impact of the potato", None, [
            ("A", "The potato was first cultivated in South America between three and seven thousand years ago, though scientists believe they may have grown wild in the region as long as 13,000 years ago. The genetic patterns of potato distribution indicate that the potato probably originated in the mountainous west-central region of the continent."),
            ("B", "Early Spanish chroniclers who misused the Indian word batata (sweet potato) as the name for the potato noted the importance of the tuber to the Incan Empire. The Incas had learned to preserve the potato for storage by dehydrating and mashing potatoes into a substance called chuchu, which could be stored in a room for up to 10 years, providing excellent insurance against possible crop failures. As well as using the food as a staple crop, the Incas thought potatoes made childbirth easier and used it to treat injuries."),
            ("C", "The Spanish conquistadors first encountered the potato when they arrived in Peru in 1532 in search of gold, and noted Inca miners eating chuchu. At the time the Spaniards failed to realize that the potato represented a far more important treasure than either silver or gold, but they did gradually begin to use potatoes as basic rations aboard their ships. After the arrival of the potato in Spain in 1570, a few Spanish farmers began to cultivate them on a small scale, mostly as food for livestock."),
            ("D", "Throughout Europe, potatoes were regarded with suspicion, distaste and fear. Generally considered to be unfit for human consumption, they were used only as animal fodder and sustenance for the starving. In northern Europe, potatoes were primarily grown in botanical gardens as an exotic novelty. Even peasants refused to eat from a plant that produced ugly, misshapen tubers and that had come from a heathen civilization. Some felt that the potato plant’s resemblance to plants in the nightshade family hinted that it was the creation of witches or devils."),
            ("E", "In meat-loving England, farmers and urban workers regarded potatoes with extreme distaste. In 1662, the Royal Society recommended the cultivation of the tuber to the English government and the nation, but this recommendation had little impact. Potatoes did not become a staple until, during the food shortages associated with the Revolutionary Wars, the English government began to officially encourage potato cultivation. In 1795, the Board of Agriculture issued a pamphlet entitled ‘Hints Respecting the Culture and Use of Potatoes’; this was followed shortly by pro-potato editorials and potato recipes in The Times. Gradually, the lower classes began to follow the lead of the upper classes."),
            ("F", "A similar pattern emerged across the English Channel in the Netherlands, Belgium and France. While the potato slowly gained ground in eastern France (where it was often the only crop remaining after marauding soldiers plundered wheat fields and vineyards), it did not achieve widespread acceptance until the late 1700s. The peasants remained suspicious, in spite of a 1771 paper from the Faculté de Paris testifying that the potato was not harmful but beneficial. The people began to overcome their distaste when the plant received the royal seal of approval: Louis XVI began to sport a potato flower in his buttonhole, and Marie-Antoinette wore the purple potato blossom in her hair."),
            ("G", "Frederick the Great of Prussia saw the potato’s potential to help feed his nation and lower the price of bread, but faced the challenge of overcoming the people’s prejudice against the plant. When he issued a 1774 order for his subjects to grow potatoes as protection against famine, the town of Kolberg replied: ‘The things have neither smell nor taste, not even the dogs will eat them, so what use are they to us?’ Trying a less direct approach to encourage his subjects to begin planting potatoes, Frederick used a bit of reverse psychology: he planted a royal field of potato plants and stationed a heavy guard to protect this field from thieves. Nearby peasants naturally assumed that anything worth guarding was worth stealing, and so snuck into the field and snatched the plants for their home gardens. Of course, this was entirely in line with Frederick’s wishes."),
            ("H", "Historians debate whether the potato was primarily a cause or an effect of the huge population boom in industrial-era England and Wales. Prior to 1800, the English diet had consisted primarily of meat, supplemented by bread, butter and cheese. Few vegetables were consumed, most vegetables being regarded as nutritionally worthless and potentially harmful. This view began to change gradually in the late 1700s. The Industrial Revolution was drawing an ever increasing percentage of the populace into crowded cities, where only the richest could afford homes with ovens or coal storage rooms, and people were working 12–16 hour days which left them with little time or energy to prepare food. High yielding, easily prepared potato crops were the obvious solution to England’s food problems."),
            ("I", "Whereas most of their neighbors regarded the potato with suspicion and had to be persuaded to use it by the upper classes, the Irish peasantry embraced the tuber more passionately than anyone since the Incas. The potato was well suited to the Irish soil and climate, and its high yield suited the most important concern of most Irish farmers: to feed their families. Between 1780 and 1841, largely on the strength of the nutrition the potato provided, the Irish population doubled to eight million. Its high yields meant that even the poorest farmers could grow more healthy food than their families needed with almost no labour."),
        ]),
        "groups": [
            {"instr": "Questions 1–5<br>Do the following statements agree with the information given in Reading Passage 1?" + TFNG,
             "type": "choice", "choices": CHOICE, "items": [
                {"q": 1, "text": "The early Spanish called the potato by the Incan name ‘chuchu’."},
                {"q": 2, "text": "The purpose of the Spanish coming to Peru was to find potatoes."},
                {"q": 3, "text": "The Spanish believed that the potato had the same nutrients as other vegetables."},
                {"q": 4, "text": "Peasants at that time did not like to eat potatoes because they were ugly."},
                {"q": 5, "text": "The popularity of potatoes in the UK was due to food shortages during the war."}]},
            {"instr": "Questions 6–13<br>Complete the sentences below.<br>Choose <b>ONE WORD ONLY</b> from the passage for each answer.", "type": "html",
             "html": "<p>6. In France, people started to overcome their distaste for potatoes because the King put a potato [[6]] in his buttonhole.</p>"
                     "<p>7. Frederick realised the potential of the potato but he had to handle the [[7]] against potatoes from ordinary people.</p>"
                     "<p>8. The King of Prussia adopted some [[8]] psychology to make people accept potatoes.</p>"
                     "<p>9. Before 1800, the English preferred eating [[9]] with bread, butter and cheese.</p>"
                     "<p>10. The obvious way to deal with England’s food problems was high-yielding potato [[10]].</p>"
                     "<p>11. The Irish [[11]] and climate suited potatoes well.</p>"
                     "<p>12. Between 1780 and 1841, based on the [[12]] of the potatoes, the Irish population doubled to eight million.</p>"
                     "<p>13. The potato’s high yields helped the poorest farmers to produce more healthy food almost without [[13]].</p>"},
        ],
    }],
    "answers": {"1": "FALSE", "2": "FALSE", "3": "NOT GIVEN", "4": "TRUE", "5": "TRUE", "6": "flower", "7": "prejudice",
                "8": "reverse", "9": "meat", "10": "crops", "11": "soil", "12": "nutrition", "13": "labour|labor"},
    "explain": {
        "1": ex("B: “Early Spanish chroniclers who misused the Indian word batata (sweet potato) as the name for the potato”", "Người Tây Ban Nha gọi khoai tây là ‘batata’; ‘chuchu’ là món khoai tây khô của người Inca → FALSE."),
        "2": ex("C: “arrived in Peru in 1532 in search of gold”", "Họ đến Peru để tìm vàng, không phải tìm khoai tây → FALSE."),
        "3": ex("C, H", "Bài không nói người Tây Ban Nha nghĩ gì về dinh dưỡng của khoai tây → NOT GIVEN."),
        "4": ex("D: “Even peasants refused to eat from a plant that produced ugly, misshapen tubers”", "Nông dân không ăn vì củ xấu xí → TRUE."),
        "5": ex("E: “Potatoes did not become a staple until, during the food shortages associated with the Revolutionary Wars …”", "Khoai tây trở thành lương thực chính nhờ thiếu lương thực thời chiến → TRUE."),
        "6": ex("F: “Louis XVI began to sport a potato flower in his buttonhole”", "→ flower."),
        "7": ex("G: “faced the challenge of overcoming the people’s prejudice against the plant”", "handle = overcome → prejudice."),
        "8": ex("G: “Frederick used a bit of reverse psychology”", "→ reverse."),
        "9": ex("H: “Prior to 1800, the English diet had consisted primarily of meat, supplemented by bread, butter and cheese.”", "→ meat."),
        "10": ex("H: “High yielding, easily prepared potato crops were the obvious solution to England’s food problems.”", "→ crops."),
        "11": ex("I: “The potato was well suited to the Irish soil and climate”", "→ soil."),
        "12": ex("I: “largely on the strength of the nutrition the potato provided, the Irish population doubled to eight million”", "based on = on the strength of → nutrition."),
        "13": ex("I: “even the poorest farmers could grow more healthy food than their families needed with almost no labour”", "almost without = with almost no → labour."),
    },
}

# ---------------------------------------------------------------- Roller coaster: the great fairground attraction
roller = {
    "passages": [{
        "title": "Roller coaster: the great fairground attraction",
        "text": page("Roller coaster: the great fairground attraction", None, [
            ("A", "Like a passenger train, a roller coaster consists of a series of connected cars that move on a track. But unlike a passenger train, it has no engine or power source of its own. For most of the ride, it is moved only by the forces of inertia and gravity. The only exertion of energy occurs at the very beginning of the ride when the coaster train is pulled up the lift hill."),
            ("B", "The traditional lifting mechanism is a long length of chain running up the hill under the track. The chain is fastened in a loop, which is wound around a gear at the top of the hill and another one at the bottom of the hill. The gear at the bottom of the hill is turned by a motor. This turns the chain so that it continually moves up the hill like a long conveyor belt. The coaster cars grip onto the chain, which simply pulls them to the top of the hill. At the summit, the train is released and starts its descent."),
            ("C", "The purpose of this initial ascent is to build up a sort of reservoir of potential energy, which simply means that as the coaster gets higher in the air, there is a greater distance gravity can pull it down."),
            ("D", "As the train starts coasting down the hill, this potential energy is converted into kinetic energy (energy of motion), and the train speeds up. At the bottom of the hill, this has reached its maximum, and this propels the train up the second hill, again building up the potential energy level."),
            ("E", "In this way, the course of the track is constantly converting energy from kinetic to potential and back again. This fluctuation in acceleration is what makes roller coasters so much fun. At its most basic level, this is all a roller coaster is: a machine that uses gravity and inertia to send a train along a winding track."),
            ("F", "Roller coasters have a long, fascinating history. Their direct ancestors were ice slides, popular in Russia in the 16th and 17th centuries. They consisted of a long, steep, wooden slide covered in ice. Riders walked up a ladder or set of stairs to the top of the slide, as high as 21 metres up. At the top, they climbed into sleds made out of wood or blocks of ice and shot down the slope. At the base of the slide, the sleds would crash-land in a sand pile."),
            ("G", "It seems that the idea was then imported into France. For most of the year, the warmer climate would melt the ice, so the French started building waxed slides instead. To help the sleds move down these slides, they added wheels, and in 1817, for the first time, a train was attached to the track. The French continued to expand on this idea, coming up with more complex track layouts, with multiple cars and all sorts of twists and turns."),
            ("H", "The first American roller coaster was built in the mountains of Pennsylvania in the mid-1800s, originally to provide an easy way to send coal to the railway 29 km down the mountain. When the track was first built, a crew at the bottom of the mountain would attach the cart to a team of mules after emptying the load, and the mules would drag it back up to the top. They were eventually replaced with steam engines, to make the system more efficient."),
            ("I", "Soon after these improvements were made, the railway company built a new tunnel that brought the freight trains much closer to the coal mine. No longer required for its original purpose, the roller coaster was configured as a ‘scenic tour’. For one dollar, tourists got a leisurely ride up to the top of the mountain, followed by a wild, bumpy ride straight down. This was soon a resounding success, attracting thousands of tourists every year."),
            ("J", "Scenic rides like this continued to thrive and were joined by wooden roller coasters similar to the ones we know today. These coasters were the main attraction at popular amusement parks throughout the United States, such as the many parks of Coney Island in New York. By the 1920s, roller coasters were in full swing, with some 2,000 rides in operation around the country."),
            ("K", "Following the Great Depression, a decline in roller coaster production began in the early 1930s, but a second roller-coaster boom in the 1970s and the beginning of the 1980s revitalized the amusement park industry, and introduced a slew of innovative tubular steel coasters."),
            ("L", "This was followed by a decline in interest for the rest of the decade, but since the early 1990s, the amusement-park industry has experienced another coaster boom of sorts. New launching techniques and other technological developments have opened up a world of options for designers, so in some rides you feel as if you are flying. In the next few years we can expect to see many faster, taller and more twisted rides popping up in amusement parks around the world."),
        ]),
        "groups": [
            {"instr": "Questions 14–16<br>Label the diagram below.<br>Choose <b>ONE WORD ONLY</b> from the passage for each answer.", "type": "html",
             "html": "<p><img src=\"assets/img/roller-coaster-diagram.webp\" alt=\"Roller coaster lift hill and lifting mechanism, with parts 14, 15 and 16 to label\" style=\"max-width:100%\"></p>"
                     "<p>14 [[14]]</p><p>15 [[15]]</p><p>16 [[16]]</p>"},
            {"instr": "Questions 17–21<br>Complete the summary below.<br>Choose <b>NO MORE THAN TWO WORDS</b> from the passage for each answer.", "type": "html",
             "html": "<h4>History of Roller Coasters</h4><p>Modern roller coasters are descended from 16th-century Russian slides with a surface of [[17]]. "
                     "People climbed to the top, and travelled down in sleds. In France, because of the higher temperatures, the wooden surface on the slides was [[18]] "
                     "and [[19]] were attached to the cars to ease the descent. The first US roller coaster was used for transporting [[20]] down a mountainside in carts. "
                     "Initially, these were pulled by mules but in time power was produced by [[21]].</p>"},
            {"instr": "Questions 22–26<br>Do the following statements agree with the information given in Reading Passage 2?" + TFNG,
             "type": "choice", "choices": CHOICE, "items": [
                {"q": 22, "text": "The earliest modifications to the basic slide were made in France."},
                {"q": 23, "text": "Roller coasters continued to increase in popularity throughout the 1920s and 1930s."},
                {"q": 24, "text": "New roller coaster technology was introduced in the 1970s in response to public demand."},
                {"q": 25, "text": "Roller coasters were less popular for most of the 1980s than in the 1970s and 1990s."},
                {"q": 26, "text": "The design of roller-coaster rides became more varied in the 1990s."}]},
        ],
    }],
    "answers": {"14": "chain", "15": "gear", "16": "motor", "17": "ice", "18": "waxed", "19": "wheels", "20": "coal",
                "21": "steam engines", "22": "TRUE", "23": "FALSE", "24": "NOT GIVEN", "25": "TRUE", "26": "TRUE"},
    "explain": {
        "14": ex("B: “a long length of chain running up the hill under the track”", "Bộ phận chạy dọc dốc là dây xích → chain."),
        "15": ex("B: “The chain is fastened in a loop, which is wound around a gear”", "Bánh răng mà dây xích quấn quanh → gear."),
        "16": ex("B: “The gear at the bottom of the hill is turned by a motor.”", "Máy làm quay bánh răng → motor."),
        "17": ex("F: “a long, steep, wooden slide covered in ice”", "→ ice."),
        "18": ex("G: “the warmer climate would melt the ice, so the French started building waxed slides instead”", "higher temperatures = warmer climate → waxed."),
        "19": ex("G: “To help the sleds move down these slides, they added wheels”", "ease the descent = help the sleds move down → wheels."),
        "20": ex("H: “originally to provide an easy way to send coal to the railway”", "→ coal."),
        "21": ex("H: “They were eventually replaced with steam engines”", "→ steam engines."),
        "22": ex("G: “the French started building waxed slides … they added wheels”", "Những thay đổi đầu tiên (sáp, bánh xe) diễn ra ở Pháp → TRUE."),
        "23": ex("K: “a decline in roller coaster production began in the early 1930s”", "Những năm 1930 tàu lượn giảm sút → FALSE."),
        "24": ex("K: “introduced a slew of innovative tubular steel coasters”", "Bài không nói công nghệ mới ra đời vì nhu cầu của công chúng → NOT GIVEN."),
        "25": ex("K–L: boom “in the 1970s and the beginning of the 1980s … followed by a decline in interest for the rest of the decade, but since the early 1990s … another coaster boom”", "Phần lớn thập niên 1980 kém phổ biến hơn 1970s và 1990s → TRUE."),
        "26": ex("L: “New launching techniques and other technological developments have opened up a world of options for designers”", "Thiết kế đa dạng hơn từ đầu thập niên 1990 → TRUE."),
    },
}

# n: position in the Duck Circle Reading tab
NATIVE = [(13, "Lever Brothers' Sunlight soap", sunlight), (21, "The history of London's coffeehouses", coffee),
          (22, "The impact of the potato", potato), (23, "Roller coaster", roller)]
