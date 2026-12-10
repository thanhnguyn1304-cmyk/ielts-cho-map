"""Duck Circle Reading passages from the user's Google Docs (Dec 2026 batch). Imported by build_recent_extra.py."""
from duck_reading_more import page, TFNG, CHOICE, ex

YNNG = ("<br><b>YES</b> if the statement agrees with the claims of the writer<br><b>NO</b> if the statement contradicts "
        "the claims of the writer<br><b>NOT GIVEN</b> if it is impossible to say what the writer thinks about this")


def mcq(q, text, options):
    return {"q": q, "text": text, "options": options}


# ---------------------------------------------------------------- Portrait of Bianca Sforza
bianca = {
    "passages": [{
        "title": "Portrait of Bianca Sforza",
        "text": page("Portrait of Bianca Sforza", "Leonardo da Vinci’s Lost Masterpiece", [
            (None, "In 2010, a discovery shook the art world. A portrait of a young woman, purchased at a small auction in Switzerland for a modest sum, was identified by some experts as a previously unknown work by Leonardo da Vinci. The painting, known as La Bella Principessa, depicts Bianca Sforza, the illegitimate daughter of Ludovico Sforza, Duke of Milan. If authentic, it would not only expand da Vinci’s already extraordinary oeuvre, but also change our understanding of his work during the late 15th century."),
            (None, "The portrait’s journey into the limelight began when Canadian art collector Peter Silverman acquired it. At first glance, the delicate image seemed like a typical Renaissance portrait. However, certain details—the subtle shading of the sitter’s face, the exquisite treatment of her hair, and the ethereal quality of the gaze—suggested a hand far more skilled than the German artist to whom it had previously been attributed. Suspecting something greater, Silverman enlisted the help of leading da Vinci expert Martin Kemp."),
            (None, "Kemp, emeritus professor of art history at Oxford University, had spent decades studying Leonardo’s techniques. Upon examining the portrait, he was struck by several features. The sitter’s hairstyle and costume matched Milanese fashion of the 1490s, and the fine lines of the drawing displayed Leonardo’s characteristic sfumato technique—the subtle blending of tones without abrupt edges. Moreover, the use of vellum—a material made from calfskin—was consistent with Leonardo’s known experiments during his Milanese period."),
            (None, "To bolster the claim of authenticity, scientific tests were conducted. Multispectral imaging revealed a series of faint fingerprint marks on the surface of the portrait. These prints, made in the paint layer before it dried, were compared with known fingerprints from Leonardo’s notebooks. Astonishingly, there appeared to be a partial match, suggesting that Leonardo himself might have handled the work. Further analysis of the pigments confirmed that they were consistent with materials available in the late 15th century."),
            (None, "Nevertheless, the attribution remains controversial. Critics argue that the portrait lacks the dynamism and innovation typical of Leonardo’s other works. Carmen Bambach, curator at the Metropolitan Museum of Art, is among those who remain unconvinced. She suggests that, while the portrait is of high quality, it could have been created by one of Leonardo’s pupils or a talented contemporary imitator. Such doubts are not uncommon in the world of Old Master attributions, where connoisseurship and scientific evidence often clash."),
            (None, "Adding to the intrigue is the identity of the sitter. Historical records indicate that Bianca Sforza was married at a young age to Galeazzo Sanseverino, a prominent Milanese courtier. Tragically, she died shortly thereafter at the age of 14, possibly from childbirth complications. The portrait’s subtle melancholy, combined with the youthful features of the sitter, supports the theory that it may have been commissioned to commemorate her short life."),
            (None, "The debate surrounding La Bella Principessa reflects broader challenges in art authentication. As technology advances, tools such as carbon dating, digital microscopy, and chemical analysis provide new insights. Yet they rarely offer conclusive answers. In the case of this portrait, scientific findings, historical context, and stylistic analysis each tell part of the story, but none can definitively declare Leonardo’s authorship."),
            (None, "For now, La Bella Principessa remains both a tantalising possibility and a symbol of art history’s enduring mysteries. Whether or not it is confirmed as a work by Leonardo, the portrait has captured the imagination of scholars and the public alike. As Martin Kemp once remarked, ‘Even if we can never be 100 percent certain, the dialogue between art and science has brought us closer than ever before to understanding this beautiful, enigmatic figure.’"),
        ]),
        "groups": [
            {"instr": "Questions 1–5<br>Do the following statements agree with the claims of the writer in Reading Passage 1?" + YNNG,
             "type": "choice", "choices": ["YES", "NO", "NOT GIVEN"], "items": [
                {"q": 1, "text": "The portrait La Bella Principessa was initially believed to be the work of a German artist."},
                {"q": 2, "text": "Martin Kemp was the first person to suggest that the portrait might be by Leonardo da Vinci."},
                {"q": 3, "text": "Leonardo da Vinci frequently used vellum for his paintings during his time in Milan."},
                {"q": 4, "text": "The fingerprint marks found on the portrait perfectly matched those in Leonardo’s notebooks."},
                {"q": 5, "text": "Historical records confirm that Bianca Sforza died due to an illness."}]},
            {"instr": "Questions 6–9<br>Choose the correct letter, <b>A</b>, <b>B</b>, <b>C</b> or <b>D</b>.", "type": "mcq", "items": [
                mcq(6, "What first made Peter Silverman suspect that the portrait might be a Leonardo da Vinci?",
                    ["The high price paid at the auction", "The exceptional quality of shading and details", "A signature found on the back of the painting", "The subject’s resemblance to other da Vinci works"]),
                mcq(7, "According to Martin Kemp, what technique in the portrait is characteristic of Leonardo?",
                    ["The use of bright, contrasting colours", "The sfumato blending of tones", "The precise outlines of facial features", "The heavy application of paint"]),
                mcq(8, "Why do some experts doubt that the portrait is by Leonardo?",
                    ["It was painted on paper instead of wood.", "It lacks the innovation seen in his other works.", "The pigments used were not available in the 15th century.", "The subject was not a member of the Sforza family."]),
                mcq(9, "What does the passage suggest about the portrait’s connection to Bianca Sforza?",
                    ["It was definitely painted after her death.", "It may have been a memorial piece.", "It was commissioned by her husband.", "It was hidden for centuries before being discovered."])]},
            {"instr": "Questions 10–13<br>Complete the sentences below.<br>Write <b>NO MORE THAN TWO WORDS</b> from the passage for each answer.", "type": "html",
             "html": "<p>10. The portrait was purchased at an auction in [[10]] before being identified as a possible da Vinci.</p>"
                     "<p>11. Scientific tests revealed fingerprint marks made in the [[11]] before it dried.</p>"
                     "<p>12. Critics argue that the portrait could have been painted by one of Leonardo’s [[12]] or an imitator.</p>"
                     "<p>13. The debate over the portrait highlights the challenges of [[13]] in art history.</p>"},
        ],
    }],
    "answers": {"1": "YES", "2": "NO", "3": "NOT GIVEN", "4": "NO", "5": "NO", "6": "B", "7": "B", "8": "B", "9": "B",
                "10": "Switzerland", "11": "paint layer", "12": "pupils", "13": "(art) authentication"},
    "explain": {
        "1": ex("“a hand far more skilled than the German artist to whom it had previously been attributed”", "Trước đây bức tranh được cho là của một hoạ sĩ người Đức → YES."),
        "2": ex("“Suspecting something greater, Silverman enlisted the help of leading da Vinci expert Martin Kemp.”", "Silverman nghi ngờ trước rồi mới nhờ Kemp, nên Kemp không phải người đầu tiên → NO."),
        "3": ex("“the use of vellum … was consistent with Leonardo’s known experiments during his Milanese period”", "Bài chỉ nói ‘thử nghiệm’ với vellum, không nói ông dùng thường xuyên → NOT GIVEN."),
        "4": ex("“there appeared to be a partial match”", "Chỉ trùng khớp một phần, không phải hoàn toàn → NO."),
        "5": ex("“she died shortly thereafter at the age of 14, possibly from childbirth complications”", "Có thể do biến chứng sinh nở (không chắc chắn, không phải bệnh) → NO."),
        "6": ex("“the subtle shading of the sitter’s face, the exquisite treatment of her hair …”", "Chi tiết và cách đánh bóng tinh tế → B."),
        "7": ex("“displayed Leonardo’s characteristic sfumato technique—the subtle blending of tones”", "→ B."),
        "8": ex("“Critics argue that the portrait lacks the dynamism and innovation typical of Leonardo’s other works.”", "→ B. C sai: chất màu phù hợp với cuối thế kỷ 15."),
        "9": ex("“it may have been commissioned to commemorate her short life”", "commemorate = tưởng niệm → memorial piece → B."),
        "10": ex("“purchased at a small auction in Switzerland”", "→ Switzerland."),
        "11": ex("“These prints, made in the paint layer before it dried”", "→ paint layer."),
        "12": ex("“it could have been created by one of Leonardo’s pupils or a talented contemporary imitator”", "→ pupils."),
        "13": ex("“The debate surrounding La Bella Principessa reflects broader challenges in art authentication.”", "→ art authentication."),
    },
}

