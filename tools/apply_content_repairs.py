"""Apply reviewed repairs to the last registration of each affected test.

Sources and unresolved issues are recorded in docs/content-audit.md. This does
not infer answers from similarity: every edit below has been reviewed.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def vol8_t2_toads_farmers(reading, restored):
    """VOL 8 Test 2 passages 1-2 had the same cut-down text as passage 3: the cane toad passage
    lost B, C, E, F and G content and the Farmers passage dropped Ian Hunter, Rawdon Busfield and
    Rod McDermott, who Q23-25 ask about, with an invented list of ideas. Restore the PDF passages
    (pp. 14-15, 17-18) and question wording (pp. 15-16, 19-20). Keys match the PDF key."""
    t = reading(208, 2)
    p1, p2 = t['passages'][0], t['passages'][1]
    p1['text'] = restored['v8-t2-p1']['html']
    p2['text'] = restored['v8-t2-p2']['html']
    table, tfng = p1['groups']
    table['instr'] = 'Questions 1–7<br>Complete the notes below.<br>Write <b>ONE WORD ONLY</b> from the passage for each answer.'
    table['html'] = ('<h4>Pest control</h4><p><b>Early 20th-century problems in Australia</b></p><ul>'
                     '<li>The larvae of a type of [[1]] were a serious pest in sugar cane fields.</li>'
                     '<li>Its larvae ate the [[2]] of the plant.</li>'
                     '<li>Chemical pesticides were unsatisfactory because they were: poisonous; [[3]]; difficult to remove from the ground</li></ul>'
                     '<p><b>Experiences with biological pest control</b></p><ul>'
                     '<li>The use of insects, plants and birds was widespread.</li>'
                     '<li>In the 19th century French [[4]] used toads.</li>'
                     '<li>In Australia a [[5]] stopped the spread of prickly-pear cactus.</li>'
                     '<li>Cane toads were brought to Australia from [[6]].</li>'
                     '<li>Cane toads proved to be a [[7]] as pest control.</li></ul>')
    for it, text in zip(tfng['items'], [
            'The outcome of the introduction of cane toads was immediately obvious.',
            'Rabbits were introduced to Australia to control weeds.',
            'Walter Froggatt was criticised for his efforts to stop the introduction of the cane toad to Australia.',
            'The average size of cane toads has increased since their introduction.',
            'Australian animals can eat cane toads safely.',
            'In many places cane toads are gaining control of the habitats of Australian fauna.']):
        it['text'] = text
    people = p2['groups'][2]
    people['boxTitle'] = 'List of Ideas'
    people['box'] = [list(x) for x in zip('ABCDEF', [
        'The character of the company has changed for the worse.',
        'The store is selling more local products than in the past.',
        'The company believes in offering lower prices than their competitors.',
        'The staff has always believed in generosity.',
        'The store is an integral part of the local way of life.',
        'The store needed to change its approach to business.'])]
    # Hunter: "woven into the fabric of New Zealand culture"; Busfield: "has always had a heart";
    # McDermott: "focused too much on price ... reorientation"; Laidlaw: "original culture ... dispelled"
    t['answers'].update({'8': 'FALSE', '9': 'NOT GIVEN', '10': 'TRUE', '11': 'NOT GIVEN', '12': 'FALSE', '13': 'TRUE',
                         '23': 'E', '24': 'D', '25': 'F', '26': 'A'})


def vol5_t5_listening(listening):
    """VOL 5 Test 5 Listening checked against a transcript of the recordings. The key file had a
    typo in Q3 and shifted Q34-37 by one gap."""
    listening['answers'].update({
        '3': 'diving',            # "What about diving? Yes, they teach you how to do that."
        '20': '11:30|11.30|11:30 pm|11.30 pm',
        '34': 'interaction',      # "This chemical is released whenever interaction happens between people"
        '35': 'obligation',       # "the second participant who has no obligation to give them money back"
        '36': 'process',          # "It involves a process."
        '37': 'co-operation|cooperation',  # "it can be seen when they have co-operation with each other"
        '39': 'higher|high',      # "people who are under lot of stress would have high levels of oxytocin"
    })


def vol2_reading_repairs(reading):
    """VOL 2 Reading checked page by page against assets/papers/v2/r<test>-p*.webp.
    Word boxes had been re-sorted alphabetically (letters no longer matched the paper),
    some statements were paraphrased or replaced, and two keys were wrong for any lettering.
    Answers below follow the paper's letters and the passage evidence."""
    def items(g, texts):
        for it in g['items']:
            if it['q'] in texts:
                it['text'] = texts[it['q']]

    t1 = reading(202, 1)
    items(t1['passages'][2]['groups'][0], {27: 'The elderly would benefit from drug containers that do not require force to open them.'})
    # "global temperature records began in 22": paper p.8 "(which goes back to 1856)"; the key file's "Britain" is wrong.
    t1['answers']['22'] = '1856'

    # Mehrabian summary: paper box order; 27 effects, 28 feelings, 29 facial expressions, 30 word meanings.
    t2 = reading(202, 2)
    t2['passages'][2]['groups'][0]['box'] = [list(x) for x in zip('ABCDEFGH', [
        'facial expressions', 'purposes', 'printed words', 'effects', 'word meanings',
        'gender differences', 'feelings', 'characteristics'])]
    t2['answers'].update({'27': 'D', '28': 'G', '29': 'A', '30': 'E'})

    t3 = reading(202, 3)
    g = t3['passages'][2]['groups'][1]
    g['html'] = g['html'].replace('How long distance did Ronalds believe his telegraph would work over?',
                                  'What is the greatest distance Ronalds believed his telegram can send?')

    # History theories and notes: paper box order. Toynbee = human nature, Ravich = better decisions,
    # Dewey = the present, Nietzsche = models to copy; dynamic process = change, Hegel = freedom,
    # Spengler = fall, Southgate = who they are, Furay/Salevouris = accepting other cultures.
    t4 = reading(202, 4)
    gs = t4['passages'][0]['groups']
    gs[0]['box'] = [list(x) for x in zip('ABCDEF', [
        'It helps us to put problems into perspective.', 'It helps us to understand human nature.',
        'It helps us to understand the present.', 'It provides examples to copy.',
        'It shows that there are alternative explanations of events.',
        'It helps to improve our ability to make decisions.'])]
    gs[1]['box'] = [list(x) for x in zip('ABCDEFGHIJ', [
        'analysis', 'decline', 'peace', 'change', 'identity', 'pleasure',
        'communication', 'liberty', 'tolerance', 'conflict'])]
    t4['answers'].update({'1': 'B', '2': 'F', '3': 'C', '4': 'D',
                          '5': 'D', '6': 'H', '7': 'B', '8': 'E', '9': 'I'})

    t5 = reading(202, 5)
    t5['passages'][2]['groups'][2]['box'][0][1] = 'resulted in work being done in the opposite direction to that usually followed.'

    t7 = reading(202, 7)
    gs = t7['passages'][2]['groups']
    items(gs[0], {28: "According to the writer, why was Freud's theory of the unconscious mocked?"})
    items(gs[1], {31: 'Sydney Bradford relied on recollections of objects he had been told about to help him see after his operation.'})
    gs[2]['html'] = ('<h4>The mask experiment</h4><p>In this experiment, having looked at the front of a simple face-mask, '
                     'subjects look at the reverse. However, the subjects are convinced that they are still looking at a mask '
                     'which is [[37]] in shape. They believe that the [[38]] is poking out in the normal manner because that '
                     'is what they are used to seeing. Attempting to make a [[39]] of the mask in this orientation leads to '
                     'the same problem. The subjects fail to see a concave form because of the [[40]] they have that the '
                     'features of a face stick out.</p>')

    t8 = reading(202, 8)
    gs = t8['passages'][1]['groups']
    items(gs[1], {22: 'Biomimetics achieves nothing unless it has a practical application.'})
    gs = t8['passages'][2]['groups']
    if not gs[1]['html'].startswith('<h4>'):
        gs[1]['html'] = ("<h4>The television series based on Ekman's work</h4><p>A new TV series based on Ekman's work "
                         'features a hero named Lightman, who detects lies.</p>' + gs[1]['html'].replace('Inlitially', 'Initially'))
    items(gs[2], {40: 'Ekman is more interested in the types of lies with serious consequences.'})

    vol2_reading_keys(reading)


