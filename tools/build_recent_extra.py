"""Write data/recent-extra.js: single-passage Recent Reading tests supplied as screenshots."""
import json

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def page(title, sub, paras):
    out = f"<h3>{title}</h3>\n" + (f'<p class="sub"><i>{sub}</i></p>\n' if sub else "")
    for label, text in paras:
        out += (f"<p><b>{label}</b> {text}</p>\n" if label else f"<p>{text}</p>\n")
    return out.strip()


TFNG = ("<br><b>TRUE</b> if the statement agrees with the information<br><b>FALSE</b> if the statement contradicts "
        "the information<br><b>NOT GIVEN</b> if there is no information on this")

ocean = {
    "passages": [{
        "title": "Listening to the Ocean",
        "text": page("Listening to the Ocean", "The results of some recent research answer some long-standing questions", [
            ("A", "The oceans cover more than 70 per cent of the planet’s surface, yet until quite recently we knew less about their depths than about the surface of the Moon. The Moon has been far more accessible to study because astronomers have long been able to look at its surface, first with the naked eye and then with the telescope, both instruments that focus light. Until the twentieth century, however, no instruments were available for the study of Earth’s oceans: light, which can travel trillions of kilometres through the vast vacuum of space, cannot penetrate very far in seawater."),
            ("B", "It turns out that for penetrating water the best instrument is sound. Curious investigators have long been fascinated by sound and the way it travels in water. As early as 1490, the artist and scientist Leonardo da Vinci observed: ‘If you cause your ship to stop and place the head of a long tube in the water and place the outer extremity to your ear, you will hear ships at a great distance from you.’ It was not until 1826 that two scientists, Colladon and Sturm, accurately measured the speed of sound in water. Using a long tube to listen under water (as da Vinci had suggested), they recorded how fast the sound of a submerged bell travelled across Lake Geneva in Switzerland. What these investigators demonstrated was that water is an excellent medium for sound, transmitting it almost five times faster than its speed in air."),
            ("C", "A number of factors influence how far sound travels under water and how long it lasts, including particles, salinity, temperature and pressure. Particles in seawater can reflect, scatter and absorb certain frequencies of sound, just as certain wavelengths of light may be reflected, scattered and absorbed by specific types of particles in the atmosphere. In 1943, Maurice Ewing and J. L. Worzel conducted an experiment to test the theory that low-frequency waves, which are less vulnerable than higher frequencies to scattering and absorption, should be able to travel great distances, if the sound source is placed correctly. The researchers set off an underwater explosion and learned that it was detected easily by receivers 3,200 kilometres away. In analysing the results of this test, they discovered a kind of ‘sound pipeline’, known as the ‘deep sound channel’. Sound introduced into this channel of water could travel thousands of kilometres with minimal loss of signal."),
            ("D", "The US Navy was quick to appreciate the usefulness of low-frequency sound and the deep sound channel. They developed the Sound Surveillance System (SOSUS), which involved underwater microphones, called hydrophones, that were placed on the ocean bottom and connected by cables to on-shore processing centres. It was Christopher Clark of Cornell University who soon realised that SOSUS could be used to listen to whales. Using a SOSUS receiver in the West Indies, he could hear whales that were 1,770 kilometres away."),
            ("E", "Whales are the biggest of Earth’s creatures, yet these animals are also remarkably elusive. Scientists wishing to observe blue whales must simply wait in their ships for the whales to surface. A few whales have been tracked briefly in this way but not for very great distances, and much about them remains unknown. But by using SOSUS, scientists can track the whales and position them on a map. Moreover, they can track not just one whale at a time, but many creatures simultaneously. They can also learn to distinguish whale calls; researchers have detected changes in the calls of finback whales as the seasons change, and have found that blue whales in different regions of the Pacific Ocean have different calls."),
            ("F", "SOSUS has also proved instrumental in obtaining information crucial to our understanding of climate. The system has enabled researchers to begin making ocean-temperature measurements on a global scale, measurements that are key to understanding the workings of heat transfer between the ocean and the atmosphere. The ocean plays an enormous role in determining air temperature — the heat capacity in only the upper few metres of ocean is thought to be equal to all of the heat in the entire atmosphere. For sound waves travelling horizontally in the ocean, speed is largely a function of temperature. Thus, the travel time of a wave of sound between two points is a sensitive indicator of the average temperature along its path. Transmitting sound in numerous directions through the deep sound channel can give scientists measurements spanning vast areas of the globe. Thousands of sound paths in the ocean can be pieced together into a map of global ocean temperatures, and by repeating measurements along the same paths over time, scientists can track changes in temperature over months or years."),
            ("G", "Researchers are also using other acoustic techniques to monitor climate. Oceanographer Jeff Nystuen, for example, has explored the use of sound to measure rainfall over the ocean. Monitoring changing global rainfall patterns will contribute to understanding major climate change as well as the weather phenomenon known as El Niño. Since 1985, Nystuen has used hydrophones to listen to rain over the ocean, acoustically measuring not only the rainfall rate but also the rainfall type, ranging from drizzle to thunderstorms. By using the sound of rain under water as a ‘natural’ rain gauge, the measurement of rainfall over the oceans will become available to climatologists. In this way, modern society continues to benefit from the investigations of those who, like Leonardo da Vinci, pursued the answers to some basic questions of nature."),
        ]),
        "groups": [
            {"instr": "Questions 1–4<br>Do the following statements agree with the information given in Reading Passage 1?" + TFNG,
             "type": "choice", "choices": ["TRUE", "FALSE", "NOT GIVEN"], "items": [
                {"q": 1, "text": "In the past, it was easier for scientists to study the Moon than the oceans."},
                {"q": 2, "text": "Techniques for investigating the Moon are the same as techniques for researching the ocean."},
                {"q": 3, "text": "Measuring temperature changes in the ocean using sound is more time-consuming than other methods."},
                {"q": 4, "text": "Hydrophones can distinguish different kinds of rain."}]},
            {"instr": "Questions 5–8<br>Reading Passage 1 has seven paragraphs, <b>A–G</b>.<br>Which paragraph contains the following information?<br>Write the correct letter, <b>A–G</b>.<br><b>NB</b> You may use any letter more than once.",
             "type": "match", "letters": "ABCDEFG", "items": [
                {"q": 5, "text": "examples of things that affect the distance sound can travel in water"},
                {"q": 6, "text": "details of the connection between ocean temperatures and climate"},
                {"q": 7, "text": "details of ways in which light and sound are similar"},
                {"q": 8, "text": "a reference to a long-term study of different types of weather"}]},
            {"instr": "Questions 9–13<br>Choose the correct letter, <b>A</b>, <b>B</b>, <b>C</b> or <b>D</b>.", "type": "mcq", "items": [
                {"q": 9, "text": "According to the passage, who conducted research into the rate at which sound travels in water?",
                 "options": ["Leonardo da Vinci", "Colladon and Sturm", "Ewing and Worzel", "Jeff Nystuen"]},
                {"q": 10, "text": "According to the passage, who conducted research into the distances certain types of sound waves travel in water?",
                 "options": ["Leonardo da Vinci", "Colladon and Sturm", "Ewing and Worzel", "Christopher Clark"]},
                {"q": 11, "text": "SOSUS allows whale researchers to",
                 "options": ["follow a number of whales at the same time.", "protect whales as they migrate.", "imitate whale calls of different species.", "change the whales’ direction of travel."]},
                {"q": 12, "text": "Finback whale calls change",
                 "options": ["when scientists track them.", "at different times of year.", "when whales communicate with other species.", "when whales come to the surface."]},
                {"q": 13, "text": "SOSUS allows scientists to",
                 "options": ["make accurate maps of the ocean floor.", "measure water-level changes.", "investigate ocean currents.", "measure variations in temperature."]}]},
        ],
    }],
    "answers": {"1": "TRUE", "2": "FALSE", "3": "NOT GIVEN", "4": "TRUE", "5": "C", "6": "F", "7": "C", "8": "G",
                "9": "B", "10": "C", "11": "A", "12": "B", "13": "D"},
    "explain": {
        "1": {"quote": "Paragraph A: “The Moon has been far more accessible to study because astronomers have long been able to look at its surface …”",
              "vi": "Mặt Trăng dễ nghiên cứu hơn nhiều vì các nhà thiên văn từ lâu đã có thể quan sát bề mặt của nó.",
              "why": "Trước thế kỷ 20 không có công cụ nào để nghiên cứu đại dương, trong khi Mặt Trăng thì quan sát được bằng mắt thường và kính viễn vọng → TRUE.",
              "kw": "easier to study → far more accessible to study"},
        "2": {"quote": "Paragraph A–B: telescopes are “instruments that focus light” but light “cannot penetrate very far in seawater”; “for penetrating water the best instrument is sound.”",
              "vi": "Mặt Trăng được nghiên cứu bằng ánh sáng, còn đại dương phải dùng âm thanh vì ánh sáng không xuyên sâu được vào nước biển.",
              "why": "Hai kỹ thuật khác nhau (ánh sáng và âm thanh), trái với “the same” → FALSE.",
              "kw": "the same techniques ↔ light vs sound"},
        "3": {"quote": "Paragraph F: “by repeating measurements along the same paths over time, scientists can track changes in temperature over months or years.”",
              "vi": "Bài chỉ nói nhà khoa học theo dõi thay đổi nhiệt độ qua nhiều tháng hoặc nhiều năm.",
              "why": "Bài không so sánh thời gian của phương pháp dùng âm thanh với phương pháp khác → NOT GIVEN.",
              "kw": "more time-consuming than other methods → không được so sánh"},
        "4": {"quote": "Paragraph G: “Nystuen has used hydrophones to listen to rain over the ocean, acoustically measuring not only the rainfall rate but also the rainfall type, ranging from drizzle to thunderstorms.”",
              "vi": "Nystuen dùng hydrophone để đo cả lượng mưa lẫn loại mưa, từ mưa phùn đến mưa giông.",
              "why": "Đo được “rainfall type” nghĩa là phân biệt được các loại mưa → TRUE.",
              "kw": "different kinds of rain → rainfall type, from drizzle to thunderstorms"},
        "5": {"quote": "Paragraph C: “A number of factors influence how far sound travels under water and how long it lasts, including particles, salinity, temperature and pressure.”",
              "vi": "Nhiều yếu tố ảnh hưởng đến khoảng cách âm thanh truyền dưới nước: hạt, độ mặn, nhiệt độ và áp suất.",
              "why": "Đây là các ví dụ về yếu tố ảnh hưởng đến quãng đường âm thanh đi được → C.",
              "kw": "things that affect the distance → factors influence how far sound travels"},
        "6": {"quote": "Paragraph F: “measurements that are key to understanding the workings of heat transfer between the ocean and the atmosphere. The ocean plays an enormous role in determining air temperature …”",
              "vi": "Các phép đo này là chìa khóa để hiểu sự trao đổi nhiệt giữa đại dương và khí quyển; đại dương quyết định nhiều đến nhiệt độ không khí.",
              "why": "Đoạn F giải thích mối liên hệ giữa nhiệt độ đại dương và khí hậu → F.",
              "kw": "connection between ocean temperatures and climate → heat transfer between the ocean and the atmosphere"},
        "7": {"quote": "Paragraph C: “Particles in seawater can reflect, scatter and absorb certain frequencies of sound, just as certain wavelengths of light may be reflected, scattered and absorbed …”",
              "vi": "Các hạt trong nước biển có thể phản xạ, tán xạ và hấp thụ âm thanh, giống như ánh sáng bị các hạt trong khí quyển phản xạ, tán xạ và hấp thụ.",
              "why": "“just as” so sánh điểm giống nhau giữa ánh sáng và âm thanh → C (đoạn C dùng hai lần).",
              "kw": "ways in which light and sound are similar → just as certain wavelengths of light"},
        "8": {"quote": "Paragraph G: “Since 1985, Nystuen has used hydrophones to listen to rain over the ocean … ranging from drizzle to thunderstorms.”",
              "vi": "Từ năm 1985, Nystuen dùng hydrophone để nghe mưa trên đại dương, đo các loại mưa từ mưa phùn đến mưa giông.",
              "why": "Nghiên cứu kéo dài từ 1985 (long-term) về các kiểu thời tiết (drizzle, thunderstorms) → G.",
              "kw": "long-term study → since 1985; different types of weather → drizzle to thunderstorms"},
        "9": {"quote": "Paragraph B: “It was not until 1826 that two scientists, Colladon and Sturm, accurately measured the speed of sound in water.”",
              "vi": "Mãi đến năm 1826, Colladon và Sturm mới đo chính xác tốc độ âm thanh trong nước.",
              "why": "Da Vinci chỉ quan sát rằng có thể nghe tàu từ xa; người đo tốc độ là Colladon và Sturm → B.",
              "kw": "the rate at which sound travels → the speed of sound"},
        "10": {"quote": "Paragraph C: “Maurice Ewing and J. L. Worzel conducted an experiment to test the theory that low-frequency waves … should be able to travel great distances.”",
               "vi": "Ewing và Worzel làm thí nghiệm kiểm tra giả thuyết rằng sóng tần số thấp có thể truyền rất xa.",
               "why": "Nghiên cứu về khoảng cách mà một loại sóng âm (tần số thấp) đi được → C.",
               "kw": "certain types of sound waves → low-frequency waves; distances → travel great distances"},
        "11": {"quote": "Paragraph E: “they can track not just one whale at a time, but many creatures simultaneously.”",
               "vi": "Họ có thể theo dõi không chỉ một con cá voi mà nhiều con cùng một lúc.",
               "why": "follow a number of whales at the same time = track many creatures simultaneously → A.",
               "kw": "at the same time → simultaneously"},
        "12": {"quote": "Paragraph E: “researchers have detected changes in the calls of finback whales as the seasons change.”",
               "vi": "Các nhà nghiên cứu phát hiện tiếng kêu của cá voi vây thay đổi theo mùa.",
               "why": "Thay đổi theo mùa = vào những thời điểm khác nhau trong năm → B.",
               "kw": "at different times of year → as the seasons change"},
        "13": {"quote": "Paragraph F: “The system has enabled researchers to begin making ocean-temperature measurements on a global scale … scientists can track changes in temperature over months or years.”",
               "vi": "Hệ thống giúp đo nhiệt độ đại dương trên toàn cầu và theo dõi sự thay đổi nhiệt độ qua nhiều tháng, nhiều năm.",
               "why": "SOSUS giúp đo sự biến đổi nhiệt độ; bài không nói về bản đồ đáy biển, mực nước hay dòng chảy → D.",
               "kw": "measure variations in temperature → track changes in temperature"},
    },
}

