"""Write data/recent-extra.js: the "Focus" book (Recent Tests > Focus) of single passages supplied as screenshots."""
import json
import sys

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duck_reading_more as duck_more
import duck_reading_docs as duck_docs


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
                "21": "sewing machine|sewing machines", "22": "department stores|department store|retail outlets", "23": "(fixed) prices", "24": "Europe",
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

YNG = ("<br><b>YES</b> if the statement agrees with the claims of the writer<br><b>NO</b> if the statement contradicts "
       "the claims of the writer<br><b>NOT GIVEN</b> if it is impossible to say what the writer thinks about this")

museums = {
    "passages": [{
        "title": "Rebranding Art Museums",
        "text": page("Rebranding Art Museums", "A study of the reopened National Gallery of Victoria", [
            ("", "As anyone with even a passing interest in cultural institutions will know, art museums are adapting to keep up with changes in society. Do any of these newly developed spaces indicate a fundamental shift in the ways we engage with art at the beginning of the twenty-first century? The answer is a qualified Yes—and also, it must be said, No. A clear sense of this can be gained by considering the 2003 redevelopment of the National Gallery of Victoria (NGV) in Melbourne, Australia’s second-largest city, in the light of the aspirations embodied in the original building that served as its template."),
            ("", "The first building was considered a thoroughly modern museum when it opened to the public in 1968. We should not forget that it was not all bad; there were certainly innovative aspects that one must credit to the vision and insight of the architect, Roy Grounds. For one thing, the 1968 building signaled a strong sense of engagement both in its design and layout."),
            ("", "It was set apart from traditional notions of art museums, and over the years, this idea has been questioned and superseded by the growing impetus towards an alternative model of the museum—one that engages the public in more open-ended ways. The layout of its galleries was designed to facilitate the rapid and efficient circulation of visitors. It also contained a series of greatly expanded temporary exhibition galleries and a vast Great Hall, which represented an unprecedented emphasis on the ancillary roles of corporate functions and public performances in the contemporary museum."),
            ("", "This last feature might have seemed excessive to some, yet how wise it has proven over the years as museums have come to place increasing emphasis on corporate sponsorship and the need to generate additional funds via room hire. Furthermore, the Great Hall has, for forty years, provided an area for children to roam at large before being escorted through the much less spatially accommodating galleries themselves. As an unintimidating introduction to the lifelong rigors of visiting art museums, its impact on attendance cannot be overestimated."),
            ("", "At the same time, other aspects of the 1968 NGV have not withstood the test of time so well. Foremost among these are the huge expanse of the exterior’s windowless wall and the surrounding moat, which creates a rather unwelcoming expression of the institution."),
            ("", "With these considerations in mind, Mario Bellini’s redeveloped NGV opened in 2003, and his design reflects what the new, improved, twenty-first-century global museum feels it should be emphasizing to its visitors. Here, the institution’s energies are focused not so much on the technical subtleties of how to design the galleries themselves, but rather on presenting to the public a spectacular image of the museum itself as a welcoming yet efficient facilitator of social interaction, popular entertainment, and public knowledge."),
            ("", "All of this is certainly impressive, but where has the art gone? We are not allowed to see the exhibitions until we have completed the necessary inductions. We are greeted by a hugely expanded cloakroom, screening off our vision to the right, followed by a large visitor information office leading to the ticket booths. Above us is the café, and to our left, we cannot escape the NGV shop, set alongside the exit."),
            ("", "And what of the redesigned galleries themselves? In fact, they represent a wonderfully elegant reframing of the permanent collections in ways that should offer first-time visitors and seasoned members alike many new avenues for engagement in the years to come. But herein lies the conundrum posed by the NGV renovation and by the global sweep of new museum projects more generally. The mainstay elements of a permanent collection can become all too easily lost in the increased prominence that these rebranding exercises tend to place on the more glamorously spectacular aspects of the institution itself."),
            ("", "At its most extreme, this results in the construction of new buildings that supplant the artworks inside them, becoming the major attractions themselves."),
            ("", "These challenges are most keenly felt in the area of the temporary exhibition. Entrance to the NGV permanent collection is now free, so the NGV needs something to keep the paying public coming back. The answer lies in the international ‘blockbuster’ exhibition."),
            ("", "For example, The Impressionists netted a total of 380,000 visitors, making it one of the most popular exhibitions in Australian history. There has also been, it needs to be said, a commendable attempt to leaven the international masterpieces with selected highlights from the permanent collection. Overall, though, the prevalence of these ‘rental’ blockbusters cannot help but introduce a certain ‘off-the-rack’ feeling to the institution’s exhibition program."),
            ("", "More importantly, they narrow the options for other worthy but less glamorous projects, and they take energy away from the curators’ potential to do further work on and around the permanent collection itself."),
            ("", "Yet the show must go on, and shows can’t exist without the public. Even the most adroit organization, as the NGV assuredly is, needs to be able to juggle numerous, often conflicting priorities: the need to advance scholarship versus the imperative of access; the need to introduce audiences to new areas versus the necessity of luring them in with instant brand recognition."),
            ("", "Nobody said it was going to be easy, and the effect of too much innovation in museums can be disastrous."),
        ]),
        "groups": [
            {"instr": "Questions 27–30<br>Choose the correct letter, <b>A</b>, <b>B</b>, <b>C</b> or <b>D</b>.", "type": "mcq", "items": [
                {"q": 27, "text": "What is the writer doing in paragraph 1?",
                 "options": ["comparing the old NGV with the new NGV", "describing the role of art museums in Australian culture",
                             "considering the influence of gallery design on art appreciation", "suggesting there has been little recent change in gallery design"]},
                {"q": 28, "text": "The writer criticises the old NGV because",
                 "options": ["the permanent collection was poorly displayed.", "the building tended to make art seem remote.",
                             "Asian and Pacific art was neglected.", "the foyer resembled a shop."]},
                {"q": 29, "text": "What does the writer notice about the new NGV?",
                 "options": ["He thinks the ticket booths are well positioned.", "He is upset that he is made to move so quickly.",
                             "He is frustrated because the art is obscured by the entrance.", "He thinks the redevelopment fails to keep up with international trends."]},
                {"q": 30, "text": "The writer argues that rental ‘blockbuster’ exhibitions",
                 "options": ["should be cheaper.", "are a financial necessity.", "should be increased in number.", "allow the museum to present an original programme."]}]},
            {"instr": "Questions 31–35<br>Do the following statements agree with the claims of the writer in Reading Passage 3?" + YNG,
             "type": "choice", "choices": ["YES", "NO", "NOT GIVEN"], "items": [
                {"q": 31, "text": "Roy Grounds’s design failed to recognise the importance of functions and performances in museums."},
                {"q": 32, "text": "Mario Bellini’s new NGV rejects international museum design trends."},
                {"q": 33, "text": "Mario Bellini’s work on subsequent museum projects has been less successful than that on the NGV."},
                {"q": 34, "text": "The NGV monitors the number of first-time visitors to permanent collections."},
                {"q": 35, "text": "Too much change may have negative impacts on museums."}]},
            {"instr": "Questions 36–40<br>Complete each sentence with the correct ending, <b>A–G</b>, below.", "type": "match",
             "boxTitle": "List of Endings", "box": [
                ["A", "the museum programme will lose its individuality."], ["B", "the museum will lose credibility."],
                ["C", "the art loses its importance."], ["D", "it will have to balance opposing demands."],
                ["E", "this will encourage museum visitors in the future."], ["F", "it will have the capability of increasing revenue."],
                ["G", "the architect’s reputation might suffer."]],
             "items": [{"q": 36, "text": "If a large space is available in the museum,"},
                       {"q": 37, "text": "If children are allowed to move freely in parts of the gallery,"},
                       {"q": 38, "text": "If too much emphasis is placed on the museum building itself,"},
                       {"q": 39, "text": "If there is an over-reliance on blockbuster exhibitions,"},
                       {"q": 40, "text": "If the NGV wants to continue to be successful,"}]},
        ],
    }],
    "answers": {"27": "A", "28": "B", "29": "C", "30": "B", "31": "NO", "32": "NO", "33": "NOT GIVEN", "34": "NOT GIVEN",
                "35": "YES", "36": "F", "37": "E", "38": "C", "39": "A", "40": "D"},
    "explain": {
        "27": {"quote": "Paragraph 1: “considering the 2003 redevelopment of the National Gallery of Victoria … in the light of the aspirations embodied in the original building that served as its template.”",
               "vi": "Xem xét bản cải tạo NGV năm 2003 dưới góc nhìn của những mục tiêu mà tòa nhà gốc đã đặt ra.",
               "why": "Tác giả đặt NGV mới cạnh NGV cũ để đối chiếu → A.", "kw": "comparing the old NGV with the new NGV → 2003 redevelopment … in the light of … the original building"},
        "28": {"quote": "Paragraph 5: “the huge expanse of the exterior’s windowless wall and the surrounding moat, which creates a rather unwelcoming expression of the institution.”",
               "vi": "Bức tường dài không cửa sổ và con hào bao quanh khiến bảo tàng trông khá lạnh lùng, không chào đón.",
               "why": "Tòa nhà “unwelcoming” làm nghệ thuật trở nên xa cách với công chúng → B. Bài không nói về cách trưng bày, nghệ thuật châu Á hay sảnh giống cửa hàng (D là chuyện của NGV mới).",
               "kw": "make art seem remote → unwelcoming expression of the institution"},
        "29": {"quote": "Paragraph 7: “where has the art gone? We are not allowed to see the exhibitions until we have completed the necessary inductions. We are greeted by a hugely expanded cloakroom, screening off our vision …”",
               "vi": "Nghệ thuật đâu rồi? Phải qua phòng gửi đồ, quầy thông tin, quầy vé, quán cafe và cửa hàng mới thấy được triển lãm.",
               "why": "Khu lối vào che khuất tác phẩm nghệ thuật khiến tác giả bực bội → C.", "kw": "the art is obscured by the entrance → screening off our vision, where has the art gone?"},
        "30": {"quote": "Paragraph 10: “Entrance to the NGV permanent collection is now free, so the NGV needs something to keep the paying public coming back. The answer lies in the international ‘blockbuster’ exhibition.”",
               "vi": "Vào xem bộ sưu tập thường trực nay miễn phí, nên NGV cần thứ gì đó để khách trả tiền quay lại: triển lãm “bom tấn”.",
               "why": "Triển lãm bom tấn là cách để có doanh thu → cần thiết về tài chính → B. D sai vì chúng mang lại cảm giác “off-the-rack” (thiếu bản sắc).",
               "kw": "financial necessity → keep the paying public coming back"},
        "31": {"quote": "Paragraph 3: “a vast Great Hall, which represented an unprecedented emphasis on the ancillary roles of corporate functions and public performances in the contemporary museum.”",
               "vi": "Đại sảnh thể hiện sự chú trọng chưa từng có vào vai trò của các sự kiện doanh nghiệp và biểu diễn công cộng.",
               "why": "Roy Grounds rất coi trọng các chức năng này, trái với “failed to recognise” → NO.", "kw": "functions and performances → corporate functions and public performances"},
        "32": {"quote": "Paragraph 6: “his design reflects what the new, improved, twenty-first-century global museum feels it should be emphasizing to its visitors.”",
               "vi": "Thiết kế của Bellini phản ánh những gì bảo tàng toàn cầu thế kỷ 21 muốn nhấn mạnh.",
               "why": "Phản ánh xu hướng quốc tế, không phải từ chối → NO.", "kw": "rejects international trends ↔ reflects … global museum"},
        "33": {"quote": "Bài chỉ nói về NGV của Bellini (2003).",
               "vi": "Bài không nhắc đến các dự án bảo tàng khác của Mario Bellini.",
               "why": "Không có thông tin để so sánh → NOT GIVEN.", "kw": "subsequent museum projects → không được đề cập"},
        "34": {"quote": "Paragraph 8: “should offer first-time visitors and seasoned members alike many new avenues for engagement”",
               "vi": "Có nhắc đến khách đến lần đầu, nhưng không nói NGV theo dõi hay đếm số lượng khách này.",
               "why": "“first-time visitors” chỉ là từ khóa bẫy → NOT GIVEN.", "kw": "monitors the number → không có thông tin"},
        "35": {"quote": "Last paragraph: “the effect of too much innovation in museums can be disastrous.”",
               "vi": "Đổi mới quá nhiều có thể gây hậu quả thảm khốc cho bảo tàng.",
               "why": "too much change = too much innovation; negative impacts = disastrous → YES.", "kw": "negative impacts → disastrous"},
        "36": {"quote": "Paragraph 4: “museums have come to place increasing emphasis on corporate sponsorship and the need to generate additional funds via room hire.”",
               "vi": "Không gian lớn (Great Hall) giúp bảo tàng kiếm thêm tiền nhờ cho thuê phòng.",
               "why": "large space → generate additional funds → F.", "kw": "increasing revenue → generate additional funds via room hire"},
        "37": {"quote": "Paragraph 4: “provided an area for children to roam at large … As an unintimidating introduction to the lifelong rigors of visiting art museums, its impact on attendance cannot be overestimated.”",
               "vi": "Khu vực cho trẻ em chạy nhảy tự do là bước làm quen nhẹ nhàng, giúp các em gắn bó với việc đi bảo tàng suốt đời.",
               "why": "Trẻ em được tự do → sau này sẽ tiếp tục đến bảo tàng → E.", "kw": "move freely → roam at large; encourage visitors in the future → lifelong, impact on attendance"},
        "38": {"quote": "Paragraph 9: “this results in the construction of new buildings that supplant the artworks inside them, becoming the major attractions themselves.”",
               "vi": "Tòa nhà mới lấn át các tác phẩm bên trong và trở thành điểm thu hút chính.",
               "why": "Quá chú trọng vào tòa nhà → nghệ thuật mất đi tầm quan trọng → C.", "kw": "emphasis on the building itself → buildings that supplant the artworks"},
        "39": {"quote": "Paragraph 11: “the prevalence of these ‘rental’ blockbusters cannot help but introduce a certain ‘off-the-rack’ feeling to the institution’s exhibition program.”",
               "vi": "Quá nhiều triển lãm bom tấn thuê về khiến chương trình triển lãm có cảm giác “hàng may sẵn”, thiếu bản sắc.",
               "why": "off-the-rack = mất đi nét riêng → A.", "kw": "lose its individuality → ‘off-the-rack’ feeling"},
        "40": {"quote": "Paragraph 13: “Even the most adroit organization, as the NGV assuredly is, needs to be able to juggle numerous, often conflicting priorities”",
               "vi": "Ngay cả tổ chức khéo léo như NGV cũng phải xoay xở giữa nhiều ưu tiên thường mâu thuẫn nhau.",
               "why": "juggle conflicting priorities = balance opposing demands → D.", "kw": "balance opposing demands → juggle … conflicting priorities"},
    },
}

