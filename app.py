from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm, cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, PageBreak, HRFlowable, KeepTogether)
from reportlab.platypus import Flowable
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle, Polygon, Path, Wedge
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.charts.piecharts import Pie
from reportlab.graphics import renderPDF
from reportlab.pdfgen import canvas as pdfcanvas
import io, math

# ─── COLOUR PALETTE ────────────────────────────────────────────────────────────
NAVY      = colors.HexColor('#0A1628')
TEAL      = colors.HexColor('#0D7377')
TEAL_LIGHT= colors.HexColor('#14A0A5')
CYAN      = colors.HexColor('#32C8CD')
CYAN_PALE = colors.HexColor('#E0F7FA')
GOLD      = colors.HexColor('#F4A300')
GOLD_LIGHT= colors.HexColor('#FFF3CD')
WHITE     = colors.white
GREY_DARK = colors.HexColor('#2D3748')
GREY_MID  = colors.HexColor('#718096')
GREY_LIGHT= colors.HexColor('#F7FAFC')
GREY_BG   = colors.HexColor('#EDF2F7')
RED_SOFT  = colors.HexColor('#E53E3E')
GREEN_SOFT= colors.HexColor('#38A169')
ORANGE    = colors.HexColor('#DD6B20')

W, H = A4   # 595.27 x 841.89 pt

# ─── PAGE TEMPLATE ─────────────────────────────────────────────────────────────
def make_header_footer(canvas, doc):
    canvas.saveState()
    # Top bar
    canvas.setFillColor(NAVY)
    canvas.rect(0, H - 28, W, 28, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(0, H - 31, W, 3, fill=1, stroke=0)
    canvas.setFont('Helvetica-Bold', 8)
    canvas.setFillColor(WHITE)
    canvas.drawString(20, H - 19, 'WATER POLLUTION & ITS TREATMENT')
    canvas.setFont('Helvetica', 7.5)
    canvas.drawRightString(W - 20, H - 19, 'A Comprehensive Case Study')

    # Bottom bar
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, W, 22, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(0, 22, W, 2, fill=1, stroke=0)
    canvas.setFont('Helvetica', 7)
    canvas.setFillColor(WHITE)
    canvas.drawString(20, 8, 'Environmental Studies | Academic Case Study')
    canvas.drawRightString(W - 20, 8, f'Page {doc.page}')
    canvas.restoreState()

def make_cover_page(canvas, doc):
    canvas.saveState()
    # Deep navy background
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, W, H, fill=1, stroke=0)

    # Decorative wave shapes at bottom
    p = canvas.beginPath()
    p.moveTo(0, 160)
    p.curveTo(W*0.25, 220, W*0.5, 100, W*0.75, 190)
    p.curveTo(W*0.88, 230, W, 180, W, 160)
    p.lineTo(W, 0); p.lineTo(0, 0); p.close()
    canvas.setFillColor(TEAL)
    canvas.drawPath(p, fill=1, stroke=0)

    p2 = canvas.beginPath()
    p2.moveTo(0, 100)
    p2.curveTo(W*0.3, 155, W*0.6, 60, W, 130)
    p2.lineTo(W, 0); p2.lineTo(0, 0); p2.close()
    canvas.setFillColor(colors.HexColor('#07585A'))
    canvas.drawPath(p2, fill=1, stroke=0)

    # Teal accent bar on left
    canvas.setFillColor(TEAL)
    canvas.rect(0, 0, 6, H, fill=1, stroke=0)
    canvas.setFillColor(CYAN)
    canvas.rect(6, 0, 3, H, fill=1, stroke=0)

    # Circular water drop icon
    cx, cy = W/2, H - 190
    # outer glow
    canvas.setFillColor(colors.HexColor('#1A3A5C'))
    canvas.circle(cx, cy, 72, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.circle(cx, cy, 62, fill=1, stroke=0)

    # Water drop shape
    drop_path = canvas.beginPath()
    drop_path.moveTo(cx, cy + 42)
    drop_path.curveTo(cx + 36, cy + 10, cx + 36, cy - 20, cx, cy - 38)
    drop_path.curveTo(cx - 36, cy - 20, cx - 36, cy + 10, cx, cy + 42)
    drop_path.close()
    canvas.setFillColor(WHITE)
    canvas.drawPath(drop_path, fill=1, stroke=0)

    # Wave inside drop
    canvas.setFillColor(CYAN)
    wp = canvas.beginPath()
    wp.moveTo(cx - 24, cy - 12)
    wp.curveTo(cx - 12, cy - 2, cx, cy - 18, cx + 12, cy - 8)
    wp.curveTo(cx + 20, cy - 2, cx + 24, cy - 10, cx + 24, cy - 10)
    wp.lineTo(cx + 24, cy - 38)
    wp.curveTo(cx, cy - 48, cx - 24, cy - 38, cx - 24, cy - 38)
    wp.close()
    canvas.drawPath(wp, fill=1, stroke=0)

    # Main title
    canvas.setFont('Helvetica-Bold', 34)
    canvas.setFillColor(WHITE)
    canvas.drawCentredString(W/2, H - 310, 'WATER POLLUTION')
    canvas.setFont('Helvetica-Bold', 28)
    canvas.setFillColor(CYAN)
    canvas.drawCentredString(W/2, H - 348, '& ITS TREATMENT')

    # Gold divider line
    canvas.setStrokeColor(GOLD)
    canvas.setLineWidth(2)
    canvas.line(W/2 - 110, H - 368, W/2 + 110, H - 368)

    # Subtitle
    canvas.setFont('Helvetica', 13)
    canvas.setFillColor(colors.HexColor('#A0C4FF'))
    canvas.drawCentredString(W/2, H - 390, 'A Comprehensive Case Study on Sources, Impacts & Solutions')

    # Tags row
    tags = ['Water Pollution', 'Treatment Technologies', 'SDG 6', 'Sustainability']
    tag_w = 105; tag_gap = 10; total = len(tags)*tag_w + (len(tags)-1)*tag_gap
    sx = (W - total)/2
    for i, tag in enumerate(tags):
        tx = sx + i*(tag_w + tag_gap)
        canvas.setFillColor(colors.HexColor('#1A3A5C'))
        canvas.roundRect(tx, H - 435, tag_w, 22, 6, fill=1, stroke=0)
        canvas.setFillColor(CYAN)
        canvas.setFont('Helvetica-Bold', 8)
        canvas.drawCentredString(tx + tag_w/2, H - 429, tag)

    # Stats boxes
    stats = [('2.2B', 'Without\nSafe Water'), ('3.4M', 'Annual\nDeaths'), ('275+', 'Polluted\nRivers'), ('<8%', 'Treated\nWastewater')]
    bw = 100; gap = 14; total_b = len(stats)*bw + (len(stats)-1)*gap
    bx = (W - total_b)/2
    for i, (val, lbl) in enumerate(stats):
        x = bx + i*(bw + gap); y = H - 560
        canvas.setFillColor(colors.HexColor('#0D2137'))
        canvas.roundRect(x, y, bw, 80, 8, fill=1, stroke=0)
        canvas.setStrokeColor(TEAL); canvas.setLineWidth(1)
        canvas.roundRect(x, y, bw, 80, 8, fill=0, stroke=1)
        canvas.setFont('Helvetica-Bold', 22)
        canvas.setFillColor(GOLD)
        canvas.drawCentredString(x + bw/2, y + 48, val)
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.HexColor('#A0C4FF'))
        for j, line in enumerate(lbl.split('\n')):
            canvas.drawCentredString(x + bw/2, y + 32 - j*13, line)

    # Author block
    canvas.setFillColor(colors.HexColor('#0D2137'))
    canvas.roundRect(60, 200, W - 120, 55, 8, fill=1, stroke=0)
    canvas.setStrokeColor(TEAL_LIGHT); canvas.setLineWidth(0.8)
    canvas.roundRect(60, 200, W - 120, 55, 8, fill=0, stroke=1)
    canvas.setFont('Helvetica-Bold', 10)
    canvas.setFillColor(WHITE)
    canvas.drawCentredString(W/2, 238, 'Environmental Studies | Academic Case Study | 2024–2025')
    canvas.setFont('Helvetica', 9)
    canvas.setFillColor(GREY_MID)
    canvas.drawCentredString(W/2, 218, 'Keywords: Water Pollution  •  Heavy Metals  •  Wastewater Treatment  •  SDG 6  •  Nanotechnology')
    canvas.restoreState()