def vol2_reading_keys(reading):
    """VOL 2 Reading keys checked one by one against the passage text the site shows (our
    versions may differ from other copies, so the key must follow our text). The VOL 2 key
    spreadsheet is unreliable (shifted and garbled entries), so each change below cites the
    sentence that decides it."""
    def sub(p, old, new):
        if new not in p['text']:
            assert old in p['text'], old
            p['text'] = p['text'].replace(old, new, 1)

    t2 = reading(202, 2)
    t2['answers'].update({
        '4': 'TRUE',     # "The interior of the country represented hard work and suffering"
        '5': 'TRUE',     # "Reflecting the English resort's influence ... Brighton Street"
        '9': 'Bondi',    # Bondi: blocks of flats built for the sudden demand for housing
        '36': 'A',       # "one appealing aspect of the Mehrabian study is its numerical precision"
        '37': 'B',       # formula makes people believe non-verbal outweighs verbal: "Words do matter"
        '39': 'A',       # "all my findings ... dealt with communications of feelings and attitudes"
    })

    t3 = reading(202, 3)
    t3['answers'].update({'11': '(mental) models', '35': '(a) frictional-electricity machine|(a) frictional electricity machine'})

    t4 = reading(202, 4)
    t4['answers'].update({
        '11': 'individuals',  # "societies, like individuals, need to know who they are"
        '19': 'ix', '20': 'iii',  # F: Maunder Minimum evidence; G: skills peak + climate that cannot recur
        '21': 'skills', '22': 'castles', '23': 'ovens', '24': 'chemicals',
        '25': 'A', '26': 'E',  # "higher elevations", "thin, poor soils"; rain is not mentioned
    })

    t5 = reading(202, 5)
    t5['answers'].update({
        '32': 'YES',  # "a limited range of patrons with highbrow interests ... undemocratic"
        '37': 'F', '38': 'C', '39': 'A',
        '40': 'D',    # "the lowest level visible under glass ... the building itself as artwork"
    })

    t7 = reading(202, 7)
    t7['answers'].update({
        '3': 'TRUE',          # "It was immediately obvious that the skeleton was a significant find"
        '14': 'pass rates',   # "the difference in pass rates between the sexes ... 10 percentage points"
        '20': 'E',            # "Ethnic differences ... may be more significant"
        '29': 'C',            # Mr S is the exception: normally "past and present are not ... confused"
        '32': 'NOT GIVEN',    # nothing says late-sighted people eventually see as others do
    })

    t8 = reading(202, 8)
    p1, p2 = t8['passages'][0], t8['passages'][1]
    # The paper breaks off mid-sentence here; complete it so Q1 (TRUE) has its evidence.
    sub(p1, 'contained in rock) are weathered.</p>',
            'contained in rock) are weathered and the gold is washed into the beds of streams and rivers, '
            'both present-day and long dried-up, or by digging it out of the rock itself.</p>')
    sub(p1, '<p>In 1985 at the Mount Alexander', '<p>In 1855 at the Mount Alexander')
    # Paper p.6: the Velcro story is its own paragraph B (the questions say "nine paragraphs, A-I").
    sub(p2, 'where nature and engineering meet. Perhaps the best example',
            'where nature and engineering meet.</p>\n<p><b>B</b> Perhaps the best example')
    # Paper p.7: Parker's view that every species has something to teach us (Q20 = B).
    sub(p2, '<p><b>D</b> Parker explained',
            '<p><b>D</b> To Parker, every species, even those that have become extinct, is a success story, '
            'optimized by millions of years of natural selection. He asks: why not learn from this? Parker explained')
    t8['answers'].update({
        '5': 'TRUE',   # sent to a "duffer claim" by other miners; "the plan backfired"
        '7': 'FALSE',  # "This second monster was broken up below ground"
        '8': 'three centimetres|3 centimetres|3 cm',
    })

    # Options that repeat their own letter ("A peers") show as "A  A peers" on the site.
    for t in (t2, t8):
        for p in t['passages']:
            for g in p['groups']:
                for it in g.get('items', []):
                    if it.get('options') and all(re.match(r'[A-D] ', o) for o in it['options']):
                        it['options'] = [o[2:] for o in it['options']]