gardens = {
    "passages": [{
        "title": "Preserving the Gardens of the Past",
        "text": page("Preserving the Gardens of the Past", "Very old, or ‘heritage’ gardens are an important part of conservation work in New Zealand", [
            ("", "If the challenges of preserving heritage buildings seem enormous, the tasks faced by those trying to manage heritage gardens are even more demanding, because gardeners are dealing with living things. And what defines a ‘heritage’ garden anyway, given the fact that the one thing that is reliable about gardens is that they are constantly changing? The definition is far-ranging, from the historical significance of the site, to a fine example of a domestic garden or an exceptional plant collection. A site that is associated with the nation’s cultural heritage also falls within the definition."),
            ("", "The early European settlers in New Zealand were often dismissive of the native plant species of their adopted country, preferring to plant species they were already familiar with. Consequently, heritage gardens in New Zealand do not generally reflect the country’s native flora. One of those charged with preserving these gardens is Susan Clunie of the New Zealand Historic Places Trust. Clunie is familiar with the intellectual and physical requirements of maintaining heritage gardens on a variety of sites. For her, the role of heritage gardens is clearly defined: it is ‘… inherently educational, in the broadest sense of raising awareness about heritage and the way it can be experienced. They contain elements that anyone can aspire to replicate, even if it’s only a bed of flowers. This makes them one of the more accessible forms of heritage.’ Some experts see the process of heritage gardening as one of constant evolution that should face few restrictions imposed by planning. Clunie, however, is adamant that there is no room for random planting in a true heritage garden. ‘Heritage gardens require a robust conservation planning process, that has at its heart comprehensive research,’ she says."),
            ("", "So what about specific heritage gardens in New Zealand? The garden at the Pompallier Mission is one of the oldest in the country. It was established in the early 20th century using plants that were typical of that era. As part of the garden’s restoration programme Clunie re-used the plants that were already on site, adding to them with plants her team had identified from photographs that still survive of the early house and garden. When particular varieties and plants from the original garden were no longer available, she made sensitive and educated decisions about what substitute would be appropriate, based on the plants known to be in common use in that period."),
            ("", "Greg Rine is responsible for the ongoing maintenance and development of the garden originally established by Bernie Hollard, an enthusiastic plant collector. Rine has recently put up signs for the first time, written in an old-fashioned style, so that it seems as if Bernie Hollard himself is actually speaking as visitors go around his garden. That said, Rine recognises that they have done some things at the garden, such as constructing the playground, that seem to contradict heritage principles, but it was necessary to attract visitors."),
            ("", "Paul Wynen is curator of the Eastwoodhill Arboretum, which contains the largest collection of Northern-Hemisphere trees south of the equator. The garden was started in 1910 by Douglas Cook, and includes many endangered species. As Cook watched what was unfolding in Europe, he saw his collection as a sanctuary for species that could otherwise be destroyed during two world wars. ‘We’re in the process of completing a 100-year plan for managing the arboretum,’ explains Wynen. One problem is that Cook wasn’t very organised, and many of the trees are too close together. To deal with this issue of overcrowding, Wynen has the task of trying to preserve the past collection while redesigning it in a more efficient way. Managing a plant collection of this nature is a sensitive matter because decisions will have consequences for hundreds of years to come. It may be that in future the arboretum’s most precious asset is not the living plants themselves. With worldwide threats to biodiversity, climate change and deforestation, it is the massive collection of seeds that can most easily be transported to affected parts of the globe."),
            ("", "Susie Fitzgerald, volunteer heritage gardener, has a different reference point for the ongoing development of the heritage gardens around the house of Katherine Mansfield, a famous writer. Mansfield only lived in the house for the first five years of her life; there is some information available relating to the property from the late 1880s, but almost no details about the garden. As a result, the board of trustees decided that they would create a late-Victorian style of garden, and are doing that by incorporating a lot of the flowers and plants that Mansfield wrote about in her books. So the garden reflects its literary heritage in a horticultural way. One big challenge is finding appropriate flowers, because so many have been cross-bred over time. For instance, the colour of petunias and other species these days is often not appropriate for what was available then."),
            ("", "In contrast, the relatively new South Seas Garden, showcasing ‘southern plants’, is all about expanding people’s horizons. It features a collection of plants from neighbouring islands, including tiny dots on the map such as the Chathams and Kermadecs, and underlines New Zealand’s wider geographical and horticultural heritage as a South Pacific nation."),
        ]),
        "groups": [
            {"instr": "Questions 1–4<br>Do the following statements agree with the information given in Reading Passage 1?" + TFNG,
             "type": "choice", "choices": ["TRUE", "FALSE", "NOT GIVEN"], "items": [
                {"q": 1, "text": "Preserving heritage buildings is easier than preserving heritage gardens."},
                {"q": 2, "text": "Heritage gardens in New Zealand contain fewer European plants than native plants."},
                {"q": 3, "text": "Susan Clunie has written a book about the role of heritage gardens."},
                {"q": 4, "text": "Clunie says that heritage gardens are easier for ordinary people to understand than some other types of heritage."}]},
            {"instr": "Questions 5–13<br>Complete the notes below.<br>Choose <b>ONE WORD ONLY</b> from the passage for each answer.", "type": "html",
             "html": ("<h4 class=\"center\">Heritage Gardens in New Zealand</h4>"
                      "<p><b>Pompallier Mission – the restoration programme</b></p><ul><li>existing plants were re-used when possible</li>"
                      "<li>gardeners used [[5]] to discover what other plants had been in the garden</li>"
                      "<li>when original plant species could not be found, a [[6]] was used</li></ul>"
                      "<p><b>Bernie Hollard’s Garden</b></p><ul><li>new [[7]] are intended to create a historical atmosphere</li>"
                      "<li>some compromises were necessary, which included the addition of a [[8]]</li></ul>"
                      "<p><b>Eastwoodhill Arboretum</b></p><ul><li>it was developed to protect species threatened by [[9]] in Europe</li>"
                      "<li>the garden is being redesigned to solve the problem of [[10]]</li>"
                      "<li>in future, the variety of [[11]] may be more valuable than the living trees</li></ul>"
                      "<p><b>Katherine Mansfield’s Garden</b></p><ul><li>gardeners used Mansfield’s [[12]] to decide which species to plant</li></ul>"
                      "<p><b>South Seas Garden</b></p><ul><li>species from [[13]] around New Zealand reflect the region</li></ul>")},
        ],
    }],
    "answers": {"1": "TRUE", "2": "FALSE", "3": "NOT GIVEN", "4": "TRUE", "5": "photographs", "6": "substitute", "7": "signs",
                "8": "playground", "9": "wars", "10": "overcrowding", "11": "seeds", "12": "books", "13": "islands"},
    "explain": {
        "1": {"quote": "Paragraph 1: “If the challenges of preserving heritage buildings seem enormous, the tasks faced by those trying to manage heritage gardens are even more demanding, because gardeners are dealing with living things.”",
              "vi": "Nếu bảo tồn công trình di sản đã khó, thì quản lý vườn di sản còn khó hơn vì người làm vườn phải xử lý những thứ còn sống.",
              "why": "Vườn khó hơn → bảo tồn công trình dễ hơn bảo tồn vườn → TRUE.", "kw": "easier ↔ even more demanding"},
        "2": {"quote": "Paragraph 2: “The early European settlers … preferring to plant species they were already familiar with. Consequently, heritage gardens in New Zealand do not generally reflect the country’s native flora.”",
              "vi": "Người định cư châu Âu thích trồng loài cây quen thuộc, nên vườn di sản ở New Zealand thường không phản ánh hệ thực vật bản địa.",
              "why": "Vườn chủ yếu là cây châu Âu, ít cây bản địa — ngược với câu hỏi → FALSE.", "kw": "fewer European plants than native ↔ do not reflect native flora"},
        "3": {"quote": "Paragraph 2: “For her, the role of heritage gardens is clearly defined …”",
              "vi": "Bài có nêu quan điểm của Clunie về vai trò của vườn di sản nhưng không nói bà viết sách.",
              "why": "Không có thông tin về việc Clunie viết sách → NOT GIVEN.", "kw": "written a book → không được đề cập"},
        "4": {"quote": "Paragraph 2: “They contain elements that anyone can aspire to replicate … This makes them one of the more accessible forms of heritage.”",
              "vi": "Vườn có những yếu tố mà ai cũng có thể làm theo, nên đây là một trong những loại di sản dễ tiếp cận hơn.",
              "why": "more accessible = dễ hiểu, dễ tiếp cận với người bình thường (anyone) → TRUE.", "kw": "easier for ordinary people → anyone, more accessible forms of heritage"},
        "5": {"quote": "Paragraph 3: “adding to them with plants her team had identified from photographs that still survive of the early house and garden.”",
              "vi": "Bổ sung những cây mà nhóm của bà xác định được từ các bức ảnh cũ còn lại của ngôi nhà và khu vườn.",
              "why": "Nhóm dùng ảnh để tìm ra những cây từng có trong vườn → photographs.", "kw": "discover → identified from photographs"},
        "6": {"quote": "Paragraph 3: “When particular varieties … were no longer available, she made sensitive and educated decisions about what substitute would be appropriate”",
              "vi": "Khi không còn tìm được giống cây gốc, bà chọn cây thay thế phù hợp.",
              "why": "could not be found = no longer available → dùng cây thay thế → substitute.", "kw": "could not be found → no longer available"},
        "7": {"quote": "Paragraph 4: “Rine has recently put up signs for the first time, written in an old-fashioned style, so that it seems as if Bernie Hollard himself is actually speaking”",
              "vi": "Rine vừa dựng biển chỉ dẫn viết theo lối xưa, như thể chính Bernie Hollard đang nói chuyện với khách.",
              "why": "Biển mới tạo cảm giác lịch sử → signs.", "kw": "historical atmosphere → old-fashioned style"},
        "8": {"quote": "Paragraph 4: “they have done some things at the garden, such as constructing the playground, that seem to contradict heritage principles, but it was necessary to attract visitors.”",
              "vi": "Họ đã làm một số việc trái với nguyên tắc di sản, như xây sân chơi, nhưng cần thiết để thu hút khách.",
              "why": "Thỏa hiệp = xây thêm sân chơi → playground.", "kw": "compromises → contradict heritage principles, but … necessary"},
        "9": {"quote": "Paragraph 5: “he saw his collection as a sanctuary for species that could otherwise be destroyed during two world wars.”",
              "vi": "Ông xem bộ sưu tập là nơi trú ẩn cho các loài có thể bị hủy diệt trong hai cuộc thế chiến.",
              "why": "threatened by … in Europe → (world) wars. Chỉ được một từ: wars.", "kw": "threatened → could otherwise be destroyed"},
        "10": {"quote": "Paragraph 5: “many of the trees are too close together. To deal with this issue of overcrowding, Wynen has the task of … redesigning it in a more efficient way.”",
               "vi": "Nhiều cây trồng quá sát nhau; để giải quyết tình trạng quá dày này, Wynen thiết kế lại vườn.",
               "why": "redesigned to solve the problem → issue of overcrowding.", "kw": "problem → issue; redesigned → redesigning"},
        "11": {"quote": "Paragraph 5: “It may be that in future the arboretum’s most precious asset is not the living plants themselves … it is the massive collection of seeds”",
               "vi": "Trong tương lai, tài sản quý nhất của vườn có thể không phải là cây sống mà là bộ sưu tập hạt giống khổng lồ.",
               "why": "more valuable than the living trees → most precious asset … seeds.", "kw": "more valuable → most precious asset"},
        "12": {"quote": "Paragraph 6: “incorporating a lot of the flowers and plants that Mansfield wrote about in her books.”",
               "vi": "Trồng nhiều loài hoa và cây mà Mansfield đã viết trong các cuốn sách của bà.",
               "why": "Dùng sách của Mansfield để chọn loài cây → books.", "kw": "decide which species to plant → incorporating flowers and plants … wrote about"},
        "13": {"quote": "Last paragraph: “It features a collection of plants from neighbouring islands … New Zealand’s wider geographical and horticultural heritage as a South Pacific nation.”",
               "vi": "Vườn có bộ sưu tập cây từ các đảo lân cận, cho thấy di sản rộng hơn của New Zealand như một quốc gia Nam Thái Bình Dương.",
               "why": "species from … around New Zealand → neighbouring islands.", "kw": "around New Zealand → neighbouring; reflect the region → South Pacific nation"},
    },
}