fashion = {
    "passages": [{
        "title": "The fashion industry",
        "text": page("The fashion industry", None, [
            ("A", "The fashion industry is a multibillion-dollar global enterprise devoted to the business of making and selling clothes. It encompasses all types of garments, from designer fashions to ordinary everyday clothing. Because data on the industry are typically reported for national economies and expressed in terms of its many separate sectors, total figures for world production of textiles and clothing are difficult to obtain. However, by any measure, the industry accounts for a significant share of world economic output."),
            ("B", "The fashion industry is a product of the modern age. Prior to the mid-19th century, virtually all clothing was handmade for individuals, either as home production or on order from dressmakers and tailors. By the beginning of the 20th century, with the development of new technologies such as the sewing machine, the factory system of production, and the growth of department stores and other retail outlets, clothing had increasingly come to be mass-produced in standard sizes and sold at fixed prices. Although the fashion industry developed first in Europe, today it is highly globalised, with garments often designed in one country, manufactured in another, and sold in a third. For example, an American fashion company might source fabric in China, have the clothes manufactured in Vietnam, finished in Italy, and shipped to a warehouse in the United States for distribution to retail outlets internationally."),
            ("C", "One of the first accomplishments of the Industrial Revolution in the 18th century was the partial automation of the spinning and weaving of wool, cotton, silk and other natural fibres. Today, these processes are highly automated and carried out by computer-controlled, high-speed machinery, and fabrics made from both natural fibres and synthetic fibres (such as nylon, acrylic and polyester) are produced. A growing interest in sustainable fashion (or ‘eco-fashion’) has led to greater use of environmentally friendly fibres, such as hemp. In addition, high-tech synthetic fabrics confer such properties as moisture absorption, stain resistance, retention or dissipation of body heat, and protection against fire, weapons, cold, ultraviolet radiation and other hazards. Fabrics are also produced with a wide range of visual effects through dyeing, weaving, printing and other processes. Together with fashion forecasters, fabric manufacturers work well in advance of the clothing production cycle to create fabrics with colours, textures and other qualities that anticipate consumer demand."),
            ("D", "Historically, very few fashion designers have become famous—brands such as Coco Chanel or Calvin Klein—who have been responsible for prestigious high-fashion collections. These designers are influential in the fashion world, but, contrary to popular belief, they do not dictate new fashions; rather, they endeavour to design clothes that will meet consumer demand. The vast majority of designers work anonymously for manufacturers, as part of design teams, adapting designs into marketable garments for average consumers. They draw inspiration from a wide range of sources, including film and television costumes, street clothing and active sportswear."),
            ("", "The fashion industry’s traditional design methods, such as paper sketches and the draping of fabric on mannequins, have been supplemented or replaced by computer-assisted design techniques. These allow designers to rapidly make changes to a proposed design and instantaneously share the proposed changes with colleagues—whether they are in the next room or on another continent."),
            ("E", "An important stage in garment production is the translation of the clothing design into templates, in a range of sizes, for cutting the cloth. Because the proportions of the human body change with increases or decreases in weight, templates cannot simply be scaled up or down. Template-making was traditionally a highly skilled profession. Today, despite innovations in computer programming, designs in larger sizes are difficult to adjust for every body shape. Whatever the size, the template—whether drawn on paper or programmed as a set of computer instructions—determines how fabric is cut into the pieces that will be joined to make a garment. For all but the most expensive clothing, fabric cutting is accomplished by computer-guided knives or high-intensity lasers that can cut many layers of fabric at once."),
            ("F", "The next stage of production is the assembly process. Some companies use their own production facilities for some or all of the manufacturing process, but the majority rely on separately owned manufacturing firms or contractors to produce garments to their specifications. In the field of women’s clothing, manufacturers typically produce several product lines a year, which they deliver to retailers on predetermined dates. Technological innovation, including the development of computer-guided machinery, has resulted in the automation of some stages of assembly. Nevertheless, the fundamental process of sewing remains labour-intensive. In the late 20th century, China emerged as the world’s largest producer of clothing because of its low labour costs and highly disciplined workforce."),
            ("", "Assembled items then go through various processes collectively known as ‘finishing’. These include the addition of decorative elements, fasteners, brand-name labels and other labels (often legally required) specifying fibre content, laundry instructions and country of manufacture. Finished items are then pressed and packed for shipment."),
            ("G", "For much of the period following World War II, trade in textiles and garments was strictly regulated by purchasing countries, which imposed quotas and tariffs. Since the 1980s, these protectionist measures, which were intended (ultimately without success) to prevent textile and clothing production from moving from high-wage to low-wage countries, have gradually been abandoned."),
        ]),
        "groups": [
            {"instr": "Questions 14–20<br>Reading Passage 2 has seven sections, <b>A–G</b>.<br>Choose the correct heading for each section from the list of headings below.",
             "type": "match", "boxTitle": "List of Headings", "box": [
                ["i", "How new clothing styles are created"], ["ii", "The rise of the fashion industry"],
                ["iii", "Joining the garment pieces together"], ["iv", "Producing materials with a range of features"],
                ["v", "The importance of the fashion industry"], ["vi", "Factors affecting international commerce"],
                ["vii", "The attractions of becoming a fashion model"], ["viii", "Making patterns for people with different figures"]],
             "items": [{"q": 14 + i, "text": f"Section {s}"} for i, s in enumerate("ABCDEFG")]},
            {"instr": "Questions 21–24<br>Complete the summary below.<br>Choose <b>NO MORE THAN TWO WORDS</b> from the passage for each answer.",
             "type": "html",
             "html": "<h4 class=\"center\">The development of a modern fashion industry</h4><p>Up until the middle of the 19th century, people generally wore handmade clothes. After that the situation changed, and by the 20th century many clothes were mass-produced. This development was partly due to inventions like the [[21]]. It was also the result of general changes in manufacturing systems, as well as the spread of shops like [[22]]. The changes also led to the standardisation of sizes and [[23]]. Today, despite the fact that the fashion industry originated in [[24]], it has become a truly international enterprise.</p>"},
            {"instr": "Questions 25–26<br>Choose <b>TWO</b> letters, <b>A–E</b>.", "type": "multi", "qs": [25, 26],
             "text": "Which TWO of the following statements does the writer make about garment assembly?",
             "options": ["The majority of sewing is done by computer-operated machines.", "Highly skilled workers are the most important requirement.",
                         "Most businesses use other companies to manufacture their products.", "Fasteners and labels are attached after the clothes have been made up.",
                         "Manufacturers usually produce one range of women’s clothing annually."]},
        ],
    }],
    "answers": {"14": "v", "15": "ii", "16": "iv", "17": "i", "18": "viii", "19": "iii", "20": "vi",
                "21": "sewing machine|sewing machines", "22": "department stores|department store", "23": "(fixed) prices", "24": "Europe",
                "25": "C", "26": "D"},
    "explain": {
        "14": {"quote": "Section A: “The fashion industry is a multibillion-dollar global enterprise … the industry accounts for a significant share of world economic output.”",
               "vi": "Ngành thời trang là ngành kinh doanh toàn cầu trị giá hàng tỷ đô la, chiếm một phần đáng kể sản lượng kinh tế thế giới.",
               "why": "Đoạn A nhấn mạnh quy mô và tầm quan trọng của ngành → v.", "kw": "importance → multibillion-dollar, significant share of world economic output"},
        "15": {"quote": "Section B: “The fashion industry is a product of the modern age. Prior to the mid-19th century, virtually all clothing was handmade …”",
               "vi": "Ngành thời trang là sản phẩm của thời hiện đại; trước giữa thế kỷ 19 hầu hết quần áo đều được may tay.",
               "why": "Đoạn B kể lại ngành thời trang ra đời và phát triển như thế nào → ii.", "kw": "the rise → product of the modern age, developed first in Europe"},
        "16": {"quote": "Section C: “high-tech synthetic fabrics confer such properties as moisture absorption, stain resistance … Fabrics are also produced with a wide range of visual effects …”",
               "vi": "Vải tổng hợp công nghệ cao có nhiều đặc tính như hút ẩm, chống bẩn, giữ hoặc tản nhiệt; vải còn có nhiều hiệu ứng thị giác.",
               "why": "Đoạn C nói về việc sản xuất vải (materials) với nhiều đặc tính → iv.", "kw": "materials with a range of features → fabrics … properties, wide range of visual effects"},
        "17": {"quote": "Section D: “they do not dictate new fashions; rather, they endeavour to design clothes that will meet consumer demand … They draw inspiration from a wide range of sources …”",
               "vi": "Nhà thiết kế không áp đặt xu hướng mà thiết kế theo nhu cầu người tiêu dùng, lấy cảm hứng từ nhiều nguồn và dùng kỹ thuật thiết kế trên máy tính.",
               "why": "Đoạn D mô tả cách các mẫu quần áo mới được thiết kế → i.", "kw": "how new clothing styles are created → design clothes, draw inspiration, design techniques"},
        "18": {"quote": "Section E: “Because the proportions of the human body change with increases or decreases in weight, templates cannot simply be scaled up or down.”",
               "vi": "Vì tỷ lệ cơ thể thay đổi khi tăng hoặc giảm cân, khuôn mẫu không thể chỉ phóng to hay thu nhỏ.",
               "why": "Đoạn E nói về việc làm khuôn (templates) cho nhiều cỡ và dáng người khác nhau → viii.", "kw": "patterns → templates; different figures → every body shape"},
        "19": {"quote": "Section F: “The next stage of production is the assembly process … the fundamental process of sewing remains labour-intensive.”",
               "vi": "Giai đoạn tiếp theo là lắp ráp, tức là may các mảnh vải lại với nhau.",
               "why": "assembly = nối các mảnh quần áo lại → iii.", "kw": "joining the garment pieces together → the assembly process, sewing"},
        "20": {"quote": "Section G: “trade in textiles and garments was strictly regulated by purchasing countries, which imposed quotas and tariffs … these protectionist measures … have gradually been abandoned.”",
               "vi": "Thương mại hàng dệt may từng bị các nước nhập khẩu kiểm soát chặt bằng hạn ngạch và thuế quan; các biện pháp bảo hộ này dần bị bãi bỏ.",
               "why": "Hạn ngạch, thuế quan là yếu tố ảnh hưởng đến thương mại quốc tế → vi. (vii là đáp án gây nhiễu, bài không nói về người mẫu.)", "kw": "international commerce → trade, quotas and tariffs"},
        "21": {"quote": "Section B: “with the development of new technologies such as the sewing machine …”",
               "vi": "Nhờ sự phát triển của những công nghệ mới như máy may.", "why": "inventions like the … → sewing machine.", "kw": "inventions → new technologies"},
        "22": {"quote": "Section B: “and the growth of department stores and other retail outlets …”",
               "vi": "và sự phát triển của các cửa hàng bách hóa cùng những điểm bán lẻ khác.", "why": "the spread of shops like … → department stores.", "kw": "spread of shops → growth of department stores"},
        "23": {"quote": "Section B: “clothing had increasingly come to be mass-produced in standard sizes and sold at fixed prices.”",
               "vi": "Quần áo ngày càng được sản xuất hàng loạt theo cỡ chuẩn và bán với giá cố định.",
               "why": "standardisation of sizes and … → (fixed) prices.", "kw": "standardisation → standard sizes, fixed prices"},
        "24": {"quote": "Section B: “Although the fashion industry developed first in Europe, today it is highly globalised …”",
               "vi": "Dù ngành thời trang phát triển đầu tiên ở châu Âu, ngày nay nó đã được toàn cầu hóa mạnh mẽ.",
               "why": "originated in … → Europe.", "kw": "originated → developed first; international → globalised"},
        "25": {"quote": "Section F: “the majority rely on separately owned manufacturing firms or contractors to produce garments to their specifications.” / “Assembled items then go through … ‘finishing’. These include the addition of decorative elements, fasteners, brand-name labels …”",
               "vi": "Phần lớn công ty thuê các xưởng hoặc nhà thầu bên ngoài sản xuất; sau khi lắp ráp, quần áo mới được gắn khóa, nhãn mác (khâu hoàn thiện).",
               "why": "C và D đúng. A sai (khâu may vẫn cần nhiều nhân công), B không được nói, E sai (sản xuất several product lines a year).",
               "kw": "use other companies → rely on separately owned firms; after the clothes have been made up → assembled items then … finishing"},
        "26": {"quote": "Section F: “the majority rely on separately owned manufacturing firms or contractors to produce garments to their specifications.” / “Assembled items then go through … ‘finishing’. These include the addition of decorative elements, fasteners, brand-name labels …”",
               "vi": "Phần lớn công ty thuê các xưởng hoặc nhà thầu bên ngoài sản xuất; sau khi lắp ráp, quần áo mới được gắn khóa, nhãn mác (khâu hoàn thiện).",
               "why": "C và D đúng. A sai (khâu may vẫn cần nhiều nhân công), B không được nói, E sai (sản xuất several product lines a year).",
               "kw": "use other companies → rely on separately owned firms; after the clothes have been made up → assembled items then … finishing"},
    },
}

js = ("/* Recent Reading tests supplied as single passages (screenshots); named by date.\n"
      "   addReading(book, n, reading, name): name replaces \"Test n\" on the site. */\n"
      f"IELTS.addReading(101, 16, {json.dumps(ocean, ensure_ascii=False, indent=1)}, \"5/12\");\n"
      f"IELTS.addReading(101, 17, {json.dumps(fashion, ensure_ascii=False, indent=1)}, \"8/12\");\n")
open(ROOT + r"\data\recent-extra.js", "w", encoding="utf-8", newline="\n").write(js)
print("ok", len(js))