def duck_reading_keys(reading):
    """Duck Circle Reading audit (all 20 passages checked against our text)."""
    # Recent Reading T8 P3: the passage's own fuller phrases (three words) are also right.
    reading(101, 8)['answers'].update({'33': '(specific) human being', '35': '(specific) familiar path'})
    # Recent Reading T15 P3: Q40 asked for TWO types of reflection in one two-word box; ask for one.
    rr15 = reading(101, 15)
    g = next(g for g in rr15['passages'][2]['groups'] if '[[40]]' in g.get('html', ''))
    g['html'] = g['html'].replace(
        '40. Which two types of reflection did the researchers’ later work focus on replicating? [[40]]',
        '40. Which type of reflection, in which light glints off individual fibers or skin oils, did the researchers’ later work focus on replicating? [[40]]')
    rr15['answers'].update({'35': '(three-dimensional) map|three dimensional map', '37': '(fully) opaque', '40': 'specular (reflection)'})
    if rr15.get('explain', {}).get('40'):
        rr15['explain']['40'] = {
            'quote': '“Their subsequent work focused on replicating the phenomenon of specular reflection, where light glints off individual fibers or skin oils, and diffuse reflection...”',
            'vi': 'Công trình sau đó tập trung tái tạo hiện tượng phản xạ gương (specular reflection), khi ánh sáng loé lên trên từng sợi vải hoặc lớp dầu trên da.',
            'why': 'Câu hỏi mô tả “light glints off individual fibers or skin oils” → specular reflection (diffuse reflection là ánh sáng tán xạ đều từ bề mặt nhám).',
            'kw': 'glints off individual fibers or skin oils → specular reflection'}
    # VOL 5 T2 P1: "29 cm" is the same answer as "29 centimeters".
    reading(205, 2)['answers']['8'] = '29 centimeters|29 centimetres|29 cm'