# Listening sections from the "Focus" list, in the list's order: (book, test, part)
LINKED = [(207, 5, 1), (209, 9, 1), (209, 5, 1), (208, 4, 1), (207, 10, 1), (206, 3, 1), (209, 9, 2), (209, 6, 2),
          (209, 5, 2), (209, 2, 2), (202, 10, 3), (207, 4, 3), (205, 5, 4), (209, 9, 4), (209, 8, 4)]
linked = [{"n": 5 + i, "book": b, "test": t, "part": p} for i, (b, t, p) in enumerate(LINKED)]

# Duck Circle list (screenshots), in the list's order. Sections already on the site are linked to the original
# part; the rest are recreated exam-recall recordings from tutorlistening.com (audio in assets/audio/duck/),
# with answer keys checked against a transcript of each recording.
# Not found anywhere: Surveys and reform in hospital, Wedding travel booking, The history of purses,
# Elephants conservation (Part 3).
FORM1 = "Questions 1–10<br>Complete the {kind} below.<br>Write <b>{limit}</b> for each answer."


def lpart(title, audio, groups):
    return {"title": title, "audio": "assets/audio/duck/" + audio, "groups": groups}


def notes(q_range, kind, limit, html):
    return {"type": "html", "instr": FORM1.replace("1–10", q_range).format(kind=kind, limit=limit), "html": html}