# ---------------------------------------------------------------- The Rise of Coffee Houses
coffee_rise = {
    "passages": [{
        "title": "The Rise of Coffee Houses",
        "text": page("The Rise of Coffee Houses", None, [
            (None, "Today, the coffee shop is a familiar feature of towns and cities everywhere, a place to meet friends, work, or simply pause during a busy day. But the coffee house is far from a modern invention. Centuries ago, coffee houses played a remarkable role in social and intellectual life, serving as centres of conversation, business and the exchange of ideas."),
            (None, "Coffee itself came to many parts of the world from elsewhere, and as the drink spread, places devoted to serving it began to appear. These establishments quickly became more than places simply to drink coffee. They became social spaces where people from different backgrounds could gather, sit together, and talk — something that was not always easy to do elsewhere."),
            (None, "Part of the appeal of the coffee house lay in the drink it served. Unlike alcoholic drinks, which dull the mind, coffee was thought to sharpen it, keeping people alert and encouraging lively conversation. A place where people gathered to drink coffee was therefore a place of talk and thought, rather than of drunkenness, and this gave coffee houses a particular character. They gained a reputation as places where serious matters could be discussed and where ideas could be shared and debated."),
            (None, "Coffee houses became important centres of intellectual life. People went to them not only to drink but to read, to discuss the news, and to exchange opinions on all manner of subjects. In an age when information was harder to come by, the coffee house was a place where one could learn what was happening in the world, hear a range of views, and take part in debate. For many, they served as a kind of informal school, where knowledge and ideas circulated freely."),
            (None, "They were also important for business and commerce. Merchants and traders met in coffee houses to discuss deals, share information about prices and markets, and conduct their affairs. Some coffee houses became so closely associated with particular kinds of business that they effectively served as early meeting places for merchants and financiers, and in certain cases important commercial institutions grew out of the gatherings that took place in them."),
            (None, "The atmosphere of the coffee house encouraged a certain equality. Within its walls, people of different ranks could, to some extent, mix and converse more freely than was usual in the wider society of the time. Anyone who could pay for a cup of coffee could enter, sit down, and join the conversation. This relatively open atmosphere was part of what made coffee houses such lively and productive places."),
            (None, "Of course, not everyone approved. Some in authority viewed coffee houses with suspicion, precisely because they were places where people gathered to talk, share news, and discuss ideas, including ideas that those in power might prefer not to be discussed. At various times, attempts were made to control or restrict them, though coffee houses generally proved too popular and too useful to suppress."),
            (None, "The coffee house, then, was far more than a place to enjoy a drink. It was a centre of conversation, learning and commerce, a space where ideas and information flowed freely, and where people of different backgrounds could meet and talk. In this respect, the coffee houses of the past were the ancestors not only of today’s cafés but of many of the ways in which people still come together to share ideas."),
        ]),
        "groups": [
            {"instr": "Questions 1–5<br>Complete each sentence with the correct ending, <b>A–H</b>, below.", "type": "match",
             "box": [["A", "discuss deals and share information about markets"], ["B", "they became social spaces where people could gather and talk"],
                     ["C", "a kind of informal school where ideas circulated"], ["D", "alcoholic drinks, which dull the mind"],
                     ["E", "they were too expensive for ordinary people"], ["F", "they were places where people gathered to share news and ideas"],
                     ["G", "they served only one kind of customer"], ["H", "coffee was difficult to obtain"]],
             "items": [{"q": 1, "text": "Coffee houses became more than places to drink because"},
                       {"q": 2, "text": "Coffee was thought to sharpen the mind, unlike"},
                       {"q": 3, "text": "In an age when information was scarce, coffee houses served as"},
                       {"q": 4, "text": "Merchants met in coffee houses to"},
                       {"q": 5, "text": "Some in authority were suspicious of coffee houses because"}]},
            {"instr": "Questions 6–11<br>Do the following statements agree with the information given in Reading Passage 1?" + TFNG,
             "type": "choice", "choices": CHOICE, "items": [
                {"q": 6, "text": "Coffee houses were places where people from different backgrounds could gather."},
                {"q": 7, "text": "Coffee was believed to make people alert and encourage conversation."},
                {"q": 8, "text": "Coffee houses charged very high prices to keep out ordinary people."},
                {"q": 9, "text": "Some important commercial institutions grew out of coffee-house gatherings."},
                {"q": 10, "text": "Attempts to control coffee houses always succeeded."},
                {"q": 11, "text": "Coffee houses were banned across Europe before the 19th century."}]},
            {"instr": "Questions 12–13<br>Complete the notes below.<br>Choose <b>ONE WORD ONLY</b> from the passage for each answer.", "type": "html",
             "html": "<h4>The Role and Atmosphere of Early Coffee Houses</h4><ul>"
                     "<li>Provided an open environment that promoted a degree of [[12]] among customers of varying social ranks.</li>"
                     "<li>Functioned as the [[13]] of modern cafés and contemporary spaces for exchanging ideas.</li></ul>"},
        ],
    }],
    "answers": {"1": "B", "2": "D", "3": "C", "4": "A", "5": "F", "6": "TRUE", "7": "TRUE", "8": "FALSE", "9": "TRUE",
                "10": "FALSE", "11": "NOT GIVEN", "12": "equality", "13": "ancestors"},
    "explain": {
        "1": ex("“They became social spaces where people from different backgrounds could gather, sit together, and talk”", "→ B."),
        "2": ex("“Unlike alcoholic drinks, which dull the mind, coffee was thought to sharpen it”", "→ D."),
        "3": ex("“In an age when information was harder to come by … they served as a kind of informal school”", "→ C."),
        "4": ex("“Merchants and traders met in coffee houses to discuss deals, share information about prices and markets”", "→ A."),
        "5": ex("“Some in authority viewed coffee houses with suspicion, precisely because they were places where people gathered to talk, share news, and discuss ideas”", "→ F."),
        "6": ex("“social spaces where people from different backgrounds could gather”", "→ TRUE."),
        "7": ex("“coffee was thought to sharpen it, keeping people alert and encouraging lively conversation”", "→ TRUE."),
        "8": ex("“Anyone who could pay for a cup of coffee could enter”", "Quán mở cửa cho bất kỳ ai trả tiền một tách cà phê, không nhằm ngăn người bình dân → FALSE."),
        "9": ex("“important commercial institutions grew out of the gatherings that took place in them”", "→ TRUE."),
        "10": ex("“attempts were made to control or restrict them, though coffee houses generally proved too popular and too useful to suppress”", "Các nỗ lực kiểm soát thường thất bại → FALSE."),
        "11": ex("—", "Bài không nhắc đến việc cấm quán cà phê khắp châu Âu → NOT GIVEN."),
        "12": ex("“The atmosphere of the coffee house encouraged a certain equality.”", "→ equality."),
        "13": ex("“the coffee houses of the past were the ancestors not only of today’s cafés”", "→ ancestors."),
    },
}

