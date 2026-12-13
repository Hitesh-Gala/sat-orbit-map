# -*- coding: utf-8 -*-
"""Build docs/NAZAR-Sandbox-Tiles.pdf - how the Sandbox globe gets its imagery.

A standalone technical note on one subsystem: the tiled satellite imagery that
gives sandbox.html its deep zoom.  It answers, in order, how the single-texture
globe was expanded into map tiles, where the imagery comes from, what each part
of the code does, what it costs against the plain globes elsewhere on the site,
where the computation happens, and where the tiles live.

Every figure in Part 4 was measured in a browser against the running page on
13 December 2026, not estimated.  The method for each is stated beside it so it
can be re-run.

NOT PUBLISHED.  Like the field guide, this is built locally and kept out of the
repository - docs/NAZAR-Sandbox-Tiles.pdf is in .gitignore.  The site is static,
so anything committed is served to anyone who knows the path.

    python scripts/gen_tiles_pdf.py
"""

import os
from datetime import date

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, KeepTogether,
                                NextPageTemplate, PageBreak, PageTemplate,
                                Paragraph, Preformatted, Spacer, Table,
                                TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

OUT = os.path.join('docs', 'NAZAR-Sandbox-Tiles.pdf')
BUILT = date.today().strftime('%d %B %Y')

INK   = colors.HexColor('#15202b')
BODY  = colors.HexColor('#24323f')
MUTED = colors.HexColor('#5d7083')
RULE  = colors.HexColor('#d4dde5')

PARTS = [
    ('#0f6f8c', 'From one texture to many tiles'),
    ('#a8650c', 'Where the imagery comes from'),
    ('#6a4a9c', 'What the code does'),
    ('#246b45', 'What it costs, measured'),
    ('#9e3b45', 'Where it runs and where it lives'),
    ('#44586b', 'Reference'),
]

_state = {'part': 0}
story = []


def tint(hexcolor, amount):
    c = colors.HexColor(hexcolor)
    return colors.Color(c.red + (1 - c.red) * amount,
                        c.green + (1 - c.green) * amount,
                        c.blue + (1 - c.blue) * amount)


# --------------------------------------------------------------------------
# Styles
# --------------------------------------------------------------------------
_ss = getSampleStyleSheet()
S = {
    'body': ParagraphStyle('body', parent=_ss['BodyText'], fontName='Helvetica',
                           fontSize=9.7, leading=14.2, textColor=BODY,
                           alignment=TA_JUSTIFY, spaceAfter=7),
    'lead': ParagraphStyle('lead', parent=_ss['BodyText'], fontName='Helvetica',
                           fontSize=11.2, leading=16, textColor=INK,
                           alignment=TA_LEFT, spaceAfter=9),
    'bullet': ParagraphStyle('bullet', parent=_ss['BodyText'], fontName='Helvetica',
                             fontSize=9.7, leading=14, textColor=BODY,
                             leftIndent=13, bulletIndent=3, spaceAfter=3.5,
                             alignment=TA_JUSTIFY),
    'cap': ParagraphStyle('cap', fontName='Helvetica-Oblique', fontSize=8.1,
                          leading=11, textColor=MUTED, spaceAfter=3),
    'th': ParagraphStyle('th', fontName='Helvetica-Bold', fontSize=8.2,
                         leading=10.6, textColor=colors.white),
    'td': ParagraphStyle('td', fontName='Helvetica', fontSize=8.4,
                         leading=11.6, textColor=BODY),
    'tdm': ParagraphStyle('tdm', fontName='Courier', fontSize=7.9,
                          leading=11.4, textColor=BODY),
    'q': ParagraphStyle('q', fontName='Helvetica-Bold', fontSize=9.6,
                        leading=13.4, textColor=INK, spaceAfter=3),
    'a': ParagraphStyle('a', fontName='Helvetica', fontSize=9.5, leading=13.8,
                        textColor=BODY, alignment=TA_JUSTIFY),
}


def heading_styles():
    hexc = PARTS[_state['part']][0]
    h2 = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=14.2, leading=18,
                        textColor=colors.HexColor(hexc), spaceBefore=4, spaceAfter=6)
    h3 = ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=10.6, leading=14,
                        textColor=INK, spaceBefore=9, spaceAfter=4)
    return h2, h3