bicycle = lpart("Bicycle Rental Form", "bicycle-rental.mp3", [notes("1–10", "form", "NO MORE THAN TWO WORDS AND/OR A NUMBER",
    "<h4 class=\"center\">Bicycle Rental Form</h4>"
    "<p>Type of bicycle: [[1]]</p><p>Special price: £[[2]] (and £40 as a [[3]])</p>"
    "<p><b>What the special price includes:</b></p><ul><li>insurance against [[4]]</li><li>a good lock</li><li>a city map</li><li>two [[5]], head and tail</li></ul>"
    "<p><b>Not included in the price:</b></p><ul><li>[[6]]</li></ul>"
    "<p>Rent a [[7]] at £3</p><p>The shop has a [[8]] for repeat customers</p>"
    "<p>Tomorrow, the shop closes at [[9]]</p><p>Address: 28 [[10]]</p>")])
bicycle_ans = {"1": "classic", "2": "52", "3": "deposit", "4": "damage", "5": "lights", "6": "helmet", "7": "repair kit",
               "8": "reduction", "9": "6:15|6.15|6.15 pm|6:15 pm", "10": "Cliffton Street|Cliffton"}

incident = lpart("Incident Report", "incident-report.mp3", [notes("1–10", "notes", "ONE WORD AND/OR A NUMBER",
    "<h4 class=\"center\">Incident Report</h4><p><i>Example</i> — Name: Anna Lumley</p>"
    "<p>Telephone: [[1]]</p><p>Date of arrival: [[2]]</p><p>Address: 235 [[3]] Road, East Sea</p>"
    "<p>The total value of insurance: $[[4]]</p>"
    "<p><b>Missing items:</b></p><ul><li>lamps and chairs (not expensive)</li><li>furniture and [[5]]</li>"
    "<li>a rocking horse, some [[6]] and fruit bowls</li></ul>"
    "<p><b>Items ordered:</b></p><ul><li>a clock</li><li>a [[7]]</li></ul>"
    "<p><b>Damaged items:</b></p><ul><li>the [[8]] needs to be replaced</li>"
    "<li>a [[9]] of one of the dining chairs is split</li><li>four [[10]] were broken</li></ul>")])