# ─── CUSTOM FLOWABLES ───────────────────────────────────────────────────────────
class SectionHeader(Flowable):
    def __init__(self, number, title, subtitle=''):
        Flowable.__init__(self)
        self.number = number
        self.title = title
        self.subtitle = subtitle
        self.width = W - 80
        self.height = 58

    def draw(self):
        c = self.canv
        w = self.width
        # Background
        c.setFillColor(NAVY)
        c.roundRect(0, 0, w, self.height, 8, fill=1, stroke=0)
        # Teal left accent
        c.setFillColor(TEAL)
        c.roundRect(0, 0, 6, self.height, 4, fill=1, stroke=0)
        c.rect(3, 0, 3, self.height, fill=1, stroke=0)
        # Number circle
        c.setFillColor(GOLD)
        c.circle(36, self.height/2, 16, fill=1, stroke=0)
        c.setFont('Helvetica-Bold', 14)
        c.setFillColor(NAVY)
        c.drawCentredString(36, self.height/2 - 5, self.number)
        # Title
        c.setFont('Helvetica-Bold', 16)
        c.setFillColor(WHITE)
        c.drawString(62, self.height/2 + 4, self.title)
        if self.subtitle:
            c.setFont('Helvetica', 9)
            c.setFillColor(CYAN)
            c.drawString(62, self.height/2 - 12, self.subtitle)

class InfoBox(Flowable):
    def __init__(self, title, items, color=TEAL, width=None):
        Flowable.__init__(self)
        self.title = title
        self.items = items
        self.color = color
        self.box_width = width or (W - 80)
        self.height = 28 + len(items) * 22 + 10

    def draw(self):
        c = self.canv
        w = self.box_width
        c.setFillColor(GREY_LIGHT)
        c.roundRect(0, 0, w, self.height, 6, fill=1, stroke=0)
        c.setFillColor(self.color)
        c.roundRect(0, self.height - 28, w, 28, 6, fill=1, stroke=0)
        c.rect(0, self.height - 28, w, 14, fill=1, stroke=0)
        c.setFont('Helvetica-Bold', 10)
        c.setFillColor(WHITE)
        c.drawString(12, self.height - 19, self.title)
        for i, item in enumerate(self.items):
            y = self.height - 40 - i * 22
            c.setFillColor(self.color)
            c.circle(18, y + 4, 4, fill=1, stroke=0)
            c.setFont('Helvetica', 9)
            c.setFillColor(GREY_DARK)
            c.drawString(28, y, item)