def vol3_standard_format(test):
    """VOL 3 sections used in Focus / Duck Circle tabs: typed questions instead of scanned pages."""
    def notes(rng, limit, html):
        return [{"type": "html", "instr": f"Questions {rng}<br>Complete the notes below.<br>Write <b>{limit}</b> for each answer.", "html": html}]
    # T9 Part 4, typed from the question paper; keys checked against the recording
    # ("the most acute sense of smell of all, the bear"; "a smell of newly baked bread").
    smell = test(203, 9, 'listening')
    part = smell['parts'][3]
    part.pop('sourcePages', None)
    part['title'] = 'Course on the Sense of Smell'
    part['groups'] = notes('31–40', 'ONE WORD ONLY',
        '<h4 class="center">Course on the Sense of Smell</h4><p><b>Background</b></p><ul>'
        '<li>People’s sense of smell is not as developed as that of some animals</li>'
        '<li>Animal with the most accurate sense of smell is the [[31]]</li>'
        '<li>There is a misconception that people’s sense of smell is weak</li>'
        '<li>In fact subtle smells have great impacts on people’s mood</li>'
        '<li>People’s noses cannot detect the [[32]] of the odour.</li></ul>'
        '<p><b>Practical examples of how smell affects us</b></p><ul>'
        '<li>Estate agents arranged the smell of newly made [[33]] to encourage clients to buy the property quickly</li>'
        '<li>Dutch researchers found out that the odour of [[34]] makes people like to go to clubs</li>'
        '<li>The smell of detergent makes students [[35]] the kitchen after using it</li>'
        '<li>A recent study showed that people make decisions depending on [[36]]</li></ul>'
        '<p><b>Experiments on how smells tell us people’s feelings</b></p><ul>'
        '<li>A group of scientists chose some sweat samples from skydivers</li>'
        '<li>Then they picked up the same subjects who worked out in a [[37]]</li>'
        '<li>The result showed people reacted more strongly to the skydive sweat</li>'
        '<li>Some scientists also found out that angry faces pose a [[38]]</li>'
        '<li>Some psychologists tested whether students could smell [[39]]</li>'
        '<li>A chef lost her sense of smell, but regained the ability by smelling [[40]] on a daily basis</li></ul>')
    smell['answers'].update({'31': 'bear', '33': 'bread'})
    # T10 Part 1 (keys agree with the recording).
    film = test(203, 10, 'listening')
    part = film['parts'][0]
    part.pop('sourcePages', None)
    part['title'] = 'Film Club'
    part['groups'] = notes('1–10', 'ONE WORD AND/OR A NUMBER',
        '<h4 class="center">Film Club</h4><p><b>Membership information</b></p>'
        '<p>Club meets every 2 weeks</p><p>No [[1]] limit</p>'
        '<p>Student membership costs £[[2]] per season</p>'
        '<p>Members get:</p><ul><li>free entry to club films</li><li>£[[3]] reduction on other films at cinema</li></ul>'
        '<p>Members are entitled to 3 hours’ free [[4]]</p>'
        '<p><b>Films to be shown:</b></p>'
        '<p>Oct 14: <i>Pablo</i></p><ul><li>about a child in [[5]] who runs away from home and wins a [[6]] competition on TV</li></ul>'
        '<p>Oct 28: <i>The Soldier</i></p><ul><li>with live [[7]] accompaniment</li><li>made in the year [[8]]</li><li>type of film: a [[9]]</li></ul>'
        '<p>Nov 11: <i>Tiger</i></p><ul><li>cartoon aimed at adults</li><li>followed by a [[10]] by the director</li></ul>')
    # T7 Passage 3 and T8 Passage 1 are already fully typed: show the text, not the scans.
    test(203, 7, 'reading')['passages'][2].pop('sourcePages', None)
    test(203, 8, 'reading')['passages'][0].pop('sourcePages', None)