incident_ans = {"1": "077876345", "2": "27 February|27th February|27 Feb|27th Feb|February 27|February 27th",
                "3": "Akendale", "4": "3,450|3450", "5": "books", "6": "paintings", "7": "mirror", "8": "desk",
                "9": "leg", "10": "plates"}

driver = lpart("Driver Support", "driver-support.mp3", [notes("1–10", "notes", "ONE WORD AND/OR A NUMBER",
    "<h4 class=\"center\">Driver Support</h4><p><b>Personal information</b></p>"
    "<p>Name: John Blake</p><p>Address: 116 [[1]] Road, Salisbury</p><p>Postcode: [[2]]</p>"
    "<p><b>Details of the car</b></p><p>Make and model: Honda Accord</p><p>Registration number: [[3]]</p><p>Current colour: [[4]]</p>"
    "<p><b>Details of the incident</b></p><p>One problem: short of [[5]]</p>"
    "<p>Current location: stuck in the [[6]] close to a [[7]]</p>"
    "<p>Another problem (his mother): suffering from a [[8]] problem</p>"
    "<p><b>Responses</b></p><p>Length of time for mechanics to come: [[9]]</p><p>Find a [[10]] place to look after his mother</p>")])
driver_ans = {"1": "Charlecote", "2": "SE13AL|SE1 3AL", "3": "S232TAT|S23 2TAT", "4": "green", "5": "oil", "6": "mud",
              "7": "bridge", "8": "back", "9": "40 minutes|forty minutes", "10": "warm"}

foxton = lpart("Holiday Accommodation Foxton Bay", "foxton-bay.mp3", [notes("1–10", "notes", "ONE WORD AND/OR A NUMBER",
    "<h4 class=\"center\">Holiday Accommodation Foxton Bay</h4><p>Near a beach, which is beautiful and [[1]]</p>"
    "<p><b>Amenities:</b></p><ul><li>a swimming pool, which can be [[2]] so swimmers feel comfortable</li><li>tennis courts</li><li>[[3]] hire services</li></ul>"
    "<p><b>Accommodation:</b> self-catering cottages with</p><ul><li>two bedrooms</li><li>a kitchen with facilities such as a [[4]]</li>"
    "<li>a living room with TV and a collection of family [[5]]</li><li>a welcome pack, which includes [[6]], tea and other beverages</li></ul>"
    "<p><b>Other information:</b></p><ul><li>takes [[7]] minutes to drive to the nearest town</li><li>a [[8]] is a five-minute drive from the holiday park</li>"
    "<li>the nearest town has good restaurants by the harbour, amusement parks and a [[9]]</li></ul>"
    "<p><b>Cost</b> for the week beginning 22 August: £[[10]]</p>")])
foxton_ans = {"1": "safe", "2": "heated", "3": "bicycle", "4": "microwave", "5": "games", "6": "milk", "7": "40|forty",
              "8": "supermarket", "9": "cinema", "10": "915"}

western = lpart("Western Train Incident Report", "western-train.mp3", [notes("1–10", "form", "NO MORE THAN THREE WORDS AND/OR A NUMBER",
    "<h4 class=\"center\">Western Train Incident Report</h4><p>Item: travel bag</p><p>Name: Paul [[1]]</p>"
    "<p>Last time noted the lost item: [[2]]</p><p>Last place noted the lost item: Coach [[3]]</p>"
    "<p><b>Description of the lost item (main features):</b></p><ul><li>a soft bag on the [[4]]</li><li>[[5]]</li></ul>"
    "<p>There was a [[6]] jacket and a [[7]] inside the bag.</p><p>The total estimated value of the lost items is £[[8]]</p>"
    "<p>Address: 21 [[9]] Street, Canterbury</p><p>Postcode: [[10]]</p>")])
western_ans = {"1": "Smithers", "2": "14th July|14 July|July 14|July 14th", "3": "E", "4": "rack", "5": "two pockets|2 pockets",
               "6": "leather", "7": "notebook", "8": "445",  # bag about £100 + leather jacket £345 (key said 345)
               "9": "Kierke", "10": "GW432HA|GW43 2HA"}