# ---------------------------------------------------------------- Tasmanian tiger
tiger = {
    "passages": [{
        "title": "Tasmanian Tiger",
        "text": page("Tasmanian Tiger", None, [
            ("A", "Although it was called tiger, it looked like a dog with black stripes on its back and it was the largest known carnivorous marsupial of modern times. Yet, despite its fame for being one of the most fabled animals in the world, it is one of the least understood of Tasmania’s native animals. The scientific name for the Tasmanian tiger is Thylacine and it is believed that they have become extinct in the 20th century."),
            ("B", "Fossils of thylacines dating from almost 12 million years ago have been dug up at various places in Victoria, South Australia and Western Australia. They were widespread in Australia 7,000 years ago, but have probably been extinct on the continent for 2,000 years. This is believed to be because of the introduction of dingoes around 8,000 years ago. Because of disease, thylacine numbers may have been declining in Tasmania at the time of European settlement 200 years ago, but the decline was certainly accelerated by the new arrivals. The last known Tasmanian tiger died in Hobart Zoo in 1936 and the animal is officially classified as extinct. Technically, this means that it has not been officially sighted in the wild or captivity for 50 years. However, there are still unsubstantiated sightings."),
            ("C", "Hans Naarding, whose study of animals had taken him around the world, was conducting a survey of a species of endangered migratory bird. The sight he saw that night is now regarded as the most credible sighting recorded of a thylacine that many believe has been extinct for more than 70 years."),
            ("D", "‘I had to work at night,’ Naarding takes up the story. ‘I was in the habit of intermittently shining a spotlight around. The beam fell on an animal in front of the vehicle, less than 10m away. Instead of risking movement by grabbing for a camera, I decided to register very carefully what I was seeing. The animal was about the size of a small shepherd dog, a very healthy male in prime condition. What set it apart from a dog, though, was a slightly sloping hindquarter, with a fairly thick tail being a straight continuation of the backline of the animal. It had 12 distinct stripes on its back, continuing onto its butt. I knew perfectly well what I was seeing. As soon as I reached for the camera, it disappeared into the tea-tree undergrowth and scrub.’"),
            ("E", "The director of Tasmania’s National Parks at the time, Peter Morrow, decided in his wisdom to keep Naarding’s sighting of the thylacine secret for two years. When the news finally broke, it was accompanied by pandemonium. ‘I was besieged by television crews, including four to five from Japan, and others from the United Kingdom, Germany, New Zealand and South America,’ said Naarding."),
            ("F", "Government and private search parties combed the region, but no further sightings were made. The tiger, as always, had escaped to its lair, a place many insist exists only in our imagination. But since then, the thylacine has staged something of a comeback, becoming part of Australian mythology."),
            ("G", "There have been more than 4,000 claimed sightings of the beast since it supposedly died out, and the average claims each year reported to authorities now number 150. Associate professor of zoology at the University of Tasmania, Randolph Rose, has said he dreams of seeing a thylacine. But Rose, who in his 35 years in Tasmanian academia has fielded countless reports of thylacine sightings, is now convinced that his dream will go unfulfilled."),
            ("H", "‘The consensus among conservationists is that usually any animal with a population base of less than 1,000 is headed for extinction within 60 years,’ says Rose. ‘Sixty years ago, there was only one thylacine that we know of, and that was in Hobart Zoo,’ he says."),
            ("I", "Dr David Pemberton, curator of zoology at the Tasmanian Museum and Art Gallery, whose PhD thesis was on the thylacine, says that despite scientific thinking that 500 animals are required to sustain a population, the Florida panther is down to a dozen or so animals and, while it does have some inbreeding problems, is still ticking along. ‘I’ll take a punt and say that, if we manage to find a thylacine in the scrub, it means that there are 50-plus animals out there.’"),
            ("J", "After all, animals can be notoriously elusive. The strange fish known as the coelacanth, with its ‘proto-legs’, was thought to have died out along with the dinosaurs 70 million years ago until a specimen was dragged to the surface in a shark net off the south-east coast of South Africa in 1938."),
            ("K", "Wildlife biologist Nick Mooney has the unenviable task of investigating all ‘sightings’ of the tiger, totalling 4,000 since the mid-1980s, and averaging about 150 a year. It was Mooney who was first consulted late last month about the authenticity of digital photographic images purportedly taken by a German tourist while on a recent bushwalk in the state. On face value, Mooney says, the account of the sighting, and the two photographs submitted as the proof amount to one of the most convincing cases for the species’ survival he has seen."),
            ("L", "And Mooney has seen it all – the mistakes, the hoaxes, the illusions and the plausible accounts of sightings. Hoaxers aside, most people who report sightings end up believing they have seen a thylacine, and are themselves believable to the point they could pass a lie-detector test, according to Mooney. Others, having tabled a creditable report, then become utterly obsessed, like the Tasmanian who has registered 99 thylacine sightings to date. Mooney has seen individuals bankrupted by the obsession, and families destroyed. ‘It is a blind optimism that something is, rather than a cynicism that something isn’t,’ Mooney says. ‘If something crosses the road, it’s not a case of “I wonder what that was?” Rather, it is a case of “that’s a thylacine!” It is a bit like a gold prospector’s blind faith, “it has got to be there”.’"),
            ("M", "However, Mooney treats all reports on face value. ‘I never try to embarrass people or make fools of them. But the fact that I don’t pack the car immediately they ring can often be taken as ridicule. Obsessive characters get irate that someone in my position is not out there when they think the thylacine is there.’"),
            ("N", "But Hans Naarding, whose sighting of a striped animal two decades ago was the highlight of ‘a life of animal spotting’, remains bemused by the time and money people waste on tiger searches. He says resources would be better applied to save the Tasmanian devil, and helping migratory bird populations that are declining as a result of shrinking wetlands across Australia."),
            ("O", "Could the thylacine still be out there? ‘Sure,’ Naarding says. But he also says any discovery of surviving thylacines would be ‘rather pointless’. ‘How do you save a species from extinction? What could you do with it? If there are thylacines out there, they are better off right where they are.’"),
        ]),
        "groups": [
            {"instr": "Questions 14–17<br>Complete the summary below.<br>Choose <b>NO MORE THAN TWO WORDS</b> from the passage for each answer.", "type": "html",
             "html": "<p>The Tasmanian tiger, also called thylacine, resembles a dog and has [[14]] on its fur coat. Many fossils have been found, showing that thylacines had existed as early as [[15]] years ago. They lived throughout [[16]] before disappearing from the mainland. And soon after the [[17]] settlers arrived, the size of the thylacine population in Tasmania shrank at a higher speed.</p>"},
            {"instr": "Questions 18–23<br>Look at the following statements and the list of people below.<br>Match each statement with the correct person, <b>A–D</b>.<br><b>NB</b> You may use any letter more than once.",
             "type": "match", "boxTitle": "List of People",
             "box": [["A", "Hans Naarding"], ["B", "Randolph Rose"], ["C", "David Pemberton"], ["D", "Nick Mooney"]],
             "items": [{"q": 18, "text": "His report of seeing a live thylacine in the wild attracted international interest."},
                       {"q": 19, "text": "Many eye-witnesses’ reports are not trustworthy."},
                       {"q": 20, "text": "It doesn’t require a certain number of animals to ensure the survival of a species."},
                       {"q": 21, "text": "There is no hope of finding a surviving Tasmanian tiger."},
                       {"q": 22, "text": "Do not disturb them if there are any Tasmanian tigers still living today."},
                       {"q": 23, "text": "The interpretation of evidence can be affected by people’s beliefs."}]},
            {"instr": "Questions 24–26<br>Choose the correct letter, <b>A</b>, <b>B</b>, <b>C</b> or <b>D</b>.", "type": "mcq", "items": [
                mcq(24, "Hans Naarding’s sighting has resulted in",
                    ["government and organisations’ cooperative efforts to protect the thylacine.", "extensive interest in finding a living thylacine.",
                     "an increase in the number of reports of the thylacine worldwide.", "growth of the popularity of the thylacine in literature."]),
                mcq(25, "The example of the coelacanth is to illustrate that",
                    ["it lived in the same period as the dinosaurs.", "dinosaurs evolved legs.", "some animals are difficult to catch in the wild.", "the extinction of certain species can be mistaken."]),
                mcq(26, "Mooney believes that all sighting reports should be",
                    ["given some credit as they claim, even if they are untrue.", "acted upon immediately.", "viewed as equally untrustworthy.", "questioned and carefully investigated."])]},
        ],
    }],
    "answers": {"14": "(black) stripes", "15": "12 million|twelve million", "16": "Australia", "17": "European",
                "18": "A", "19": "D", "20": "C", "21": "B", "22": "A", "23": "D", "24": "B", "25": "D", "26": "A"},
    "explain": {
        "14": ex("A: “it looked like a dog with black stripes on its back”", "→ black stripes."),
        "15": ex("B: “Fossils of thylacines dating from almost 12 million years ago”", "→ 12 million."),
        "16": ex("B: “They were widespread in Australia 7,000 years ago”", "lived throughout = widespread → Australia."),
        "17": ex("B: “at the time of European settlement … the decline was certainly accelerated by the new arrivals”", "shrank at a higher speed = decline accelerated → European."),
        "18": ex("E: “I was besieged by television crews, including four to five from Japan, and others from the United Kingdom …”", "→ A (Naarding)."),
        "19": ex("L: “Mooney has seen it all – the mistakes, the hoaxes, the illusions …”", "→ D (Mooney)."),
        "20": ex("I: “despite scientific thinking that 500 animals are required … the Florida panther is down to a dozen or so animals … still ticking along”", "→ C (Pemberton)."),
        "21": ex("G: “is now convinced that his dream will go unfulfilled”", "→ B (Rose)."),
        "22": ex("O: “If there are thylacines out there, they are better off right where they are.”", "→ A (Naarding)."),
        "23": ex("L: “It is a blind optimism that something is … ‘that’s a thylacine!’”", "Niềm tin khiến người ta hiểu sai bằng chứng → D (Mooney)."),
        "24": ex("E–F: “pandemonium … Government and private search parties combed the region”", "→ B."),
        "25": ex("J: “was thought to have died out along with the dinosaurs … until a specimen was dragged to the surface”", "Tưởng đã tuyệt chủng nhưng thật ra chưa → D."),
        "26": ex("M: “However, Mooney treats all reports on face value.”", "on face value = tin như người báo cáo nói → A."),
    },
}