class BarChartFlowable(Flowable):
    """Custom awareness bar chart"""
    def __init__(self):
        Flowable.__init__(self)
        self.width = W - 80
        self.height = 220

    def draw(self):
        c = self.canv
        w = self.width
        data = [
            ('Aware of Industrial Pollution', 78, TEAL),
            ('Willing to Adopt Solutions', 85, GREEN_SOFT),
            ('Access to Treated Water', 61, colors.HexColor('#3182CE')),
            ('Aware of Agricultural Runoff', 54, GOLD),
            ('Satisfied with Water Quality', 42, ORANGE),
            ('Aware of Treatment Methods', 38, RED_SOFT),
        ]
        # Background
        c.setFillColor(GREY_LIGHT)
        c.roundRect(0, 0, w, self.height, 6, fill=1, stroke=0)

        title_y = self.height - 20
        c.setFont('Helvetica-Bold', 11)
        c.setFillColor(NAVY)
        c.drawString(14, title_y, 'Community Awareness & Access Survey Results')

        bar_area_h = self.height - 50
        bar_h = (bar_area_h - 20) / len(data) 
        label_w = 195
        bar_max_w = w - label_w - 70

        for i, (label, pct, col) in enumerate(data):
            y = self.height - 46 - i * bar_h
            # Label
            c.setFont('Helvetica', 8)
            c.setFillColor(GREY_DARK)
            c.drawRightString(label_w, y + bar_h*0.35 - 2, label)
            # Bar background
            bx = label_w + 6
            c.setFillColor(GREY_BG)
            c.roundRect(bx, y + 2, bar_max_w, bar_h * 0.55, 3, fill=1, stroke=0)
            # Bar fill
            fill_w = bar_max_w * pct / 100
            c.setFillColor(col)
            c.roundRect(bx, y + 2, fill_w, bar_h * 0.55, 3, fill=1, stroke=0)
            # Percentage label
            c.setFont('Helvetica-Bold', 9)
            c.setFillColor(NAVY)
            c.drawString(bx + fill_w + 5, y + bar_h*0.35 - 2, f'{pct}%')

class ProcessFlowFlowable(Flowable):
    """Water treatment process flow diagram"""
    def __init__(self):
        Flowable.__init__(self)
        self.width = W - 80
        self.height = 130

    def draw(self):
        c = self.canv
        w = self.width
        steps = [
            ('1', 'Screening &\nSedimentation', NAVY),
            ('2', 'Coagulation\nFlocculation', TEAL),
            ('3', 'Biological\nTreatment', colors.HexColor('#2B6CB0')),
            ('4', 'Membrane\nFiltration', colors.HexColor('#6B46C1')),
            ('5', 'Disinfection\n& UV', GREEN_SOFT),
        ]
        bw = 88; gap = 14; total = len(steps)*bw + (len(steps)-1)*gap
        sx = (w - total)/2
        cy = 60

        for i, (num, label, col) in enumerate(steps):
            x = sx + i*(bw + gap)
            # Shadow
            c.setFillColor(colors.HexColor('#CBD5E0'))
            c.roundRect(x+3, cy - 35, bw, 70, 8, fill=1, stroke=0)
            # Box
            c.setFillColor(col)
            c.roundRect(x, cy - 38, bw, 70, 8, fill=1, stroke=0)
            # Number badge
            c.setFillColor(WHITE)
            c.circle(x + bw/2, cy + 22, 13, fill=1, stroke=0)
            c.setFont('Helvetica-Bold', 12)
            c.setFillColor(col)
            c.drawCentredString(x + bw/2, cy + 17, num)
            # Label
            c.setFont('Helvetica-Bold', 7.5)
            c.setFillColor(WHITE)
            for j, line in enumerate(label.split('\n')):
                c.drawCentredString(x + bw/2, cy - 5 - j*12, line)
            # Arrow
            if i < len(steps)-1:
                ax = x + bw + 3; ay = cy
                c.setStrokeColor(TEAL); c.setFillColor(TEAL); c.setLineWidth(2)
                c.line(ax, ay, ax + gap - 6, ay)
                # Arrowhead
                c.setFillColor(TEAL)
                pts = [ax + gap - 6, ay + 5, ax + gap, ay, ax + gap - 6, ay - 5]
                p = c.beginPath(); p.moveTo(pts[0], pts[1])
                p.lineTo(pts[2], pts[3]); p.lineTo(pts[4], pts[5]); p.close()
                c.drawPath(p, fill=1, stroke=0)

        # Labels below
        c.setFont('Helvetica', 7)
        c.setFillColor(GREY_MID)
        c.drawCentredString(w/2, 8, 'Standard Municipal Water Treatment Process Flow')