def P(text, style='body'):
    story.append(Paragraph(text, S[style]))


def BULLETS(items, dash=False):
    mark = '–' if dash else '•'
    for it in items:
        story.append(Paragraph(it, S['bullet'], bulletText=mark))
    story.append(Spacer(1, 4))


def GAP(h=6):
    story.append(Spacer(1, h))


class SectionHead(Paragraph):
    def __init__(self, text, style, level, key, toc_text=None):
        self.tocLevel, self.tocKey = level, key
        self.tocText = toc_text or text
        Paragraph.__init__(self, text, style)


def PART(number, blurb):
    _state['part'] = number - 1
    hexc, title = PARTS[number - 1]
    # Switch template first, then break - a NextPageTemplate applies to the
    # page the FOLLOWING break opens, so doing it the other way round put the
    # divider's text on the previous part's page and its coloured background
    # on the next one.
    story.append(NextPageTemplate('part%d' % number))
    story.append(PageBreak())
    story.append(Spacer(1, 78 * mm))
    t = Table([['']], colWidths=[26 * mm], rowHeights=[0.1])
    t.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, -1), 2.4, colors.HexColor(hexc)),
                           ('TOPPADDING', (0, 0), (-1, -1), 0),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 0)]))
    story.append(t)
    story.append(Spacer(1, 9))
    story.append(Paragraph('PART %d' % number,
                           ParagraphStyle('pn', fontName='Helvetica-Bold', fontSize=10.5,
                                          leading=13, textColor=colors.HexColor(hexc))))
    story.append(Spacer(1, 3))
    story.append(SectionHead(title,
                             ParagraphStyle('pt', fontName='Helvetica-Bold', fontSize=27,
                                            leading=32, textColor=INK),
                             0, 'part%d' % number,
                             toc_text='<font color="%s">Part %d</font>&nbsp;&nbsp;%s'
                                      % (hexc, number, title)))
    story.append(Spacer(1, 7))
    story.append(Paragraph(blurb,
                           ParagraphStyle('pb', fontName='Helvetica', fontSize=11,
                                          leading=16, textColor=MUTED)))
    story.append(NextPageTemplate('main%d' % number))
    story.append(PageBreak())


def H2(number, title):
    h2, _ = heading_styles()
    hexc = PARTS[_state['part']][0]
    story.append(Spacer(1, 2))
    story.append(SectionHead('%s&nbsp;&nbsp;%s' % (number, title), h2, 1,
                             'h%s' % number.replace('.', '_')))
    t = Table([['']], colWidths=[165 * mm], rowHeights=[0.1])
    t.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, -1), 1.1, colors.HexColor(hexc)),
                           ('TOPPADDING', (0, 0), (-1, -1), 0),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 0)]))
    story.append(t)
    story.append(Spacer(1, 7))


def H3(title):
    _, h3 = heading_styles()
    story.append(Paragraph(title, h3))


def CODE(text, caption=None):
    # Preformatted does NOT parse markup, so the entities the rest of the
    # document needs are undone here rather than asked of the writer.
    for ent, ch in (('&lt;', '<'), ('&gt;', '>'), ('&amp;', '&')):
        text = text.replace(ent, ch)
    hexc = PARTS[_state['part']][0]
    bits = []
    if caption:
        bits.append(Paragraph(caption, S['cap']))
    pre = Preformatted(text.strip('\n'),
                       ParagraphStyle('code', fontName='Courier', fontSize=7.9,
                                      leading=10.5, textColor=colors.HexColor('#1d2b36')))
    box = Table([[pre]], colWidths=[165 * mm])
    box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f5f8fa')),
        ('LINEBEFORE', (0, 0), (0, -1), 2.2, colors.HexColor(hexc)),
        ('BOX', (0, 0), (-1, -1), 0.4, RULE),
        ('LEFTPADDING', (0, 0), (-1, -1), 9), ('RIGHTPADDING', (0, 0), (-1, -1), 7),
        ('TOPPADDING', (0, 0), (-1, -1), 7), ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    bits.append(box)
    bits.append(Spacer(1, 8))
    story.append(KeepTogether(bits))


CALLOUTS = {
    'plain':   ('#0f6f8c', 'IN PLAIN WORDS'),
    'why':     ('#246b45', 'WHY IT IS DONE THIS WAY'),
    'gotcha':  ('#a8650c', 'A TRAP THAT WAS HIT'),
    'measure': ('#6a4a9c', 'HOW THIS WAS MEASURED'),
}