# ---------------------------------------------------------------- Muscle Loss
muscle = {
    "passages": [{
        "title": "Muscle Loss",
        "text": page("Muscle Loss", None, [
            ("A", "For people confined to bed for long periods of time, or for astronauts in microgravity, muscle wasting is a serious problem. Wasting, or atrophy, is a symptom not only of disuse and injury, but of many diseases, including kidney failure, cancer and AIDS. Once enough muscle has been lost, a vicious cycle sets in as exercise becomes increasingly difficult, which in turn leads to disuse and further atrophy."),
            ("B", "Despite more than three decades of research into alternatives, the only way to stop such patients losing muscle is a long course of physiotherapy involving weight-bearing exercise, but this is of little use to the weakest and sickest – and in most cases, starts only after wasting has already set in. The use of anabolic steroids is being explored for some conditions. But these compounds have a huge range of effects on the body besides promoting muscle growth, some of them undesirable, and only appear to work well in conjunction with exercise."),
            ("C", "Alfred Goldberg, a cell biologist at Harvard University, began studying muscle atrophy in the late 1960s. What he and others discovered was that, rather than being a passive side effect of disuse or disease, muscle wasting is an active process controlled by a complex genetic pathway. So, if someone found out how it was turned on, it ought to be possible to turn it off. ‘Back then we didn’t know the pathway for muscle breakdown,’ says Goldberg, ‘but about five years ago our work showed that no matter what the trigger – disuse, metabolic disease or fasting – the same biochemical programme is responsible.’"),
            ("D", "The process involves the ubiquitin-proteasome pathway (UPP), the disposal machinery used to break down unwanted proteins in the cell. Once the system has been activated, ubiquitin ‘destroy me’ labels are added to muscle proteins. This breaks down the muscle filaments within cells, but does not change the number of muscle cells. Instead, they become thinner and weaker. Further studies showed that at least 90 genes are involved in atrophy; Goldberg calls them ‘atrogenes’. Although it is still unknown which of these genes triggers atrophy, it soon became clear that two of them are essential to the process. Atrogin1 and muRF1 were first described in 2001 and are the only two atrogenes active only during muscle atrophy. They code for ubiquitin ligases, the enzymes that attach the ‘destroy me’ labels to proteins. The genes are barely active in normal muscle, but expression levels shoot up in sick animals. Knock out either, and muscle wasting all but stops."),
            ("E", "An experiment was conducted on a ‘superboy’ who was normal at birth, lacking fat; by the age of five, he was excellent at weightlifting, lifting as much as three kilograms. The scientists found that this is closely related to his mother, who is a professional runner, and that his extended family has unusually strong abilities. Doctors later found that the boy had a mutation in the gene that produces myostatin, a protein that normally limits muscle growth."),
            ("F", "There are still many gaps to be filled in, but those in the field agree that the question is no longer if we can develop anti-wasting treatments, but when. As researchers close in on this target, excitement is mounting about exactly what such treatments could achieve. Patients due to be confined to bed for more than a few days could be given the drug as soon as they begin bed rest to prevent muscle loss that would otherwise slow their recovery. Weaning patients off respirators would become easier as doctors could prevent wasting of the diaphragm. Disease need no longer lead to weakness, and broken bones would not mean long and painful physiotherapy sessions to rebuild muscle strength. And since loss of muscle mass is a major reason why we grow frail with age, an anti-wasting drug could keep older people on their feet and living independently for longer."),
            ("G", "The prospect of preventing atrophy is also of great interest to NASA, particularly in view of its much talked-about mission to Mars. By the time astronauts reach the Red Planet, they can expect to lose up to 25 per cent of their muscle mass and be too weak to walk, let alone put on a space suit and carry out repairs. That is why Goldberg’s work is funded by the National Space Biomedical Research Institute in Houston, Texas, set up by NASA."),
            ("H", "While there are valid medical and space applications for anti-wasting drugs, as a safer alternative to steroids they will inevitably be hugely tempting for athletes too, not to mention the lazy as well. Although Goldberg is keen to point out that helping cheats and couch potatoes is not the focus of his work, he admits that it will undoubtedly happen sooner or later."),
        ]),
        "groups": [
            {"instr": "Questions 14–19<br>Reading Passage 2 has eight paragraphs, <b>A–H</b>.<br>Which paragraph contains the following information?<br>Write the correct letter, <b>A–H</b>.",
             "type": "match", "letters": "ABCDEFGH", "items": [
                {"q": 14, "text": "a description of a boy with unusual muscle strength"},
                {"q": 15, "text": "a reference to the limitations of current treatments for muscle loss"},
                {"q": 16, "text": "a mention of a space agency’s interest in anti-wasting research"},
                {"q": 17, "text": "a reason why space travel could lead to severe muscle loss"},
                {"q": 18, "text": "an explanation of the biological process that causes muscle breakdown"},
                {"q": 19, "text": "a prediction of the wide-ranging benefits of anti-wasting drugs"}]},
            {"instr": "Questions 20–21<br>Choose <b>TWO</b> letters, <b>A–E</b>.", "type": "multi", "qs": [20, 21],
             "text": "Which TWO statements are true about the genes Atrogin1 and muRF1?",
             "options": ["They are active in normal muscle tissue.", "They are only active during muscle atrophy.", "They prevent the breakdown of muscle proteins.",
                         "They are responsible for producing muscle filaments.", "They code for enzymes that label proteins for destruction."]},
            {"instr": "Questions 22–26<br>Complete the summary below.<br>Choose <b>ONE WORD ONLY</b> from the passage for each answer.", "type": "html",
             "html": "<p>The study of the ‘superboy’ revealed he had very little [[22]] at birth. By the age of five, he could lift up to [[23]] kilograms. His mother works as a [[24]], and other members of his family have [[25]] great strength. This condition is linked to a lack of [[26]].</p>"},
        ],
    }],
    "answers": {"14": "E", "15": "B", "16": "G", "17": "A", "18": "D", "19": "F", "20": "B", "21": "E",
                "22": "fat", "23": "three|3", "24": "runner", "25": "unusually", "26": "myostatin"},
    "explain": {
        "14": ex("E: “a ‘superboy’ … by the age of five, he was excellent at weightlifting”", "→ E."),
        "15": ex("B: “the only way … is a long course of physiotherapy … of little use to the weakest and sickest”", "Hạn chế của các phương pháp điều trị hiện tại → B."),
        "16": ex("G: “The prospect of preventing atrophy is also of great interest to NASA”", "→ G."),
        "17": ex("A: “for astronauts in microgravity, muscle wasting is a serious problem”", "Nguyên nhân là môi trường vi trọng lực → A. (G chỉ nói mức độ mất cơ khi lên sao Hoả, không nêu nguyên nhân.)"),
        "18": ex("D: “The process involves the ubiquitin-proteasome pathway … ‘destroy me’ labels are added to muscle proteins”", "→ D."),
        "19": ex("F: “excitement is mounting about exactly what such treatments could achieve. Patients … respirators … older people …”", "→ F."),
        "20": ex("D: “are the only two atrogenes active only during muscle atrophy”", "→ B. A sai: gen hầu như không hoạt động trong cơ bình thường."),
        "21": ex("D: “They code for ubiquitin ligases, the enzymes that attach the ‘destroy me’ labels to proteins.”", "→ E."),
        "22": ex("E: “normal at birth, lacking fat”", "→ fat."),
        "23": ex("E: “lifting as much as three kilograms”", "→ three."),
        "24": ex("E: “his mother, who is a professional runner”", "→ runner."),
        "25": ex("E: “his extended family has unusually strong abilities”", "→ unusually."),
        "26": ex("E: “a mutation in the gene that produces myostatin, a protein that normally limits muscle growth”", "Đột biến gen làm thiếu myostatin → myostatin."),
    },
}