shampoo = lpart("Shampoo Marketing Project", "shampoo.mp3", [
    {"type": "mcq", "instr": "Questions 21–26<br>Choose the correct letter, <b>A</b>, <b>B</b> or <b>C</b>.", "items": [
        {"q": 21, "text": "Janet says that over time, shampoo has become", "options": ["a cheaper product.", "more hygienic in its effects.", "a different kind of commodity."]},
        {"q": 22, "text": "What does Janet say about ‘bad hair days’?", "options": ["They really do exist.", "Women worry about them more than men.", "Their name is inaccurate."]},
        {"q": 23, "text": "What do Janet and Michael say about the chemicals used in shampoos?", "options": ["All shampoos contain the same chemicals.", "The chemicals are believed to be dangerous.", "The presence of the chemicals is rarely publicised."]},
        {"q": 24, "text": "According to Janet, printing directly onto shampoo bottles, rather than onto labels,", "options": ["costs more.", "looks less attractive.", "takes a lot longer."]},
        {"q": 25, "text": "With regard to environmental issues, Michael and Janet want to investigate", "options": ["the appearance of shampoo bottles.", "variations in the weight of shampoo bottles.", "the source of recycled plastic in shampoo bottles."]},
        {"q": 26, "text": "Michael bases his own shampoo purchase decisions on his", "options": ["loyalty to certain brands.", "desire to get value for money.", "willingness to try new products."]}]},
    {"type": "match", "instr": "Questions 27–30<br>According to the speakers, what is the main advertising focus of each of the following shampoo advertisements?<br>Choose <b>FOUR</b> answers from the box and write the correct letter, <b>A–G</b>, next to Questions 27–30.",
     "boxTitle": "Advertising focuses", "box": [["A", "link to relaxation"], ["B", "enviable lifestyle"], ["C", "natural ingredients"], ["D", "masculine image"],
                                             ["E", "product reliability"], ["F", "romantic interest"], ["G", "use by celebrities"]],
     "items": [{"q": 27, "text": "Zing"}, {"q": 28, "text": "Splash"}, {"q": 29, "text": "Just Go"}, {"q": 30, "text": "Brozene"}]}])
shampoo_ans = {"21": "C", "22": "A", "23": "C", "24": "B", "25": "B", "26": "C", "27": "B", "28": "F", "29": "E", "30": "A"}

laughter = lpart("Laughter", "laughter.mp3", [notes("31–40", "notes", "NO MORE THAN THREE WORDS",
    "<h4 class=\"center\">Laughter</h4><p><b>The nature of laughter</b></p>"
    "<ul><li>Laughter is a [[31]] process – involves movement and sound</li><li>It is controlled by our [[32]]</li></ul>"
    "<p><b>Reasons for laughter</b></p><ul><li>Only 10% of laughter is caused by jokes or funny stories</li>"
    "<li>May have begun as a sign of [[33]] after a dangerous situation</li><li>Nowadays may help to develop [[34]] within a group</li>"
    "<li>Connected to [[35]] (e.g. use of humour by politicians or bosses)</li><li>May be related to male/female differences (e.g. women laugh more at male speakers)</li>"
    "<li>May be used in a [[36]] way to keep someone out of a group</li></ul>"
    "<p><b>Benefits of laughter</b></p><ul><li>Safe method for the [[37]] of emotions such as anger and sadness</li><li>Provides good aerobic exercise</li>"
    "<li>Leads to a drop in levels of stress-related [[38]]</li><li>Improves the [[39]]</li><li>Can stop [[40]] and improve sleep</li></ul>")])
laughter_ans = {"31": "physical", "32": "instincts", "33": "relief", "34": "(social) bonds", "35": "power", "36": "negative",
                "37": "release", "38": "hormones", "39": "immune system", "40": "bad dreams"}

vikings = lpart("The Vikings", "vikings.mp3", [notes("31–40", "notes", "ONE WORD ONLY",
    "<h4 class=\"center\">The Vikings</h4><p><b>Trade and exploration</b></p>"
    "<ul><li>Vikings were skilled traders and explorers, travelling great distances by sea.</li>"
    "<li>A [[31]] was discovered, proving that there was interaction between the Vikings and Indigenous people in North America.</li>"
    "<li>They relied on a variety of [[32]] to defend themselves and for hunting.</li></ul>"
    "<p><b>Ships and daily life</b></p><ul><li>They were exceptional shipbuilders and constructed vessels with a [[33]] that enabled long-distance travel.</li>"
    "<li>To ensure food lasted during voyages, they used [[34]] for preservation.</li>"
    "<li>For drinking, Vikings often used a [[35]], and their common eating utensil was a [[36]].</li></ul>"
    "<p><b>Skills and arts</b></p><ul><li>In order to sustain their sea journeys, they had the ability to [[37]] damaged ships.</li>"
    "<li>They crafted essential tools and weapons using [[38]].</li><li>Much of their history and stories were passed down through [[39]].</li></ul>"
    "<p><b>Society and law</b></p><ul><li>Viking society granted women certain rights, including the ability to go to court to request a [[40]].</li></ul>")])
vikings_ans = {"31": "coin", "32": "weapons", "33": "sail", "34": "salt", "35": "horn", "36": "fork", "37": "repair",
               "38": "metal", "39": "poems", "40": "divorce"}

NEW = {"bicycle": (bicycle, bicycle_ans), "incident": (incident, incident_ans), "shampoo": (shampoo, shampoo_ans),
       "laughter": (laughter, laughter_ans), "foxton": (foxton, foxton_ans), "western": (western, western_ans),
       "driver": (driver, driver_ans), "vikings": (vikings, vikings_ans)}

DUCK = [
    ("Forensic linguistics", (209, 1, 3)),
    ("Natural rubber production", (21, 1, 4)),          # Cambridge 21 "Sources of rubber": same lecture topic
    ("Volunteer work application form Grace Brown", (205, 6, 1)),
    ("Inquiries on hot air balloon trip", (205, 9, 1)),
    ("The sense of smell", (203, 9, 4)),
    ("Birthday party arrangements", (204, 1, 1)),
    ("Bicycle rental form", "bicycle"),
    ("Incident report", "incident"),
    ("Melbourne Zoo", (202, 5, 2)),                     # "Zoo": kangaroos, koalas, wild dogs + map
    ("Shampoo Market Project", "shampoo"),
    ("Laughter", "laughter"),
    ("Information for fire wardens", (204, 6, 2)),
    ("Holiday accommodation Foxton Bay", "foxton"),
    ("Dolphin presentation", (205, 1, 3)),
    ("African clawed frog", (207, 8, 4)),
    ("Western train incident report", "western"),
    ("Driver support service", "driver"),
    ("Oxytocin and trust", (205, 5, 4)),
    ("Historical mining village", (21, 2, 2)),          # Cambridge 21 Melby Coal Mine: map + multiple choice
    ("Film club", (203, 10, 1)),
    ("The vikings", "vikings"),
    ("Caller record card", (209, 8, 1)),
    ("Second-hand cars", (204, 10, 1)),
]
duck_tests, duck = [], []
for i, (name, src) in enumerate(DUCK):
    if isinstance(src, str):
        part, ans = NEW[src]
        duck_tests.append({"n": i + 1, "name": name, "listening": {"parts": [part], "answers": ans}})
    else:
        duck.append({"n": i + 1, "name": name, "book": src[0], "test": src[1], "part": src[2]})
# The former Focus listening sections (undated names) now live at the end of Duck Circle Listening
_have = {(d["book"], d["test"], d["part"]) for d in duck}
for b, t, p in LINKED:
    if (b, t, p) not in _have:
        duck.append({"n": len(DUCK) + 1 + len([d for d in duck if d["n"] > len(DUCK)]), "book": b, "test": t, "part": p})
linked = []
duck_book = {"id": 104, "title": "Duck Circle Listening", "tests": duck_tests}