def NOTE(kind, text, head=None):
    hexc, label = CALLOUTS[kind]
    inner = [
        Paragraph(head or label,
                  ParagraphStyle('nh', fontName='Helvetica-Bold', fontSize=7.4,
                                 leading=10, textColor=colors.HexColor(hexc),
                                 spaceAfter=3)),
        Paragraph(text, ParagraphStyle('nb', fontName='Helvetica', fontSize=9.1,
                                       leading=13.2, textColor=BODY,
                                       alignment=TA_JUSTIFY)),
    ]
    box = Table([[inner]], colWidths=[165 * mm])
    box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), tint(hexc, 0.93)),
        ('LINEBEFORE', (0, 0), (0, -1), 2.4, colors.HexColor(hexc)),
        ('LEFTPADDING', (0, 0), (-1, -1), 10), ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(KeepTogether([box, Spacer(1, 9)]))


def TABLE(headers, rows, widths, mono_cols=(), caption=None):
    hexc = PARTS[_state['part']][0]
    data = [[Paragraph(h, S['th']) for h in headers]]
    for r in rows:
        data.append([Paragraph(str(c), S['tdm'] if i in mono_cols else S['td'])
                     for i, c in enumerate(r)])
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    style = [
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(hexc)),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LINEBELOW', (0, 0), (-1, -2), 0.35, RULE),
        ('BOX', (0, 0), (-1, -1), 0.5, RULE),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style.append(('BACKGROUND', (0, i), (-1, i), colors.HexColor('#f7fAfc')))
    t.setStyle(TableStyle(style))
    bits = ([Paragraph(caption, S['cap'])] if caption else []) + [t, Spacer(1, 9)]
    story.append(KeepTogether(bits))


def FAQ(q, a):
    hexc = PARTS[_state['part']][0]
    story.append(KeepTogether([
        Paragraph('<font color="%s">Q.</font>&nbsp; %s' % (hexc, q), S['q']),
        Paragraph(a, S['a']),
        Spacer(1, 9),
    ]))


# --------------------------------------------------------------------------
# Page furniture
# --------------------------------------------------------------------------
def cover(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(colors.HexColor('#0b1620'))
    canvas.rect(0, 0, w, h, fill=1, stroke=0)
    canvas.setFillColor(colors.HexColor('#0f6f8c'))
    canvas.rect(0, h - 10 * mm, w, 10 * mm, fill=1, stroke=0)

    # A nod to the subject: a grid of tiles, getting finer to the right.
    y0 = 44 * mm
    for i, hexc in enumerate([p[0] for p in PARTS]):
        canvas.setFillColor(colors.HexColor(hexc))
        canvas.rect(22 * mm + i * 14 * mm, y0, 11 * mm, 3 * mm, fill=1, stroke=0)
    # A nod to the subject: an 8x8 tile grid with the focused patch ringed.
    canvas.setStrokeColor(colors.HexColor('#1d3a4a'))
    canvas.setLineWidth(0.6)
    gx, gy, gw = 110 * mm, h - 150 * mm, 74 * mm
    step = gw / 8.0
    for i in range(9):
        canvas.line(gx + i * step, gy, gx + i * step, gy + gw)
        canvas.line(gx, gy + i * step, gx + gw, gy + i * step)
    canvas.setStrokeColor(colors.HexColor('#0f6f8c'))
    canvas.setLineWidth(1.3)
    canvas.rect(gx + 3 * step, gy + 3 * step, 2 * step, 2 * step, fill=0, stroke=1)

    canvas.setFillColor(colors.white)
    canvas.setFont('Helvetica-Bold', 46)
    canvas.drawString(22 * mm, h - 92 * mm, 'NAZAR')
    canvas.setFont('Helvetica', 14.5)
    canvas.setFillColor(colors.HexColor('#9fc6d8'))
    canvas.drawString(22 * mm, h - 103 * mm, 'Sandbox: the tiled-imagery globe')
    canvas.setFont('Helvetica', 10.4)
    canvas.setFillColor(colors.HexColor('#6f93a6'))
    canvas.drawString(22 * mm, h - 114 * mm,
                      'How one Earth texture became a slippy map, what it draws on,')
    canvas.drawString(22 * mm, h - 120 * mm,
                      'and what it costs - with every figure measured, not estimated.')

    canvas.setFont('Helvetica', 9)
    canvas.setFillColor(colors.HexColor('#5d7d8f'))
    canvas.drawString(22 * mm, 32 * mm, 'Built %s' % BUILT)
    canvas.drawString(22 * mm, 26 * mm, 'sandbox.html / sandbox.js  -  hitesh-gala.github.io/sat-orbit-map')
    canvas.drawString(22 * mm, 20 * mm, 'Internal technical note - not published with the site')
    canvas.restoreState()


def part_page(idx):
    """Bind the part at registration time, not at paint time."""
    def paint(canvas, doc):
        canvas.saveState()
        w, h = A4
        hexc, _ = PARTS[idx]
        canvas.setFillColor(tint(hexc, 0.9))
        canvas.rect(0, 0, w, h, fill=1, stroke=0)
        canvas.setFillColor(colors.HexColor(hexc))
        canvas.rect(0, h - 8 * mm, w, 8 * mm, fill=1, stroke=0)
        canvas.restoreState()
    return paint


def main_page(idx):
    def paint(canvas, doc):
        canvas.saveState()
        w, h = A4
        hexc, title = PARTS[idx]
        canvas.setFillColor(colors.HexColor(hexc))
        canvas.rect(0, h - 5 * mm, w, 5 * mm, fill=1, stroke=0)
        canvas.setFont('Helvetica', 7.6)
        canvas.setFillColor(MUTED)
        canvas.drawString(22 * mm, h - 12 * mm, 'NAZAR  /  SANDBOX TILED IMAGERY')
        canvas.drawRightString(w - 22 * mm, h - 12 * mm, title.upper())
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.4)
        canvas.line(22 * mm, h - 14.5 * mm, w - 22 * mm, h - 14.5 * mm)
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.HexColor(hexc))
        canvas.drawRightString(w - 22 * mm, 12 * mm, str(canvas.getPageNumber()))
        canvas.restoreState()
    return paint