# ---------------------------------------------------------------- Memory Decoding
memory = {
    "passages": [{
        "title": "Memory Decoding",
        "text": page("Memory Decoding", None, [
            (None, "Try this memory test: Study each face and compose a vivid image for the person’s first and last name. Rose Leo, for example, could be a rosebud and a lion. The Examinations School at Oxford University is an austere building of oak-panelled rooms, large Gothic windows, and looming portraits of eminent dukes and earls. It is where generations of Oxford students have tested their memory on final exams, and it is where, last August, 34 contestants gathered at the World Memory Championships to be examined in an entirely different manner."),
            ("A", "In timed trials, contestants were challenged to look at and then recite a two-page poem, memorize rows of 40-digit numbers, recall the names of 110 people after looking at their photographs, and perform seven other feats of extraordinary retention. Some tests took just a few minutes; others lasted hours. In the 14 years since the World Memory Championships was founded, no one has memorized the order of a shuffled deck of playing cards in less than 30 seconds. That nice round number has become the four-minute mile of competitive memory, a benchmark that the world’s best ‘mental athletes’, as some of them like to be called, are closing in on. Most contestants claim to have just average memories, and scientific testing confirms that they’re not just being modest. Their feats are based on tricks that capitalize on how the human brain encodes information. Anyone can learn them."),
            ("B", "Psychologists Elizabeth Valentine and John Wilding, authors of the monograph Superior Memory, recently teamed up with Eleanor Maguire, a neuroscientist at University College London, to study eight people, including Karsten, who had finished near the top of the World Memory Championships. They wondered if the contestants’ brains were different in some way. The researchers put the competitors and a group of control subjects into an MRI machine and asked them to perform several different memory tests while their brains were being scanned. When it came to memorizing sequences of three-digit numbers, the difference between the memory contestants and the control subjects was, as expected, immense. However, when they were shown photographs of magnified snowflakes, images that the competitors had never tried to memorize before, the champions did no better than the control group. When the researchers analyzed the brain scans, they found that the memory champs were activating some brain regions that were different from those the control subjects were using. These regions, which included the right posterior hippocampus, are known to be involved in visual memory and spatial navigation."),
            ("C", "It might seem odd that the memory contestants would use visual imagery and spatial navigation to remember numbers, but the activity makes sense when their techniques are revealed. Cooke, a 23-year-old cognitive-science graduate student with a shoulder-length mop of curly hair, is a grand master of brain storage. He can memorize the order of 10 decks of playing cards in less than an hour or one deck of cards in less than a minute. He is closing in on the 30-second deck. In the Lamb and Flag pub, Cooke pulled out a deck of cards and shuffled it. He held up three cards – the 7 of spades, the queen of clubs, and the 10 of spades. He pointed at a fireplace and said, ‘Destiny’s Child is whacking Franz Schubert with handbags.’ The next three cards were the king of hearts, the king of spades, and the jack of clubs."),
            ("D", "How did he do it? Cooke has already memorized a specific person, verb, and object that he associates with each card in the deck. For example, for the 7 of spades, the person (or, in this case, persons) is always the singing group Destiny’s Child, the action is surviving a storm, and the image is a dinghy. The queen of clubs is always his friend Henrietta, the action is thwacking with a handbag, and the image is of wardrobes filled with designer clothes. When Cooke commits a deck to memory, he does it three cards at a time. Every three-card group forms a single image of a person doing something to an object. The first card in the triplet becomes the person, the second the verb, the third the object. He then places those images along a specific familiar route, such as the one he took through the Lamb and Flag. In competitions, he uses an imaginary route that he has designed to be as smooth and downhill as possible. When it comes time to recall, Cooke takes a mental walk along his route and translates the images into cards. That’s why the MRIs of the memory contestants showed activation in the brain areas associated with visual imagery and spatial navigation."),
            ("E", "The more resonant the images are, the more difficult they are to forget. But even meaningful information is hard to remember when there’s a lot of it. That’s why competitive memorizers place their images along an imaginary route. That technique, known as the loci method, reportedly originated in 477 BC with the Greek poet Simonides of Ceos. Simonides was the sole survivor of a roof collapse that killed all the other guests at a royal banquet. The bodies were mangled beyond recognition, but Simonides was able to reconstruct the guest list by closing his eyes and recalling each individual around the dinner table. What he had discovered was that our brains are exceptionally good at remembering images and spatial information. Evolutionary psychologists have offered an explanation: presumably, our ancestors found it important to recall where they found their last meal or the way back to the cave. After Simonides’ discovery, the loci method became popular across ancient Greece as a trick for memorizing speeches and texts. Aristotle wrote about it, and later a number of treatises on the art of memory were published in Rome. Before printed books, the art of memory was considered a staple of classical education, on a par with grammar, logic, and rhetoric."),
            ("F", "The most famous of the naturals was the Russian journalist S.V. Shereshevski, who could recall long lists of numbers memorized decades earlier, as well as poems, strings of nonsense syllables, and just about anything else he was asked to remember. ‘The capacity of his memory had no distinct limits,’ wrote Alexander Luria, the Russian psychologist who studied him. Shereshevski also had synesthesia, a rare condition in which the senses become intertwined. For example, every number may be associated with a colour or every word with a taste. Synesthetic reactions evoke a response in more areas of the brain, making memory easier."),
            ("G", "K. Anders Ericsson, a Swedish-born psychologist at Florida State University, thinks anyone can acquire Shereshevski’s skills. He cites an experiment with S. F., an undergraduate who was paid to take a standard test of memory called the digit span for one hour a day, two or three days a week. When he started, he could hold, like most people, only about seven digits in his head at any given time (conveniently, the length of a phone number). Over two years, S. F. completed 250 hours of testing. By then, he had stretched his digit span from 7 to more than 80. The study of S. F. led Ericsson to believe that innately superior memory doesn’t exist at all. When he reviewed original case studies of naturals, he found that exceptional memorizers were using techniques – sometimes without realizing it – and lots of practice. Often, exceptional memory was only for a single type of material, like digits. ‘If we look at some of these memory tasks, they’re the kind of thing most people don’t even waste one hour practicing, but if they wasted 50 hours, they’d be exceptional at it,’ Ericsson says. It would be remarkable, he adds, to find a ‘person who is exceptional across a number of tasks. I don’t think that there’s any compelling evidence that there are such people.’"),
        ]),
        "groups": [
            {"instr": "Questions 27–31<br>Reading Passage 3 has seven paragraphs, <b>A–G</b>.<br>Which paragraph contains the following information?<br>Write the correct letter, <b>A–G</b>.",
             "type": "match", "letters": "ABCDEFG", "items": [
                {"q": 27, "text": "the reason why the competence of super memory is significant in academic settings"},
                {"q": 28, "text": "mention of a contest for extraordinary memory held in consecutive years"},
                {"q": 29, "text": "a demonstrative example of an extraordinary person doing an unusual recalling game"},
                {"q": 30, "text": "a belief that extraordinary memory can be gained through enough practice"},
                {"q": 31, "text": "a depiction of the rare ability which assists the extraordinary memory reactions"}]},
            {"instr": "Questions 32–36<br>Complete the summary below.<br>Choose <b>NO MORE THAN THREE WORDS</b> from the passage for each answer.", "type": "html",
             "html": "<p>Using visual imagery and spatial navigation to remember numbers is investigated and explained. In a pub, Ed Cooke spoke a string of odd words when he held up cards. The 7 of spades (the first card of the group) was remembered because he encoded it as a [[32]], and he commits the deck to memory [[33]] at a time. When it comes time to recall, Cooke takes a [[34]] along his route and translates the imaginary scenes into cards. This superior memory skill can be traced back to ancient times: the strategy was called the [[35]], and the art of memory had been a major subject in ancient [[36]].</p>"},
            {"instr": "Questions 37–38<br>Choose <b>TWO</b> letters, <b>A–E</b>.", "type": "multi", "qs": [37, 38],
             "text": "According to the passage, which TWO activities at the World Memory Championships need good memory?",
             "options": ["memorizing long rows of digits", "recalling people’s faces", "writing a long Greek poem", "matching names with photographs of people", "recalling what people ate and did yesterday"]},
            {"instr": "Questions 39–40<br>Choose <b>TWO</b> letters, <b>A–E</b>.", "type": "multi", "qs": [39, 40],
             "text": "Which TWO findings came out of the MRI experiment by Elizabeth Valentine, John Wilding and Eleanor Maguire?",
             "options": ["The champions’ brains are different in structure from those of ordinary people.",
                         "The champions performed far better than the control subjects when memorizing sequences of three-digit numbers.",
                         "The champions did much worse when they were asked to remember photographs.",
                         "The memory champions activated more brain regions than the control subjects.",
                         "Some parts of the brain that the champions used deal with visual and spatial memory."]},
        ],
    }],
    "answers": {"27": "E", "28": "A", "29": "C", "30": "G", "31": "F", "32": "person", "33": "three cards",
                "34": "mental walk", "35": "loci method", "36": "Greece", "37": "A", "38": "D", "39": "B", "40": "E"},
    "explain": {
        "27": ex("E: “Before printed books, the art of memory was considered a staple of classical education”", "Trí nhớ là môn cốt lõi trong giáo dục → E."),
        "28": ex("A: “In the 14 years since the World Memory Championships was founded”", "Cuộc thi tổ chức hằng năm → A."),
        "29": ex("C: “He held up three cards … and said, ‘Destiny’s Child is whacking Franz Schubert with handbags.’”", "→ C."),
        "30": ex("G: “Ericsson … thinks anyone can acquire Shereshevski’s skills … lots of practice”", "→ G."),
        "31": ex("F: “Shereshevski also had synesthesia, a rare condition … making memory easier”", "→ F."),
        "32": ex("D: “The first card in the triplet becomes the person”", "→ person."),
        "33": ex("D: “he does it three cards at a time”", "→ three cards."),
        "34": ex("D: “Cooke takes a mental walk along his route and translates the images into cards”", "→ mental walk."),
        "35": ex("E: “That technique, known as the loci method”", "→ loci method."),
        "36": ex("E: “the loci method became popular across ancient Greece … a staple of classical education”", "→ Greece."),
        "37": ex("A: “memorize rows of 40-digit numbers, recall the names of 110 people after looking at their photographs”", "A (dãy số) và D (ghép tên với ảnh). B chỉ nhớ mặt, không có tên; C, E không được nhắc đến."),
        "38": ex("A: “memorize rows of 40-digit numbers, recall the names of 110 people after looking at their photographs”", "A (dãy số) và D (ghép tên với ảnh). B chỉ nhớ mặt, không có tên; C, E không được nhắc đến."),
        "39": ex("B: “When it came to memorizing sequences of three-digit numbers, the difference … was, as expected, immense … These regions … are known to be involved in visual memory and spatial navigation.”", "B và E. D sai: các nhà vô địch dùng vùng não khác, không phải nhiều hơn; C sai: họ làm ngang nhóm đối chứng."),
        "40": ex("B: “When it came to memorizing sequences of three-digit numbers, the difference … was, as expected, immense … These regions … are known to be involved in visual memory and spatial navigation.”", "B và E. D sai: các nhà vô địch dùng vùng não khác, không phải nhiều hơn; C sai: họ làm ngang nhóm đối chứng."),
    },
}