# Duck Circle reading list (screenshots), in the list's order; all already on the site, linked to the original
# passage. Not found anywhere (left out): How do plants talk to each other?, What are the 1,000 foods to eat
# before you die?, Maori fish hooks (only a different, sign-up-only version), Children's literature studies today.
DUCK_READING = [
    ("The history of pencil", 101, 10, 1),
    ("The Voynich manuscript", 205, 1, 3),
    ("Robert Louis Stevenson", 101, 2, 3),
    ("Rubber", 207, 4, 1),
    ("When people are deaf to music", 203, 7, 3),
    ("200 years of Australian landscapes at the Royal Academy in London", 101, 6, 3),
    ("Memory champions…or just good at tricks", 101, 8, 3),
    ("Science and filmmaking", 101, 15, 3),
    ("New understanding of giraffes in the wild", 101, 5, 1),
    ("Birds migration", 101, 14, 2),
    ("The history of tea", 101, 11, 1),
    ("Dark chocolate's health benefits", 209, 9, 2),
    ("Lever Brothers' Sunlight soap", None, 0, 0),  # the list's own version: duck_reading_more.sunlight
    ("Katherine Mansfield", 203, 8, 1),
    ("A closer examination of a study on verbal and non-verbal messages", 101, 11, 3),
    ("The art of deception", 202, 8, 3),
    ("Playing soccer", 207, 7, 2),
    ("A survivor's story", 205, 2, 1),
    ("Multitasking and the brain", 208, 7, 2),
]
duck_reading = [{"n": i + 1, "name": name, "skill": "reading", "book": b, "test": t, "part": p}
                for i, (name, b, t, p) in enumerate(DUCK_READING) if b]

# "Facial expression" as supplied (screenshots; numbered 27-39, no Q40). The copy stopped at paragraph G although
# its questions use A-H; paragraph H below restates the missing content in our own words so that Q35 (H) and
# the choose-TWO answer D have their evidence. Key checked against ieltsmaterial.com and the passage.
facial = {
    "passages": [{
        "title": "Facial expression",
        "text": page("Facial expression", None, [
            ("A", "A facial expression is one or more motions or positions of the muscles in the skin. These movements convey the emotional state of the individual to observers. Facial expressions are a form of nonverbal communication. They are a primary means of conveying social information among humans, but also occur in most other mammals and some other animal species. Facial expressions and their significance in the perceiver can, to some extent, vary between cultures, with evidence from descriptions in the works of Charles Darwin."),
            ("B", "Humans can adopt a facial expression as a voluntary action. However, because expressions are closely tied to emotion, they are more often involuntary. It can be nearly impossible to avoid expressions for certain emotions, even when it would be strongly desirable to do so; a person who is trying to avoid insulting an individual he or she finds highly unattractive might, nevertheless, show a brief expression of disgust before being able to reassume a neutral expression. Microexpressions are one example of this phenomenon. The close link between emotion and expression can also work in the other direction; it has been observed that voluntarily assuming an expression can actually cause the associated emotion."),
            ("C", "Some expressions can be accurately interpreted even between members of different species – anger and extreme contentment being the primary examples. Others, however, are difficult to interpret even in familiar individuals. For instance, disgust and fear can be tough to tell apart. Because faces have only a limited range of movement, expressions rely upon fairly minuscule differences in the proportion and relative position of facial features, and reading them requires considerable sensitivity to some. Some faces are often falsely read as expressing some emotion, even when they are neutral, because their proportions naturally resemble those another face would temporarily assume when emoting."),
            ("D", "Also, a person’s eyes reveal much about how they are feeling, or what they are thinking. Blink rate can reveal how nervous or at ease a person may be. Research by Boston College professor Joe Tecce suggests that stress levels are revealed by blink rates. He supports his data with statistics on the relation between the blink rates of presidential candidates and their success in their races. Tecce claims that the faster blinker in the presidential debates has lost every election since 1980. Though Tecce’s data is interesting, it is important to recognize that non-verbal communication is multi-channeled, and focusing on only one aspect is reckless. Nervousness can also be measured by examining each candidate’s perspiration, eye contact and stiffness."),
            ("E", "As Charles Darwin noted in his book The Expression of the Emotions in Man and Animals: the young and the old of widely different races, both with man and animals, express the same state of mind by the same movements. Still, up to the mid-20th century most anthropologists believed that facial expressions were entirely learned and could therefore differ among cultures. Studies conducted in the 1960s by Paul Ekman eventually supported Darwin’s belief to a large degree."),
            ("F", "Ekman’s work on facial expressions had its starting point in the work of psychologist Silvan Tomkins. Ekman showed that contrary to the belief of some anthropologists including Margaret Mead, facial expressions of emotion are not culturally determined, but universal across human cultures. The South Fore people of New Guinea were chosen as subjects for one such survey. The study consisted of 189 adults and 130 children from among a very isolated population, as well as twenty-three members of the culture who lived a less isolated lifestyle as a control group. Participants were told a story that described one particular emotion; they were then shown three pictures (two for children) of facial expressions and asked to match the picture which expressed the story’s emotion."),
            ("G", "While the isolated South Fore people could identify emotions with the same accuracy as the non-isolated control group, problems associated with the study include the fact that both fear and surprise were constantly misidentified. The study concluded that certain facial expressions correspond to particular emotions and cannot be covered, regardless of cultural background, and regardless of whether or not the culture has been isolated or exposed to the mainstream."),
            ("H", "Ekman found that expressions of anger, disgust, fear, joy, sadness and surprise are recognised everywhere. The picture is less clear for emotions that have a social side, such as shame, pride and the pleasure people take in another’s misfortune, and for contempt, which is also social, although early evidence suggests that contempt too is widely recognised. Ekman’s findings suggest that facial expressions are closely tied to the mind, and that each part of the face can express a particular emotion."),
        ]),
        "groups": [
            {"instr": "Questions 27–31<br>Complete the summary below.<br>Write <b>NO MORE THAN TWO WORDS</b> for each answer.", "type": "html",
             "html": "<p>The result of Ekman’s study demonstrates that fear and surprise are persistently [[27]] and made a conclusion that some facial expressions have something to do with certain [[28]] which is impossible to be covered in spite of [[29]] and whether the culture has been [[30]] or [[31]] to the mainstream.</p>"},
            {"instr": "Questions 32–37<br>The Reading Passage has eight paragraphs, <b>A–H</b>.<br>Which paragraph contains the following information?<br>Write the correct letter, <b>A–H</b>.<br><b>NB</b> You may use any letter more than once.",
             "type": "match", "letters": "ABCDEFGH", "items": [
                {"q": 32, "text": "the difficulty identifying the actual meaning of facial expressions"},
                {"q": 33, "text": "the importance of culture in facial expressions is initially described"},
                {"q": 34, "text": "collected data for the research on the relation between blink and the success in elections"},
                {"q": 35, "text": "the features on sociality of several facial expressions"},
                {"q": 36, "text": "an indicator to reflect one’s extent of nervousness"},
                {"q": 37, "text": "the relation between emotion and facial expressions"}]},
            {"instr": "Questions 38–39<br>Choose <b>TWO</b> letters, <b>A–E</b>.", "type": "multi", "qs": [38, 39],
             "text": "Which TWO of the following statements are true according to Ekman’s theory?",
             "options": ["No evidence shows animals have their own facial expressions.", "The potential relationship between facial expressions and state of mind exists.",
                         "Facial expressions are concerning different cultures.", "Different areas on face convey certain state of mind.",
                         "Mind controls men’s facial expressions more obviously than women’s."]},
        ],
    }],
    "answers": {"27": "misidentified", "28": "emotions", "29": "cultural background", "30": "isolated", "31": "exposed",
                "32": "C", "33": "A", "34": "D", "35": "H", "36": "D", "37": "B", "38": "B", "39": "D"},
    "explain": {
        "27": {"quote": "Paragraph G: “both fear and surprise were constantly misidentified.”", "vi": "Cả sợ hãi và ngạc nhiên liên tục bị nhận nhầm.", "why": "persistently = constantly → misidentified.", "kw": "persistently → constantly"},
        "28": {"quote": "Paragraph G: “certain facial expressions correspond to particular emotions and cannot be covered”", "vi": "Một số biểu cảm tương ứng với những cảm xúc nhất định và không thể che giấu.", "why": "have something to do with = correspond to → emotions.", "kw": "have something to do with → correspond to"},
        "29": {"quote": "Paragraph G: “regardless of cultural background”", "vi": "bất kể nền tảng văn hoá.", "why": "in spite of = regardless of → cultural background.", "kw": "in spite of → regardless of"},
        "30": {"quote": "Paragraph G: “whether or not the culture has been isolated or exposed to the mainstream.”", "vi": "dù nền văn hoá đó bị cô lập hay đã tiếp xúc với dòng chính.", "why": "→ isolated.", "kw": "isolated or exposed"},
        "31": {"quote": "Paragraph G: “isolated or exposed to the mainstream.”", "vi": "bị cô lập hay đã tiếp xúc với dòng chính.", "why": "… or [31] to the mainstream → exposed.", "kw": "to the mainstream"},
        "32": {"quote": "Paragraph C: “Others, however, are difficult to interpret even in familiar individuals … disgust and fear can be tough to tell apart.”", "vi": "Một số biểu cảm rất khó hiểu, ngay cả ở người quen; ghê tởm và sợ hãi khó phân biệt.", "why": "difficulty identifying the actual meaning = difficult to interpret → C.", "kw": "difficulty identifying → difficult to interpret"},
        "33": {"quote": "Paragraph A: “Facial expressions and their significance in the perceiver can, to some extent, vary between cultures”", "vi": "Biểu cảm khuôn mặt và ý nghĩa của nó có thể khác nhau giữa các nền văn hoá.", "why": "Đây là lần đầu tiên bài nói đến vai trò của văn hoá → A (đoạn E nói lại sau đó).", "kw": "initially described → lần đầu xuất hiện ở đoạn A"},
        "34": {"quote": "Paragraph D: “He supports his data with statistics on the relation between the blink rates of presidential candidates and their success in their races.”", "vi": "Ông dùng số liệu về mối liên hệ giữa tốc độ chớp mắt của các ứng viên tổng thống và việc họ thắng cử.", "why": "→ D.", "kw": "success in elections → success in their races"},
        "35": {"quote": "Paragraph H: “The picture is less clear for emotions that have a social side, such as shame, pride … and for contempt, which is also social”", "vi": "Với những cảm xúc mang tính xã hội như xấu hổ, tự hào, khinh miệt, kết quả kém rõ ràng hơn.", "why": "features on sociality → emotions that have a social side → H.", "kw": "sociality → social side"},
        "36": {"quote": "Paragraph D: “Blink rate can reveal how nervous or at ease a person may be.”", "vi": "Tốc độ chớp mắt cho thấy một người lo lắng hay thoải mái đến mức nào.", "why": "indicator of nervousness = blink rate → D.", "kw": "indicator → blink rate; nervousness → nervous"},
        "37": {"quote": "Paragraph B: “because expressions are closely tied to emotion, they are more often involuntary … The close link between emotion and expression can also work in the other direction”", "vi": "Biểu cảm gắn chặt với cảm xúc; mối liên hệ này còn có thể tác động theo chiều ngược lại.", "why": "→ B.", "kw": "relation between emotion and facial expressions → close link between emotion and expression"},
        "38": {"quote": "Paragraph H: “facial expressions are closely tied to the mind, and … each part of the face can express a particular emotion.”", "vi": "Biểu cảm gắn chặt với tâm trí, và mỗi phần của khuôn mặt có thể thể hiện một cảm xúc riêng.", "why": "B (liên hệ giữa biểu cảm và trạng thái tâm trí) và D (mỗi vùng trên mặt thể hiện một trạng thái) đúng. A sai: đoạn A nói động vật cũng có biểu cảm. C sai: Ekman cho rằng biểu cảm mang tính phổ quát, không phụ thuộc văn hoá. E không được nhắc đến.", "kw": "state of mind → tied to the mind; different areas on face → each part of the face"},
        "39": {"quote": "Paragraph H: “facial expressions are closely tied to the mind, and … each part of the face can express a particular emotion.”", "vi": "Biểu cảm gắn chặt với tâm trí, và mỗi phần của khuôn mặt có thể thể hiện một cảm xúc riêng.", "why": "B (liên hệ giữa biểu cảm và trạng thái tâm trí) và D (mỗi vùng trên mặt thể hiện một trạng thái) đúng. A sai: đoạn A nói động vật cũng có biểu cảm. C sai: Ekman cho rằng biểu cảm mang tính phổ quát, không phụ thuộc văn hoá. E không được nhắc đến.", "kw": "state of mind → tied to the mind; different areas on face → each part of the face"},
    },
}