class PollutantRadarFlowable(Flowable):
    """Pollutant impact visualization as styled cards"""
    def __init__(self):
        Flowable.__init__(self)
        self.width = W - 80
        self.height = 150

    def draw(self):
        c = self.canv
        w = self.width
        pollutants = [
            ('Heavy Metals', 'HIGH', RED_SOFT, 'Industrial Discharge'),
            ('Pathogens', 'HIGH', RED_SOFT, 'Sewage / Waste'),
            ('Pesticides', 'HIGH', RED_SOFT, 'Farming'),
            ('Nitrates', 'MED', ORANGE, 'Agriculture Runoff'),
            ('Plastics', 'MED', ORANGE, 'Urban Waste'),
            ('Pharmaceuticals', 'MED', GOLD, 'Medical Waste'),
        ]
        cw = (w - 5*10) / 6
        for i, (name, level, col, src) in enumerate(pollutants):
            x = i * (cw + 10); y = 10
            c.setFillColor(GREY_LIGHT)
            c.roundRect(x, y, cw, self.height - 20, 6, fill=1, stroke=0)
            # Top color bar
            c.setFillColor(col)
            c.roundRect(x, y + self.height - 46, cw, 16, 4, fill=1, stroke=0)
            c.rect(x, y + self.height - 54, cw, 8, fill=1, stroke=0)
            c.setFont('Helvetica-Bold', 7)
            c.setFillColor(WHITE)
            c.drawCentredString(x + cw/2, y + self.height - 42, level)
            # Name
            c.setFont('Helvetica-Bold', 8)
            c.setFillColor(NAVY)
            c.drawCentredString(x + cw/2, y + self.height - 68, name)
            # Source
            c.setFont('Helvetica', 7)
            c.setFillColor(GREY_MID)
            for j, word_line in enumerate(src.split(' / ')):
                c.drawCentredString(x + cw/2, y + self.height - 85 - j*11, word_line)
            # Level indicator dots
            dot_colors = [col if k < (3 if level=='HIGH' else 2) else GREY_BG for k in range(3)]
            for k, dc in enumerate(dot_colors):
                c.setFillColor(dc)
                c.circle(x + cw/2 - 12 + k*12, y + 18, 5, fill=1, stroke=0)

class StrengthWeaknessFlowable(Flowable):
    def __init__(self):
        Flowable.__init__(self)
        self.width = W - 80
        self.height = 260

    def draw(self):
        c = self.canv
        w = self.width
        col_w = (w - 10) / 2

        strengths = [
            '85% community willingness to adopt improved water treatment solutions',
            'Jal Jeevan Mission improved piped water coverage significantly',
            'Growing urban awareness of industrial pollution sources',
            'Membrane & nano-filtration offer very high removal efficiency',
            'Decentralized systems (biosand, solar SODIS) show rural promise',
        ]
        weaknesses = [
            'Only 42% satisfied — significant service quality gaps remain',
            'Low treatment awareness (38%) limits community participation',
            'High costs of RO, AOP & nano-tech limit rural deployment',
            'Inadequate monitoring causes delayed contamination detection',
            'Policy gaps and weak enforcement of industrial discharge norms',
        ]

        for col_i, (title, items, col, icon) in enumerate([
            ('STRENGTHS', strengths, GREEN_SOFT, '✔'),
            ('WEAKNESSES', weaknesses, RED_SOFT, '✘'),
        ]):
            x = col_i * (col_w + 10)
            # Header
            c.setFillColor(col)
            c.roundRect(x, self.height - 36, col_w, 36, 6, fill=1, stroke=0)
            c.setFont('Helvetica-Bold', 12)
            c.setFillColor(WHITE)
            c.drawCentredString(x + col_w/2, self.height - 20, f'{icon}  {title}')
            # Items
            for i, item in enumerate(items):
                iy = self.height - 60 - i * 42
                c.setFillColor(GREY_LIGHT if i%2==0 else WHITE)
                c.roundRect(x, iy, col_w, 38, 4, fill=1, stroke=0)
                c.setFillColor(col)
                c.roundRect(x, iy, 4, 38, 2, fill=1, stroke=0)
                # Wrap text
                words = item.split()
                lines = []; cur = ''
                for w2 in words:
                    test = (cur+' '+w2).strip()
                    c.setFont('Helvetica', 7.5)
                    if c.stringWidth(test, 'Helvetica', 7.5) < col_w - 20:
                        cur = test
                    else:
                        lines.append(cur); cur = w2
                lines.append(cur)
                c.setFont('Helvetica', 7.5)
                c.setFillColor(GREY_DARK)
                for li, line in enumerate(lines[:3]):
                    c.drawString(x + 10, iy + 26 - li * 11, line)

# ─── STYLES ─────────────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

def style(name, **kw):
    base = styles.get(name) or styles['Normal']
    return ParagraphStyle(name+'_custom_'+str(id(kw)), parent=base, **kw)

title_style = style('Normal', fontSize=13, textColor=NAVY, fontName='Helvetica-Bold',
                    spaceAfter=6, spaceBefore=14)
body_style = style('Normal', fontSize=9.5, textColor=GREY_DARK, fontName='Helvetica',
                   leading=16, alignment=TA_JUSTIFY, spaceAfter=8)
caption_style = style('Normal', fontSize=8, textColor=GREY_MID, fontName='Helvetica',
                      alignment=TA_CENTER, spaceAfter=10)
kw_style = style('Normal', fontSize=8.5, textColor=TEAL, fontName='Helvetica-Bold',
                 alignment=TA_CENTER, spaceAfter=4)
ref_style = style('Normal', fontSize=8.5, textColor=GREY_DARK, fontName='Helvetica',
                  leading=14, spaceAfter=4, leftIndent=20, firstLineIndent=-20)
abstract_style = style('Normal', fontSize=9.5, textColor=GREY_DARK, fontName='Helvetica',
                       leading=16, alignment=TA_JUSTIFY, spaceAfter=8,
                       leftIndent=10, rightIndent=10)
bullet_style = style('Normal', fontSize=9.5, textColor=GREY_DARK, fontName='Helvetica',
                     leading=15, spaceAfter=4, leftIndent=16, firstLineIndent=-12)