NATIVE = [(24, "Portrait of Bianca Sforza", bianca), (25, "The Rise of Coffee Houses", coffee_rise),
          (27, "Tasmanian tiger", tiger), (28, "Muscle loss", muscle), (29, "Memory decoding", memory)]
# already on the site: linked to the original passage
LINKED = [{"n": 26, "name": "The Origins of Cinema", "skill": "reading", "book": 101, "test": 1, "part": 1}]


# ---------------------------------------------------------------- Sleep study (10/12, screenshots; only Q5-13 were supplied)
sleep = {
    "passages": [{
        "title": "Sleep Study on Modern-Day Hunter-Gatherers Dispels Popular Notions",
        "text": page("Sleep Study on Modern-Day Hunter-Gatherers Dispels Popular Notions", None, [
            ("A", "The sleep troubles common in modern life have long been blamed on our industrial society, from the city lights, long work hours and commutes, to caffeine and the Internet. Sleep researchers often look back on a time when humans were able to get more rest by sleeping and waking to the rhythms of the sun. It turns out that this may not be quite right. In fact, our ancestors may not have been getting the recommended eight hours of sleep, either."),
            ("B", "In a recent study, researchers travelled all over the world to examine sleep in some of the world’s last remaining hunter-gatherer societies – the Hadza of Tanzania, the San of Namibia, and the Tsimane of Bolivia. Cut off from media, electricity and other distractions, these pre-industrial societies are thought to sleep the way humans did more than 10,000 years ago. Travelling to where they lived, often in humid, remote locations, researchers used medical devices to record the sleeping habits of 94 of these tribespeople and ended up collecting data representing 1,165 days."),
            ("C", "They found very similar sleep patterns despite their geographic isolation. On average, all three groups sleep a little less than 6.5 hours a night, do not take naps, and don’t go to sleep when it gets dark. Like many of us, the Hadza, San, and Tsimane spend more time in bed – from 6.9 to 8.5 hours – than they do actually sleeping. This adds up to a sleep efficiency that is very similar to today’s industrial populations."),
            ("D", "According to Jerome Siegel, director of the University of California’s Center for Sleep Research, evidence suggests sleep habits may not be environmental or cultural, but central to the physical makeup of humans. These findings question the millions of dollars that have been spent on research that tries to explain why some sleepers get only about six hours of sleep a night. Also, such findings question whether lack of sleep is a cause of obesity, mood disorders, and other physical and mental illnesses which have become so common in recent decades. Scientists have documented that people’s energy often falls in the mid-afternoon. Some have suggested that it’s because we’ve managed to suppress a natural desire for a nap."),
            ("E", "However, the new study provides evidence that this is unlikely, and that napping was actually rare in hunter-gatherer societies. The researchers estimated that naps may have occurred on up to 7 percent of winter days and 22 percent of summer days. They noted that their devices were only good at detecting longer naps, so it is possible that some of the study subjects took naps that were short, perhaps 15 minutes or less."),
            ("F", "Another fascinating finding from the study had to do with the circadian rhythms, our daily activity cycles related to sunlight. Instead of going to sleep right at dusk, tribespeople were staying awake an average of between 2.5 and 4.4 hours after sunset. All three tribes had fires going, but the light itself was much lower than you might get from a light bulb. They did, however, have a tendency to wake up anywhere between an hour before and an hour after sunrise."),
            ("G", "Siegel and his co-authors investigated this further by looking into the significance of temperature. They found that it also played a big role, though it was somewhat less important than light in influencing sleep patterns. They wrote that ‘sleep in both the winter and summer usually occurred during the period of cooling and that waking times usually occurred near the height of the daily warming trend.’"),
            ("H", "The tribespeople that were studied are different from people living in modern conditions in a number of respects. Importantly, almost none of them were troubled by sleeplessness. In interviews with the researchers conducted through interpreters, only 1.5 to 2.5 percent of the study subjects said they had severe difficulties sleeping more than once a year. This figure is far lower than the 10 to 30 percent recorded in many industrialized countries today. Siegel suggested that ‘mimicking aspects of the natural environment’ may therefore help treat some sleep disorders."),
            ("I", "The tribespeople are also much healthier. Not a single one is overweight, indicating their overall higher levels of physical fitness. They also tended to have healthier hearts. Thus comes a critical question. If we can’t blame our health problems on our lack of sleep, could it be that the reason we feel so unrested is because of poor health?"),
        ]),
        "groups": [
            {"instr": "Questions 5–13<br>Complete the notes below.<br>Write <b>ONE WORD ONLY</b> from the passage for each answer.", "type": "html",
             "html": "<h4 class=\"center\">New Evidence on Sleep Patterns</h4><p><b>New ideas about napping</b></p><ul>"
                     "<li>scientists have recorded an afternoon drop in [[5]]</li>"
                     "<li>studies of hunter-gatherer societies show that napping was rare and occurred more often during the [[6]]</li>"
                     "<li>the devices may not have detected [[7]] naps</li></ul><p><b>Daily activity cycles</b></p><ul>"
                     "<li>the tribespeople went to sleep several hours after sunset with [[8]]</li>"
                     "<li>there was little light</li>"
                     "<li>tribespeople usually woke up around [[9]]</li>"
                     "<li>scientists found that [[10]] had almost as much influence on sleep patterns as light</li></ul>"
                     "<p><b>Differences between tribespeople and people in industrialised regions</b></p><ul>"
                     "<li>[[11]] is something that very few of the tribespeople suffered from</li>"
                     "<li>the environment of tribespeople may have been more suitable for sleep</li>"
                     "<li>tribespeople had better fitness than industrialised populations and were not [[12]]</li>"
                     "<li>tribespeople also had stronger [[13]]</li></ul>"},
        ],
    }],
    "answers": {"5": "energy", "6": "summer", "7": "short", "8": "fires", "9": "sunrise", "10": "temperature",
                "11": "sleeplessness", "12": "overweight", "13": "hearts"},
    "explain": {
        "5": ex("D: “people’s energy often falls in the mid-afternoon”", "afternoon drop = falls in the mid-afternoon → energy."),
        "6": ex("E: “up to 7 percent of winter days and 22 percent of summer days”", "Ngủ trưa nhiều hơn vào mùa hè → summer."),
        "7": ex("E: “their devices were only good at detecting longer naps … naps that were short”", "→ short."),
        "8": ex("F: “staying awake … after sunset. All three tribes had fires going”", "→ fires."),
        "9": ex("F: “wake up anywhere between an hour before and an hour after sunrise”", "→ sunrise."),
        "10": ex("G: “temperature … also played a big role, though it was somewhat less important than light”", "almost as much influence = somewhat less important → temperature."),
        "11": ex("H: “almost none of them were troubled by sleeplessness”", "→ sleeplessness."),
        "12": ex("I: “Not a single one is overweight, indicating their overall higher levels of physical fitness”", "→ overweight."),
        "13": ex("I: “They also tended to have healthier hearts.”", "stronger hearts = healthier hearts → hearts."),
    },
}

# December Tests tab (book 103): the 9/12 reading list, all already on the site, linked in the list's order
DEC_9 = [("The Sunlight Soap Story", 105, 13, 1), ("Portrait of Bianca Sforza", 105, 24, 1), ("The Rise of Coffee Houses", 105, 25, 1),
         ("The Origins of Cinema", 101, 1, 1), ("Tasmanian Tiger", 105, 27, 1), ("Muscle Loss", 105, 28, 1),
         ("Memory Decoding", 105, 29, 1), ("The Tuatara – past and future", 101, 3, 3)]
DEC_START = 20
DEC_LINKED = [{"n": DEC_START + i, "name": "9/12 – " + nm, "skill": "reading", "book": b, "test": t, "part": p}
              for i, (nm, b, t, p) in enumerate(DEC_9)]
DEC_NATIVE = [{"n": DEC_START + len(DEC_9), "name": "10/12 – Sleep study on hunter-gatherers", "reading": sleep}]