book = {"id": 103, "title": "December Tests", "tests": duck_docs.DEC_NATIVE + [
    {"n": 1, "name": "5/12", "reading": ocean},
    {"n": 2, "name": "8/12", "reading": fashion},
    {"n": 3, "name": "Rebranding Art Museums", "reading": museums},
    {"n": 4, "name": "Preserving the Gardens of the Past", "reading": gardens},
]}
js = ("/* Focus: single Reading passages supplied as screenshots (Recent Tests > Focus).\n"
      "   Generated by tools/build_recent_extra.py; a test's \"name\" replaces \"Test n\" on the site. */\n"
      f"IELTS.addBook({json.dumps(book, ensure_ascii=False, indent=1)});\n"
      "// Listening parts already on the site, linked into Focus (resolved when the app starts)\n"
      f"IELTS.addLinkedParts(103, {json.dumps(linked + duck_docs.DEC_LINKED, ensure_ascii=False, indent=1)});\n"
      "// Duck Circle Listening: listening sections from the Duck Circle list that are already on the site\n"
      f"IELTS.addBook({json.dumps(duck_book, ensure_ascii=False)});\n"
      f"IELTS.addLinkedParts(104, {json.dumps(duck, ensure_ascii=False, indent=1)});\n"
      "// Duck Circle Reading: passages from the Duck Circle reading list\n"
      f"IELTS.addBook({json.dumps({'id': 105, 'title': 'Duck Circle Reading', 'tests': [{'n': len(DUCK_READING) + 1, 'name': 'Facial expression', 'reading': facial}] + [{'n': n, 'name': nm, 'reading': r} for n, nm, r in duck_more.NATIVE + duck_docs.NATIVE]}, ensure_ascii=False, indent=1)});\n"
      f"IELTS.addLinkedParts(105, {json.dumps(duck_reading + duck_docs.LINKED, ensure_ascii=False, indent=1)});\n")
open(os.path.join(ROOT, "data", "recent-extra.js"), "w", encoding="utf-8", newline="\n").write(js)
print("ok", len(js))