def section_title(text):
    return Paragraph(text, style('Normal', fontSize=11, textColor=NAVY,
                                  fontName='Helvetica-Bold', spaceAfter=6, spaceBefore=10,
                                  borderPad=4))

def subheading(text):
    return Paragraph(text, style('Normal', fontSize=10, textColor=TEAL,
                                  fontName='Helvetica-Bold', spaceAfter=4, spaceBefore=8))

def body(text):
    return Paragraph(text, body_style)

def bullet(text):
    return Paragraph(f'<bullet>&bull;</bullet> {text}', bullet_style)

def spacer(h=8):
    return Spacer(1, h)

def divider(color=TEAL, thickness=1):
    return HRFlowable(width='100%', thickness=thickness, color=color, spaceAfter=8, spaceBefore=4)

# ─── TABLE HELPER ───────────────────────────────────────────────────────────────
def make_table(headers, rows, col_widths=None):
    data = [headers] + rows
    t = Table(data, colWidths=col_widths)
    n = len(rows)
    style_cmds = [
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('FONTNAME',   (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE',   (0,0), (-1,0), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [GREY_LIGHT, WHITE]),
        ('FONTNAME',   (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE',   (0,1), (-1,-1), 8.5),
        ('TEXTCOLOR',  (0,1), (-1,-1), GREY_DARK),
        ('ALIGN',      (0,0), (-1,-1), 'LEFT'),
        ('VALIGN',     (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING',(0,0),(-1,-1), 7),
        ('LEFTPADDING', (0,0),(-1,-1), 10),
        ('GRID',       (0,0), (-1,-1), 0.4, colors.HexColor('#CBD5E0')),
        ('ROWBACKGROUNDS', (0,0), (0,-1), []),
        ('BACKGROUND', (0,1), (0,-1), colors.HexColor('#EBF8FF')),
        ('FONTNAME',   (0,1), (0,-1), 'Helvetica-Bold'),
        ('TEXTCOLOR',  (0,1), (0,-1), TEAL),
        ('ROUNDEDCORNERS', [4,4,4,4]),
    ]
    t.setStyle(TableStyle(style_cmds))
    return t

# ─── BUILD PDF ──────────────────────────────────────────────────────────────────
output_path = '/mnt/user-data/outputs/Water_Pollution_Case_Study.pdf'

doc = SimpleDocTemplate(
    output_path, pagesize=A4,
    leftMargin=40, rightMargin=40, topMargin=50, bottomMargin=40,
    title='Water Pollution and Its Treatment — Case Study',
    author='Environmental Studies'
)

story = []

# ── COVER PAGE ──────────────────────────────────────────────────────────────────
story.append(PageBreak())  # triggers cover canvas

# ── ABSTRACT ────────────────────────────────────────────────────────────────────
story.append(SectionHeader('A', 'ABSTRACT', 'Overview of the Case Study'))
story.append(spacer(10))

# Abstract box
abs_data = [[Paragraph(
    'Water pollution has emerged as one of the most critical environmental challenges of the '
    '21st century, threatening ecosystems, public health, and sustainable development worldwide. '
    'This case study presents a comprehensive analysis of water pollution — its types, sources, '
    'health impacts, and the current state of treatment technologies. Through an extensive '
    'literature review and survey-based assessment, this work identifies major pollutants '
    'including heavy metals, biological contaminants, industrial effluents, and agricultural '
    'runoff. Treatment methodologies such as coagulation-flocculation, biological treatment, '
    'membrane filtration, advanced oxidation processes (AOPs), and nanotechnology-based '
    'approaches are evaluated for their strengths and limitations. The findings underscore the '
    'urgent need for integrated water management strategies, policy interventions, and public '
    'awareness. The conclusion calls for adoption of smart, sustainable, and cost-effective '
    'treatment systems to ensure universal access to safe drinking water in alignment with the '
    'United Nations Sustainable Development Goal 6 (SDG 6).', abstract_style)]]
abs_tbl = Table(abs_data, colWidths=[W-80])
abs_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), CYAN_PALE),
    ('LEFTPADDING', (0,0),(-1,-1), 16),
    ('RIGHTPADDING',(0,0),(-1,-1), 16),
    ('TOPPADDING',  (0,0),(-1,-1), 14),
    ('BOTTOMPADDING',(0,0),(-1,-1), 14),
    ('BOX', (0,0),(-1,-1), 1.5, TEAL),
    ('ROUNDEDCORNERS', [6,6,6,6]),
]))
story.append(abs_tbl)
story.append(spacer(8))
story.append(Paragraph('■ Keywords: Water Pollution · Treatment Technologies · Heavy Metals · Wastewater · SDG 6 · Nanotechnology', kw_style))
story.append(spacer(16))

# ── SECTION 1: INTRODUCTION ─────────────────────────────────────────────────────
story.append(SectionHeader('1', 'INTRODUCTION', 'Understanding the Global Water Crisis'))
story.append(spacer(10))

story.append(body(
    'Water is the most fundamental resource for life on Earth, covering approximately <b>71%</b> '
    'of the planet\'s surface. However, only <b>2.5%</b> of Earth\'s water is freshwater, and '
    'merely <b>0.3%</b> of that is accessible in rivers, lakes, and groundwater for human use. '
    'Despite this scarcity, rampant industrialization, urbanization, and agricultural expansion '
    'continue to degrade freshwater quality at an unprecedented rate.'
))

story.append(body(
    'Water pollution refers to the contamination of water bodies — including rivers, lakes, '
    'oceans, and groundwater — by harmful substances that alter the physical, chemical, or '
    'biological properties of water. The consequences extend beyond human health, disrupting '
    'aquatic biodiversity, food chains, and agricultural productivity. India, in particular, '
    'faces severe water pollution challenges: the <b>Central Pollution Control Board (CPCB)</b> '
    'has identified over <b>275 polluted river stretches</b> across the country.'
))

story.append(spacer(6))
story.append(subheading('Key Global Statistics on Water Pollution'))
story.append(spacer(4))

stat_headers = ['Global Indicator', 'Value / Status']
stat_rows = [
    ['People lacking safe drinking water',  '2.2 Billion'],
    ['Deaths annually from water-related diseases', '3.4 Million'],
    ['Rivers in India with critical pollution', '275+ Stretches'],
    ['Wastewater treated in developing nations', 'Less than 8%'],
    ['SDG 6 Target Year', '2030'],
]
story.append(make_table(stat_headers, stat_rows, [310, 175]))
story.append(Paragraph('Table 1: Key Global Statistics on Water Pollution', caption_style))
story.append(spacer(8))

story.append(body(
    'The primary objectives of this case study are to: (i) identify the major types and sources '
    'of water pollution; (ii) analyze the health and environmental impacts; (iii) evaluate '
    'current treatment technologies; and (iv) recommend integrated solutions for sustainable '
    'water quality management.'
))
story.append(PageBreak())

# ── SECTION 2: LITERATURE REVIEW ────────────────────────────────────────────────
story.append(SectionHeader('2', 'LITERATURE REVIEW', 'Scientific Insights on Water Pollution Research'))
story.append(spacer(10))

story.append(subheading('2.1 Types and Sources of Water Pollution'))
story.append(body(
    'Extensive research has classified water pollutants into several broad categories. '
    '<b>Physical pollutants</b> include suspended solids, turbidity, temperature alterations, '
    'and radioactive particles. <b>Chemical pollutants</b> encompass heavy metals (lead, mercury, '
    'arsenic, cadmium), pesticides, fertilizers, industrial solvents, and pharmaceutical '
    'residues. <b>Biological pollutants</b> consist of pathogenic microorganisms such as '
    'bacteria, viruses, protozoa, and helminths originating from sewage and animal waste.'
))

story.append(spacer(6))
story.append(subheading('Common Water Pollutants — Threat Level Overview'))
story.append(spacer(4))
story.append(PollutantRadarFlowable())
story.append(Paragraph('Figure 1: Pollutant Categories by Health Risk Level', caption_style))
story.append(spacer(8))

poll_headers = ['Type', 'Primary Source', 'Health Effect', 'Risk Level']
poll_rows = [
    ['Heavy Metals',    'Industrial Discharge', 'Neurological Damage',        'HIGH'],
    ['Pathogens',       'Sewage / Animal Waste','Cholera, Typhoid, Dysentery', 'HIGH'],
    ['Nitrates',        'Agriculture Runoff',   'Blue Baby Syndrome',          'MEDIUM'],
    ['Pesticides',      'Farming Practices',    'Cancer, Hormonal Disruption', 'HIGH'],
    ['Plastics',        'Urban Solid Waste',    'Endocrine Disruption',        'MEDIUM'],
    ['Pharmaceuticals', 'Medical Waste',        'Antibiotic Resistance',       'MEDIUM'],
]
story.append(make_table(poll_headers, poll_rows, [120, 140, 155, 70]))
story.append(Paragraph('Table 2: Common Water Pollutants, Sources, and Health Impacts', caption_style))
story.append(spacer(10))

story.append(subheading('2.2 Health and Environmental Impacts'))
story.append(body(
    '<b>WHO (2019)</b> estimates that 2.2 billion people worldwide lack access to safely managed '
    'drinking water. Studies by Schwarzenbach et al. (2010) established correlations between '
    'chemical water pollution and rising cancer rates in industrial zones. Research by '
    'Chatterjee & Chattopadhyay (2017) documented arsenic contamination in West Bengal '
    'groundwater, affecting over <b>26 million people</b>.'
))
story.append(body(
    'Environmental impacts include <b>eutrophication</b>, dead zones in water bodies, loss of '
    'aquatic biodiversity, and degradation of coral reef ecosystems due to nutrient loading '
    'and chemical runoff. Agricultural productivity is also severely impacted when irrigation '
    'water becomes contaminated with heavy metals and persistent organic pollutants (POPs).'
))

story.append(spacer(6))
story.append(subheading('2.3 Emerging Contaminants of Concern (CECs)'))
story.append(body(
    'Recent literature has highlighted the growing concern over <b>Emerging Contaminants of '
    'Concern (CECs)</b>, including microplastics, endocrine-disrupting compounds (EDCs), and '
    'antibiotic-resistant bacteria (ARBs). A landmark study by Thompson et al. (2004) first '
    'identified microplastics in marine environments; subsequent research by Eerkes-Medrano '
    '(2015) confirmed their widespread presence in freshwater systems, posing risks through '
    '<b>bioaccumulation</b> in the food chain. These contaminants are particularly alarming '
    'because conventional treatment methods are largely ineffective at removing them.'
))
story.append(PageBreak())

# ── SECTION 3: TREATMENT TECHNOLOGIES ──────────────────────────────────────────
story.append(SectionHeader('3', 'TREATMENT TECHNOLOGIES', 'Conventional to Advanced Water Purification Methods'))
story.append(spacer(10))

story.append(subheading('3.1 Water Treatment Process Flow'))
story.append(spacer(6))
story.append(ProcessFlowFlowable())
story.append(Paragraph('Figure 2: Standard Municipal Water Treatment Process (5-Stage)', caption_style))
story.append(spacer(10))

story.append(subheading('3.2 Conventional Treatment Methods'))
story.append(body(
    '<b>Coagulation and Flocculation:</b> Chemicals such as alum (aluminium sulfate) are added '
    'to water to neutralize the negative charges of colloidal particles, causing them to '
    'clump together (floc). Sedimentation then removes these flocs. This method is effective '
    'for turbidity removal but has limited efficacy against dissolved chemical pollutants.'
))
story.append(body(
    '<b>Biological Treatment:</b> Activated sludge processes, trickling filters, and constructed '
    'wetlands utilize microbial communities to decompose organic matter. These are cost-effective '
    'for BOD (Biochemical Oxygen Demand) reduction but require controlled conditions and '
    'skilled management.'
))
story.append(body(
    '<b>Chlorination:</b> The most widely used disinfection method globally, chlorination '
    'effectively eliminates pathogens. However, it produces harmful disinfection by-products '
    '(DBPs) such as trihalomethanes (THMs), which are carcinogenic at elevated concentrations.'
))

story.append(spacer(6))
story.append(subheading('3.3 Advanced Treatment Technologies'))
story.append(spacer(4))

tech_headers = ['Technology', 'Operating Principle', 'Efficiency', 'Cost']
tech_rows = [
    ['Reverse Osmosis (RO)',  'Pressure-driven membrane separation', '99%+ TDS removal',     'High'],
    ['UV Disinfection',       'UV-C light irradiation (254 nm)',     '99.9% pathogen kill',  'Medium'],
    ['Advanced Oxidation (AOP)','OH• radical generation',           'Micropollutant removal','High'],
    ['Nanotechnology',        'Nano-adsorbents / photocatalysis',    'Heavy metal removal',   'Very High'],
    ['Electrocoagulation',    'Electrical coagulation process',      'Industrial effluents',  'Medium'],
    ['Biochar Filtration',    'Adsorption on porous carbon matrix',  'Pesticide & dye removal','Low'],
]
story.append(make_table(tech_headers, tech_rows, [130, 165, 140, 50]))
story.append(Paragraph('Table 3: Comparison of Advanced Water Treatment Technologies', caption_style))
story.append(PageBreak())

# ── SECTION 4: SURVEY OUTCOME ───────────────────────────────────────────────────
story.append(SectionHeader('4', 'SURVEY OUTCOME', 'Strengths & Weaknesses — Field Assessment'))
story.append(spacer(10))

story.append(subheading('4.1 Survey Methodology'))
story.append(body(
    'A structured survey was conducted among <b>150 respondents</b> across urban, semi-urban, '
    'and rural regions to assess public awareness, treatment efficacy, and perceived water '
    'quality. Respondents comprised <b>30% industrial workers</b>, <b>40% agricultural '
    'community members</b>, <b>20% urban residents</b>, and <b>10% water treatment plant '
    'operators</b>. The survey covered awareness of pollution sources, access to clean water, '
    'and satisfaction levels with existing treatment systems.'
))

story.append(spacer(6))
story.append(subheading('Survey Results — Community Awareness & Access'))
story.append(spacer(4))
story.append(BarChartFlowable())
story.append(Paragraph('Figure 3: Survey Results on Community Awareness and Water Access (n=150)', caption_style))
story.append(spacer(12))

story.append(subheading('4.2 & 4.3 Strengths and Weaknesses Identified'))
story.append(spacer(6))
story.append(StrengthWeaknessFlowable())
story.append(spacer(4))
story.append(Paragraph('Figure 4: Field Assessment — Strengths vs Weaknesses Matrix', caption_style))
story.append(PageBreak())

# ── SECTION 5: CONCLUSION ───────────────────────────────────────────────────────
story.append(SectionHeader('5', 'CONCLUSION', 'Summary, Key Findings & Strategic Recommendations'))
story.append(spacer(10))

story.append(body(
    'Water pollution is a multidimensional crisis requiring immediate, integrated, and '
    'sustained action from governments, industries, communities, and scientific researchers. '
    'This case study has demonstrated that while significant progress has been made in water '
    'treatment technology — from conventional sedimentation and chlorination to cutting-edge '
    '<b>nanotechnology</b> and <b>advanced oxidation processes</b> — critical gaps persist '
    'in access, affordability, and policy enforcement.'
))
story.append(body(
    'The survey outcomes reinforce the urgent need for <b>community education</b>, investment '
    'in decentralized treatment infrastructure, and strict enforcement of industrial discharge '
    'standards. Nanotechnology-based solutions and smart <b>IoT-enabled water quality '
    'monitoring</b> offer promising pathways for next-generation water management systems.'
))

story.append(spacer(8))
story.append(subheading('Strategic Recommendations'))
story.append(spacer(4))

recs = [
    ('Policy',       'Adopt zero-liquid discharge (ZLD) policies for all major industries'),
    ('Infrastructure','Invest in decentralized, low-cost treatment systems for rural communities'),
    ('Technology',   'Strengthen water quality monitoring with real-time IoT sensor networks'),
    ('Education',    'Mandate water pollution education in school and community curricula'),
    ('Research',     'Promote R&D in nanotechnology-based and bio-based treatment materials'),
]
rec_data = [[
    Paragraph(f'<b>{cat}</b>', style('Normal', fontSize=9, textColor=WHITE, fontName='Helvetica-Bold', alignment=TA_CENTER)),
    Paragraph(txt, style('Normal', fontSize=9, textColor=GREY_DARK, fontName='Helvetica', leading=13))
] for cat, txt in recs]

rec_tbl = Table(rec_data, colWidths=[90, 395])
rec_style = TableStyle([
    ('ROWBACKGROUNDS', (0,0), (-1,-1), [TEAL, NAVY, TEAL, NAVY, TEAL]),
    ('TEXTCOLOR',      (0,0), (0,-1), WHITE),
    ('BACKGROUND',     (1,0), (1,-1), colors.white),
    ('ROWBACKGROUNDS', (1,0), (1,-1), [GREY_LIGHT, WHITE, GREY_LIGHT, WHITE, GREY_LIGHT]),
    ('FONTNAME',       (0,0), (-1,-1), 'Helvetica'),
    ('FONTSIZE',       (0,0), (-1,-1), 9),
    ('ALIGN',          (0,0), (0,-1), 'CENTER'),
    ('VALIGN',         (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING',     (0,0), (-1,-1), 9),
    ('BOTTOMPADDING',  (0,0), (-1,-1), 9),
    ('LEFTPADDING',    (0,0), (-1,-1), 10),
    ('GRID',           (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E0')),
])
rec_tbl.setStyle(rec_style)
story.append(rec_tbl)
story.append(spacer(16))

# SDG box
sdg_data = [[Paragraph(
    '<b>🌊 United Nations SDG 6 — Clean Water and Sanitation</b><br/>'
    'This case study directly contributes to the discourse around SDG 6, which calls for '
    'universal and equitable access to safe and affordable drinking water for all by 2030. '
    'Achieving this goal demands a concerted global effort integrating technology, policy, '
    'investment, and community engagement.',
    style('Normal', fontSize=9.5, textColor=NAVY, fontName='Helvetica', leading=15))]]
sdg_tbl = Table(sdg_data, colWidths=[W-80])
sdg_tbl.setStyle(TableStyle([
    ('BACKGROUND',    (0,0),(-1,-1), GOLD_LIGHT),
    ('LEFTPADDING',   (0,0),(-1,-1), 14),
    ('RIGHTPADDING',  (0,0),(-1,-1), 14),
    ('TOPPADDING',    (0,0),(-1,-1), 12),
    ('BOTTOMPADDING', (0,0),(-1,-1), 12),
    ('BOX', (0,0),(-1,-1), 2, GOLD),
    ('ROUNDEDCORNERS',[6,6,6,6]),
]))
story.append(sdg_tbl)
story.append(PageBreak())

# ── SECTION 6: REFERENCES ───────────────────────────────────────────────────────
story.append(SectionHeader('6', 'REFERENCES', 'Cited Works & Bibliography'))
story.append(spacer(10))

refs = [
    'WHO (2019). <i>Drinking-water Key Facts.</i> World Health Organization, Geneva.',
    'CPCB (2022). <i>Annual Report on River Pollution in India.</i> Central Pollution Control Board, New Delhi.',
    'Schwarzenbach, R.P. et al. (2010). Global Water Pollution and Human Health. <i>Annual Review of Environment and Resources,</i> 35, 109–136.',
    'Thompson, R.C. et al. (2004). Lost at Sea: Where is all the Plastic? <i>Science,</i> 304(5672), 838.',
    'Chatterjee, A. & Chattopadhyay, S. (2017). Arsenic Contamination in Groundwater: West Bengal, India. <i>Environmental Science & Technology,</i> 51(4).',
    'Eerkes-Medrano, D. et al. (2015). Microplastics in Freshwater Systems. <i>Water Research,</i> 75, 63–82.',
    'Shannon, M.A. et al. (2008). Science and Technology for Water Purification. <i>Nature,</i> 452, 301–310.',
    'Qu, X. et al. (2013). Nanotechnology for a Safe and Sustainable Water Supply. <i>Accounts of Chemical Research,</i> 46(3), 834–843.',
    'MoJS (2022). <i>Jal Jeevan Mission Progress Report.</i> Ministry of Jal Shakti, Government of India.',
    'Crittenden, J.C. et al. (2012). <i>MWH\'s Water Treatment: Principles and Design</i> (3rd Ed.). John Wiley & Sons.',
]
for i, ref in enumerate(refs, 1):
    ref_para = Paragraph(f'[{i}]  {ref}',
        style('Normal', fontSize=8.5, textColor=GREY_DARK, fontName='Helvetica',
              leading=14, spaceAfter=5, leftIndent=24, firstLineIndent=-24))
    story.append(ref_para)

story.append(spacer(20))
# End note
end_data = [[Paragraph(
    'End of Case Study  |  Water Pollution &amp; Its Treatment  |  Environmental Studies 2024–2025',
    style('Normal', fontSize=8, textColor=GREY_MID, fontName='Helvetica', alignment=TA_CENTER))]]
end_tbl = Table(end_data, colWidths=[W-80])
end_tbl.setStyle(TableStyle([
    ('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8),
    ('BOX',(0,0),(-1,-1),0.5,GREY_MID),
]))
story.append(end_tbl)

# ─── RENDER ──────────────────────────────────────────────────────────────────────
page_counter = [0]

def on_page(canvas, doc):
    page_counter[0] += 1
    if doc.page == 1:
        make_cover_page(canvas, doc)
    else:
        make_header_footer(canvas, doc)

doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print('PDF created successfully at:', output_path)