def main():
    registrations = []
    tests = {}
    files = re.findall(r'"(data/[^"\s]+\.js)"', (ROOT / 'index.html').read_text(encoding='utf8'))
    # Registration order matters: supplement files replace earlier readings.
    for filename in files:
        path = ROOT / filename
        text = path.read_text(encoding='utf8')
        for m in re.finditer(r'IELTS\.(addBook|addReading)\(', text):
            start = text.find('{', m.end())
            try:
                obj, size = json.JSONDecoder().raw_decode(text[start:])
            except ValueError:
                continue
            reg = [path, text, start, start + size, obj, json.dumps(obj, ensure_ascii=False)]
            registrations.append(reg)
            if m[1] == 'addBook':
                for t in obj['tests']:
                    for skill in ('reading', 'listening'):
                        if skill in t:
                            tests[obj['id'], t['n'], skill] = t[skill]
            else:
                bid, tn = map(int, re.findall(r'\d+', text[m.end():start]))
                tests[bid, tn, 'reading'] = obj

    def reading(b, t):
        return tests[b, t, 'reading']

    fixes = {
        (204, 6): {27: 'NOT GIVEN'},
        (207, 11): {32: 'YES'},
        (205, 10): {2: 'NOT GIVEN'},
        (205, 4): {9: 'FALSE'},
        (202, 2): {26: 'administrative systems', 32: 'NO', 33: 'NOT GIVEN'},
        (201, 8): {20: 'TRUE', 21: 'NOT GIVEN', 22: 'FALSE', 25: 'B'},
        (202, 1): {28: 'D', 33: 'F'},
        (203, 3): {9: 'cake|neem cake', 12: 'neem seeds|seeds'},
    }
    for (b, t), answers in fixes.items():
        reading(b, t)['answers'].update({str(q): a for q, a in answers.items()})

    # Source VOL 1 Test 1, printed page 18: OCR shifted the option labels.
    mozart = reading(201, 1)['passages'][2]['groups'][2]
    mozart['box'] = list(map(list, zip('ABCDEFGHIJ', ['popular', 'artistic', 'completed', 'eight', 'tuition', 'encouragement', 'inherited', 'four', 'practice', 'two'])))
    reading(201, 1)['answers'].update({'37': 'E', '38': 'D', '39': 'A', '40': 'G'})

    for b, t, p, gi in [(201,1,3,3),(201,4,3,2),(202,2,3,1),(202,4,1,2),(202,7,3,3),(202,8,3,2)]:
        g = reading(b,t)['passages'][p-1]['groups'][gi-1]
        if g['type'] == 'html':
            continue
        items = g.pop('items')
        if g['type'] == 'mcq':
            assert all(it['options'] == items[0]['options'] for it in items)
            g['letters'] = 'ABCDEFGHIJ'
            g['box'] = list(map(list, zip(g['letters'], items[0]['options'])))
        g['type'] = 'html'
        g['html'] = ''.join('<p>' + it['text'] + '</p>' for it in items if it['text'].strip())

    # Either order is explicitly possible in the original two paired blanks.
    for b, t in [(201, 8), (203, 3)]:
        reading(b, t)['answers'].update({'16': 'cow manure|straw', '17': 'straw|cow manure'})
        reading(b, t)['passages'][1]['answerPairs'] = [[16,17]]

    mi = reading(204, 4)['passages'][0]
    mi['text'] = mi['text'].replace('<b>Bodily-kinesthetic intelligence:</b> Involves understanding how to communicate', '<b>Interpersonal intelligence:</b> Involves understanding how to communicate')
    mi['text'] = mi['text'].replace('<p><b>Interpersonal intelligence:</b>', '<p><b>Bodily-kinesthetic intelligence:</b> This intelligence uses precise and whole-body movement. It can be developed by working with construction materials, dancing, playing sports, and joining active games.</p>\n<p><b>Interpersonal intelligence:</b>')
    mi['text'] = mi['text'].replace('<p><b>Applying Multiple Intelligence theory to the classroom</b></p>', '<p><b>Naturalist intelligence:</b> This intelligence involves understanding living things and their surroundings. It can be developed through exploring outdoors, making collections of objects, examining them, and sorting them into groups.</p>\n<p><b>Applying Multiple Intelligence theory to the classroom</b></p>')
    mi.pop('dataMismatchWarning', None)
    reading(204,4)['answers'].update({'5':'discussion|discussions','9':'(our) emotions'})
    reading(204,4)['answers']['8'] = 'construction materials'

    for tn, parts in {1:[3,4],3:[1,2,3],4:[1,2,3,4]}.items():
        for pn in parts:
            tests[18,tn,'listening']['parts'][pn-1]['audio'] = f'recovered-t{tn}-p{pn}.mp3'

    # Same Stone Point recording, confirmed against the supplied VOL 9 transcript.
    stone = tests[206,2,'listening']
    reference = tests[209,8,'listening']
    stone['answers'].update({str(q):reference['answers'][str(q)] for q in range(21,31)})
    stone['parts'][2]['script'] = re.sub(r'<span class="ts"[^>]*>.*?</span>', '', reference['parts'][2]['script'])
    # Elmsden Station reopened; Visitors' Centre offers bicycle hire.
    tests[204,4,'listening']['answers']['17'] = 'A'
    tests[206,6,'listening']['answers']['16'] = 'C'
    tests[204,5,'listening']['answers'].update({'21':'C','22':'D'})
    tests[205,7,'listening']['answers']['9'] = '3|three'

    # VOL 4 original PDF pp.27–28; Q22's duplicated stem is a source typo.
    # The recording explicitly asks how the department first contacted Willows.
    willows = tests[204,4,'listening']['parts'][2]
    willows['groups'] = [
        dict(type='mcq', instr='Questions 21–26<br>Choose the correct letter, <b>A, B or C</b>.', items=[
            dict(q=21,text='What field is Willows currently focused on?',options=['Specialising in one product','Making a variety of products','Adding a lot of retail outlets']),
            dict(q=22,text='How did the department first find out about Willows?',options=['The professor contacted the company.','An article was read in a newspaper.','A student worked there part-time during the vacations.']),
            dict(q=23,text='How did the student feel about the software?',options=["It is not easy to predict.",'It is slow for drawing designs.','It had a good interface.']),
            dict(q=24,text='How did the students find out about the effects of the software on the company?',options=['They went to the IT department.','They talked with the manager.','They inspected the accounts.']),
            dict(q=25,text='The reason why the students have a face-to-face interview alone is that',options=['they could prepare for exams.','there will be less disturbance.','it is less realistic.']),
            dict(q=26,text='How did the two students perform in the exam?',options=['Very disappointing','Significantly good','Above the average'])]),
        dict(type='multi',instr='Questions 27–28<br>Choose <b>TWO</b> letters, <b>A–E</b>.',qs=[27,28],text='In which TWO ways will the new system affect the company?',options=['Gain more profit','Employ more new staff','Increase sales','Reduce production time','Cut labour costs']),
        dict(type='multi',instr='Questions 29–30<br>Choose <b>TWO</b> letters, <b>A–E</b>.',qs=[29,30],text='Which TWO effects will the new system have on new clients?',options=['Getting more involved in the design','Obtaining more contacts','Linking at home to do online work','Wasting less time','Decreasing labour costs'])]
    tests[204,4,'listening']['answers'].update(dict(zip(map(str,range(21,31)),['A','B','A','C','B','C','B','E','A','D'])))
    willows.pop('dataMismatchWarning',None)

    # Reuse recordings only after comparing the questions and the spoken content.
    for target, source in [((202,8,2),(205,7,2)), ((202,8,3),(209,7,3)),
                           ((207,5,3),(204,5,3)), ((207,6,1),(205,7,1)),
                           ((208,2,2),(205,2,2))]:
        b,t,p = target
        sb,st,sp = source
        sec = tests[b,t,'listening']['parts'][p-1]
        src = tests[sb,st,'listening']['parts'][sp-1]
        sec['audio'] = f'../v{sb-200}/' + src['audio']
        if src.get('audioStart') is not None:
            sec['audioStart'] = src['audioStart']
        if src.get('script'):
            sec['script'] = src['script']
        sec.pop('dataMismatchWarning', None)

    wildlife = tests[202,8,'listening']['parts'][0]
    wildlife['audio'] = 'recovered-t8-p1.mp3'
    wildlife.pop('dataMismatchWarning', None)
    wildlife['groups'][0]['html'] = wildlife['groups'][0]['html'].replace('[[3]]@.', 'mj@[[3]]').replace('<td>[[6]]</td>', '<td>£[[6]]</td>')
    tests[202,8,'listening']['answers'].update({'1':'(a) radio program| (a) radio programme','3':'hennings.co.uk','5':'joint (membership)','6':'49|forty-nine','7':'(the) Union Bank','8':'15th October|15 October|October 15|October 15th'})

    # Source key used slash notation for alternative valid single-word answers.
    tests[202,1,'listening']['answers']['14'] = 'family|families'
    tests[202,9,'listening']['answers'].update({'5':'color|colour','8':'cheque|check'})
    tests[204,2,'listening']['answers']['35'] = 'electricity|energy'
    tests[204,5,'listening']['answers']['36'] = 'defences|defenses'
    # The original instruction conflicts with the recorded phrase "feed the animals";
    # the one-word answer "feed" fits the existing sentence and the word limit.
    tests[202,1,'listening']['answers']['15'] = 'feed'
    tests[202,4,'listening']['answers']['1'] = 'pool'
    eyesaver = tests[202,2,'listening']['parts'][1]
    eyesaver['groups'][0]['instr'] = eyesaver['groups'][0]['instr'].replace('ONE WORD AND/OR A NUMBER', 'NO MORE THAN FOUR WORDS AND/OR A NUMBER')
    night_shift = tests[202,7,'listening']['parts'][3]
    night_shift['groups'][0]['instr'] = night_shift['groups'][0]['instr'].replace('ONE WORD AND/OR A NUMBER', 'NO MORE THAN TWO WORDS AND/OR A NUMBER')

    for b,t,p,title in [(202,4,1,'Apartments in Arillas'), (202,6,1,'Medical consultation — Anu Bhatt'), (204,6,4,'The Lontar Palm')]:
        section = tests[b,t,'listening']['parts'][p-1]
        section['audio'] = f'recovered-t{t}-p{p}.mp3'
        section['title'] = title
        section.pop('dataMismatchWarning', None)

    for b,t,parts in [(207,5,[1,2,4]),(207,6,[2,3,4]),(207,7,[1,2,3,4]),(208,1,[1,2,3,4]),(208,2,[1,3,4]),(208,4,[1,2,3,4])]:
        for p in parts:
            tests[b,t,'listening']['parts'][p-1]['audio'] = f'recovered-t{t}-p{p}.mp3'

    patient = reading(202, 1)['passages'][2]
    recent = json.loads((ROOT / 'tools/recent-content-repairs.json').read_text(encoding='utf8'))
    source = next(x for x in recent if x['test'] == 4 and x['part'] == 3 and 'groups' in x)
    patient['groups'][0]['items'][0]['text'] = source['groups'][0]['items'][0]['text']
    g = patient['groups'][1]
    if g['type'] == 'match':
        g['type'] = 'html'
        items = g.pop('items')
        g['html'] = '<h4>Over-the-counter medicines</h4>' + ''.join('<p>' + x['text'] + '</p>' for x in items[:3])
        g['html'] += '<h4>Prescription-only medicines</h4>' + ''.join('<p>' + x['text'] + '</p>' for x in items[3:])

    g = reading(201, 3)['passages'][2]['groups'][1]
    g['letters'] = 'ABCDEFGHI'
    if '<div class="box">' in g['html']:
        body, box = g['html'].split('<div class="box">')
        g['box'] = [list(x) for x in re.findall(r'<p><b>([A-I])</b> (.*?)</p>', box)]
        g['html'] = body.rstrip()

    # VOL 2 Test 1 "Sweet Trouble", source page 20: OCR lost the first statement (it has no
    # printed number), so statements moved up one and Q4 was invented. Key B F C A is correct.
    g = reading(202, 1)['passages'][0]['groups'][0]
    g['items'] = [{'q': q, 'text': s} for q, s in enumerate([
        'Mossman cane farming practices are close to an environmentally friendly model.',
        'Financial return is not the only important factor for cane growers.',
        'Cane sugar may not harm the environment as much as other crops do.',
        'The local population would decline if the sugar-processing plant closed.'], 1)]

    vol2_reading_repairs(reading)
    vol5_t5_listening(tests[205, 5, 'listening'])

    # Restore locally supplied original text, not a paraphrase of online text.
    robot = reading(208, 4)['passages'][1]
    restored = json.loads((ROOT / 'tools/original-content-excerpts.json').read_text(encoding='utf8'))
    robot['text'] = robot['text'].split('<p><b>F</b>')[0] + restored['v8-t4-p2-FG']['html']
    vol8_t2_toads_farmers(reading, restored)
    # "close to, but rarely exactly, 24 hours. In the case of humans ... 24.5": paragraph E (PDF key agrees).
    reading(208, 8)['answers']['17'] = 'E'
    # Night work leaves people "unable to think or act" (B); accidents peak at 4 a.m. (C). The PDF key's D is
    # the biorhythm claim the passage dismisses as pseudoscience.
    reading(208, 8)['answers'].update({'23': 'B', '24': 'C'})
    # Recent Reading T14: restore the end of Q12 (as in VOL 7 T2) and accept the passage's "compass directions".
    recent = reading(101, 14)
    notes = next(g for g in recent['passages'][0]['groups'] if '[[12]]' in g.get('html', ''))
    notes['html'] = notes['html'].replace('It was used when making [[12]].', 'It was used when making [[12]] into goods to wear.')
    recent['answers']['24'] = 'direction|directions'
    # Same bird passage in VOL 7 T16: paragraph F is about "setting off at the right time" (heading i).
    reading(207, 16)['answers']['19'] = 'i'
    duck_reading_keys(reading)
    vol3_standard_format(lambda b, t, sk: tests[b, t, sk])

    changed = {}
    for path, text, start, end, obj, before in registrations:
        if json.dumps(obj, ensure_ascii=False) != before:
            indent_match = re.search(r'\n( +)"', text[start:end])
            indent = len(indent_match[1]) if indent_match else 2
            changed.setdefault(path, [text, []])[1].append((start, end, json.dumps(obj, ensure_ascii=False, indent=indent)))
    for path, (text, replacements) in changed.items():
        for start, end, replacement in sorted(replacements, reverse=True):
            text = text[:start] + replacement + text[end:]
        path.write_text(text, encoding='utf8')
        print(path.relative_to(ROOT))


if __name__ == '__main__':
    main()