def plain_page(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(colors.HexColor('#0f6f8c'))
    canvas.rect(0, h - 5 * mm, w, 5 * mm, fill=1, stroke=0)
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(w - 22 * mm, 12 * mm, str(canvas.getPageNumber()))
    canvas.restoreState()


class Doc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if hasattr(flowable, 'tocLevel'):
            # The 4-tuple form makes the contents clickable, which is worth
            # having over thirty pages - but the key has to exist as a named
            # destination or the whole document fails to write at save time.
            self.canv.bookmarkPage(flowable.tocKey)
            self.notify('TOCEntry',
                        (flowable.tocLevel, flowable.tocText, self.page, flowable.tocKey))


def build():
    import content_tiles
    doc = Doc(OUT, pagesize=A4,
              leftMargin=22 * mm, rightMargin=22 * mm,
              topMargin=20 * mm, bottomMargin=20 * mm,
              title='NAZAR Sandbox - the tiled-imagery globe',
              author='Hitesh Gala', subject='Tiled satellite imagery: sources, code, cost',
              creator='scripts/gen_tiles_pdf.py')
    frame = Frame(22 * mm, 20 * mm, A4[0] - 44 * mm, A4[1] - 40 * mm, id='f')
    doc.addPageTemplates([
        PageTemplate(id='cover', frames=[frame], onPage=cover),
        PageTemplate(id='plain', frames=[frame], onPage=plain_page),
    ])
    for i in range(len(PARTS)):
        doc.addPageTemplates([
            PageTemplate(id='part%d' % (i + 1),
                         frames=[Frame(22 * mm, 20 * mm, A4[0] - 44 * mm,
                                       A4[1] - 40 * mm, id='fp%d' % (i + 1))],
                         onPage=part_page(i)),
            PageTemplate(id='main%d' % (i + 1),
                         frames=[Frame(22 * mm, 20 * mm, A4[0] - 44 * mm,
                                       A4[1] - 40 * mm, id='fm%d' % (i + 1))],
                         onPage=main_page(i)),
        ])
    content_tiles.compose(globals())
    doc.multiBuild(story)
    print('wrote %s' % OUT)


if __name__ == '__main__':
    os.makedirs('docs', exist_ok=True)
    build()
