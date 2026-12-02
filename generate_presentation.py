import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# ==============================================================================
# COLOR PALETTES (Vibrant, Capable Colors with Rich Backgrounds)
# ==============================================================================

# Core Brand Colors
COLOR_WHITE         = RGBColor(255, 255, 255)
COLOR_TEXT_LIGHT    = RGBColor(241, 245, 249)  # #F1F5F9 - Ultra clear white-slate
COLOR_TEXT_MUTED    = RGBColor(203, 213, 225)  # #CBD5E1 - Light silver gray
COLOR_GOLD          = RGBColor(251, 191, 36)   # #FBBF24 - Warm Amber / Food Gold
COLOR_GOLD_DARK     = RGBColor(217, 119, 6)    # #D97706 - Deep Gold
COLOR_EMERALD       = RGBColor(52, 211, 153)   # #34D399 - Vivid Emerald Mint
COLOR_EMERALD_DEEP  = RGBColor(16, 185, 129)   # #10B981 - Primary Brand Emerald
COLOR_CYAN          = RGBColor(56, 189, 248)   # #38BDF8 - Electric Sky Cyan
COLOR_BLUE          = RGBColor(96, 165, 250)   # #60A5FA - Royal Light Blue
COLOR_PURPLE        = RGBColor(192, 132, 252)  # #C084FC - Vivid Lavender Purple
COLOR_ROSE          = RGBColor(251, 113, 133)  # #FB7185 - Coral Rose Alert
COLOR_RED           = RGBColor(239, 68, 68)    # #EF4444 - Vivid Red

# Thematic Background Colors for Slides & Cards
THEME_EMERALD_BG    = RGBColor(7, 26, 18)      # #071A12 - Deep Forest Jade
THEME_EMERALD_CARD  = RGBColor(14, 45, 32)     # #0E2D20 - Rich Emerald Card
THEME_EMERALD_LINE  = RGBColor(24, 75, 54)     # #184B36 - Emerald Card Border

THEME_NAVY_BG       = RGBColor(10, 15, 29)     # #0A0F1D - Midnight Deep Navy
THEME_NAVY_CARD     = RGBColor(20, 30, 51)     # #141E33 - Rich Navy Slate Card
THEME_NAVY_LINE     = RGBColor(37, 56, 92)     # #25385C - Navy Border

THEME_INDIGO_BG     = RGBColor(13, 12, 29)     # #0D0C1D - Twilight Deep Indigo
THEME_INDIGO_CARD   = RGBColor(26, 24, 56)     # #1A1838 - Rich Royal Violet Card
THEME_INDIGO_LINE   = RGBColor(50, 46, 99)     # #322E63 - Indigo Border

THEME_PLUM_BG       = RGBColor(22, 11, 18)     # #160B12 - Midnight Deep Plum
THEME_PLUM_CARD     = RGBColor(35, 18, 29)     # #23121D - Dark Plum Card
THEME_PLUM_LINE     = RGBColor(74, 38, 61)     # #4A263D - Plum Border

THEME_MATRIX_BG     = RGBColor(9, 17, 14)      # #09110E - Deep Matrix Charcoal
THEME_MATRIX_CARD   = RGBColor(19, 34, 28)     # #13221C - Cyber Slate Card
THEME_MATRIX_LINE   = RGBColor(34, 69, 56)     # #224538 - Matrix Border

LOGO_PATH = os.path.abspath('src/FoodBridge.Web/wwwroot/android-chrome-192x192.png')

# ==============================================================================
# HELPER FUNCTIONS WITH LARGER SIZES & CAPABLE BACKGROUNDS
# ==============================================================================

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def set_slide_bg(slide, bg_color):
    """Draws a full-slide rectangle as background with capable solid color."""
    bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = bg_color
    bg_shape.line.fill.background()
    return bg_shape

def add_header(slide, category_text, title_text, subtitle_text, pill_bg=None, pill_text_col=COLOR_EMERALD, pill_border_col=None):
    """Adds a prominent header with large typography and colored breadcrumb badge."""
    # Category Pill
    pill_w = Inches(3.6)
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.35), pill_w, Inches(0.38))
    pill.fill.solid()
    pill.fill.fore_color.rgb = pill_bg if pill_bg else RGBColor(18, 48, 35)
    if pill_border_col:
        pill.line.color.rgb = pill_border_col
        pill.line.width = Pt(1.5)
    else:
        pill.line.color.rgb = pill_text_col
        pill.line.width = Pt(1.2)
    
    tf_pill = pill.text_frame
    tf_pill.word_wrap = True
    p_pill = tf_pill.paragraphs[0]
    p_pill.text = category_text.upper()
    p_pill.font.size = Pt(11)
    p_pill.font.bold = True
    p_pill.font.color.rgb = pill_text_col
    p_pill.alignment = PP_ALIGN.CENTER
    
    # Title & Subtitle box with larger fonts
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.78), Inches(11.733), Inches(1.15))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = Inches(0.02)
    tf.margin_left = Inches(0)
    tf.margin_bottom = Inches(0)
    
    # Main Title - Large 28pt bold
    p_title = tf.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(28)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_WHITE
    
    # Subtitle - Larger 14pt
    p_sub = tf.add_paragraph()
    p_sub.text = subtitle_text
    p_sub.font.size = Pt(13.5)
    p_sub.font.color.rgb = COLOR_TEXT_MUTED

def add_footer(slide, current_slide, total_slides=22, accent_color=COLOR_EMERALD):
    """Adds a standard bottom footer with slide number and project title."""
    # Footer line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.02), Inches(11.733), Inches(0.018))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(40, 55, 75)
    line.line.fill.background()
    
    # Left Metadata
    tb_left = slide.shapes.add_textbox(Inches(0.8), Inches(7.06), Inches(7.5), Inches(0.35))
    tf_l = tb_left.text_frame
    tf_l.margin_left = Inches(0)
    tf_l.margin_top = Inches(0)
    p_l = tf_l.paragraphs[0]
    p_l.text = "FoodBridge Platform • Digital Egypt Pioneers Initiative (DEPI) Graduation Project"
    p_l.font.size = Pt(10)
    p_l.font.color.rgb = COLOR_TEXT_MUTED
    
    # Right Slide Number
    tb_right = slide.shapes.add_textbox(Inches(10.033), Inches(7.06), Inches(2.5), Inches(0.35))
    tf_r = tb_right.text_frame
    tf_r.margin_right = Inches(0)
    tf_r.margin_top = Inches(0)
    p_r = tf_r.paragraphs[0]
    p_r.text = f"Slide {current_slide:02d} of {total_slides:02d}"
    p_r.alignment = PP_ALIGN.RIGHT
    p_r.font.size = Pt(10)
    p_r.font.bold = True
    p_r.font.color.rgb = accent_color

def add_card(slide, left, top, width, height, bg_color=THEME_NAVY_CARD, border_color=THEME_NAVY_LINE, top_accent_color=None, border_width=Pt(1.5)):
    """Creates a card container shape with rich background color and optional top accent stripe."""
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = border_width
    else:
        card.line.fill.background()
    
    if top_accent_color:
        accent = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.1))
        accent.fill.solid()
        accent.fill.fore_color.rgb = top_accent_color
        accent.line.fill.background()
        
    return card

def add_bullet_list_large(text_frame, items, font_size=12.5, text_color=COLOR_TEXT_LIGHT, header_color=COLOR_GOLD, space_after=Pt(7)):
    """Appends clean structured bullet points with larger fonts and capable contrast colors."""
    for idx, (title, desc) in enumerate(items):
        p = text_frame.add_paragraph() if (idx > 0 or len(text_frame.paragraphs[0].text) > 0) else text_frame.paragraphs[0]
        p.space_after = space_after
        p.font.size = Pt(font_size)
        
        # Bullet symbol
        run_bullet = p.add_run()
        run_bullet.text = "▪ "
        run_bullet.font.bold = True
        run_bullet.font.color.rgb = header_color
        
        if title:
            run_title = p.add_run()
            run_title.text = title + ": "
            run_title.font.bold = True
            run_title.font.size = Pt(font_size + 0.5)
            run_title.font.color.rgb = header_color
            
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(font_size)
        run_desc.font.color.rgb = text_color

# ==============================================================================
# SLIDE BUILDERS (22 SLIDES WITH LARGER SIZES & CAPABLE BACKGROUNDS)
# ==============================================================================

def build_slide_1_title(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_EMERALD_BG)
    
    # Left decorative accent bar
    accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(0.15), Inches(4.2))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = COLOR_EMERALD
    accent_bar.line.fill.background()
    
    # Top Tag
    tb_tag = slide.shapes.add_textbox(Inches(1.2), Inches(1.4), Inches(10.5), Inches(0.45))
    p_tag = tb_tag.text_frame.paragraphs[0]
    p_tag.text = "DIGITAL EGYPT PIONEERS INITIATIVE (DEPI) • GRADUATION CAPSTONE PROJECT"
    p_tag.font.size = Pt(13)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_GOLD
    
    # Main Title - Huge 48pt bold
    tb_title = slide.shapes.add_textbox(Inches(1.2), Inches(1.85), Inches(10.5), Inches(1.3))
    p_t = tb_title.text_frame.paragraphs[0]
    p_t.text = "FoodBridge Platform"
    p_t.font.size = Pt(48)
    p_t.font.bold = True
    p_t.font.color.rgb = COLOR_WHITE
    
    # Subtitle - 20pt
    tb_sub = slide.shapes.add_textbox(Inches(1.2), Inches(3.2), Inches(10.5), Inches(0.7))
    p_s = tb_sub.text_frame.paragraphs[0]
    p_s.text = "Enterprise Food Surplus Management & Charity Redistribution System"
    p_s.font.size = Pt(20)
    p_s.font.bold = True
    p_s.font.color.rgb = COLOR_EMERALD
    
    # Core Architecture Pill Badges with larger text
    badges = [
        (".NET 10 (C# 13)", COLOR_CYAN),
        ("Clean Architecture", COLOR_EMERALD),
        ("EF Core 10 & SQL Server", COLOR_ROSE),
        ("SignalR Real-Time", COLOR_GOLD),
        ("Optimistic Concurrency", COLOR_PURPLE),
        ("Tailwind CSS & Leaflet.js", COLOR_BLUE)
    ]
    
    b_left = Inches(1.2)
    b_top = Inches(4.1)
    for b_text, b_col in badges:
        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, b_left, b_top, Inches(1.85), Inches(0.45))
        pill.fill.solid()
        pill.fill.fore_color.rgb = RGBColor(16, 50, 36)
        pill.line.color.rgb = b_col
        pill.line.width = Pt(1.5)
        p = pill.text_frame.paragraphs[0]
        p.text = b_text
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.alignment = PP_ALIGN.CENTER
        b_left += Inches(1.95)
        
    # Project Metadata Box (Bottom)
    meta_box = add_card(slide, Inches(1.2), Inches(4.85), Inches(11.0), Inches(1.75), bg_color=THEME_EMERALD_CARD, border_color=COLOR_EMERALD_DEEP)
    tb_meta = slide.shapes.add_textbox(Inches(1.45), Inches(4.95), Inches(10.5), Inches(1.55))
    tf_m = tb_meta.text_frame
    tf_m.word_wrap = True
    
    p1 = tf_m.paragraphs[0]
    p1.text = "Engineering Scope: "
    p1.font.bold = True
    p1.font.size = Pt(13)
    p1.font.color.rgb = COLOR_GOLD
    r1 = p1.add_run()
    r1.text = "Complete Enterprise Software Lifecycle — Requirements Analysis, Clean Architecture, Database Concurrency Tokens, Real-Time WebSockets, 100% Test Automation, and Live Maintenance Governance."
    r1.font.bold = False
    r1.font.color.rgb = COLOR_TEXT_LIGHT
    
    p2 = tf_m.add_paragraph()
    p2.text = "Lead Author: AOPS Team  |  Evaluation: DEPI Graduation Committee  |  Release: v3.0 Production Build  |  Year: 2026"
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(8)
    
    # Add Logo if present
    if os.path.exists(LOGO_PATH):
        try:
            slide.shapes.add_picture(LOGO_PATH, Inches(11.1), Inches(1.6), width=Inches(1.5))
        except Exception:
            pass

def build_slide_2_agenda(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "Lifecycle Roadmap", "Executive Summary & Lifecycle Roadmap", "Complete progression of the FoodBridge enterprise system from requirements to operations", pill_bg=RGBColor(20, 35, 60), pill_text_col=COLOR_CYAN)
    add_footer(slide, 2, accent_color=COLOR_CYAN)
    
    # 6 Lifecycle Step Cards across two rows (3 cards each) with larger sizes & distinct colors
    phases = [
        ("01. Requirements Engineering", "Problem Domain & Specifications", [
            ("Problem in Egypt", "Massive commercial food waste vs. charity resource shortages."),
            ("Stakeholders", "Commercial Donors, Verified Charities, Platform Admins."),
            ("Specifications", "KYC onboarding, concurrency rules, real-time push, sub-200ms latency.")
        ], COLOR_EMERALD, Inches(0.8), Inches(2.0)),
        
        ("02. System Analysis & Modeling", "Workflows & State Machines", [
            ("Use Case Modeling", "Full actor interactions for Donors, Charities, and Operations."),
            ("State Machines", "FoodListing & Reservation states with auto-healing fallback."),
            ("Domain Entities", "Pure domain models completely decoupled from frameworks.")
        ], COLOR_CYAN, Inches(4.75), Inches(2.0)),
        
        ("03. Architecture & System Design", "Clean Architecture & ERD", [
            ("Clean Architecture", "4 concentric decoupled layers (Domain, App, Infra, Web)."),
            ("Database ERD", "Optimistic concurrency tokens (RowVersion) & unique indexes."),
            ("Modular Frontend", "12 decoupled ES6 JavaScript modules with zero bundle lag.")
        ], COLOR_PURPLE, Inches(8.7), Inches(2.0)),
        
        ("04. Implementation & Key Features", "Enterprise Capabilities & UX", [
            ("Real-Time SignalR", "WebSockets push for listings, approvals, and maintenance."),
            ("Geospatial Map", "Interactive Egypt coverage across 7 strategic distribution hubs."),
            ("Background Workers", "Automated expiration sweeps and 2-hour pickup reminders.")
        ], COLOR_GOLD, Inches(0.8), Inches(4.5)),
        
        ("05. Quality Assurance & Testing", "Verification & Zero Defect", [
            ("Testing Pyramid", "Unit, integration, and race-condition concurrency tests."),
            ("17/17 Passed", "100% automated test suite passing in sub-second execution."),
            ("Harnesses", "PowerShell scripts and CI-ready automated regression tests.")
        ], RGBColor(34, 197, 94), Inches(4.75), Inches(4.5)),
        
        ("06. Operations & Maintenance", "Governance & Evolution", [
            ("Maintenance Mode", "Real-time WebSocket session eviction and admin bypass."),
            ("Self-Healing Engine", "Automated listing recovery on cancellation; audit trails."),
            ("Future Roadmap", "AI shelf-life predictions, IoT cold-chain, delivery fleets.")
        ], COLOR_ROSE, Inches(8.7), Inches(4.5))
    ]
    
    card_w = Inches(3.8)
    card_h = Inches(2.3)
    
    for title, subtitle, bullets, accent_col, left, top in phases:
        add_card(slide, left, top, card_w, card_h, bg_color=THEME_NAVY_CARD, border_color=accent_col, top_accent_color=accent_col)
        
        tb = slide.shapes.add_textbox(left + Inches(0.18), top + Inches(0.15), card_w - Inches(0.36), card_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_WHITE
        
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = accent_col
        p_sub.space_after = Pt(6)
        
        add_bullet_list_large(tf, bullets, font_size=10.5, header_color=COLOR_WHITE, text_color=COLOR_TEXT_LIGHT, space_after=Pt(3))

def build_slide_3_problem(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_PLUM_BG)
    add_header(slide, "Problem Domain & Context", "The Food Waste & Insecurity Crisis in Egypt", "Investigating the severe societal and environmental challenges that motivated FoodBridge", pill_bg=RGBColor(50, 20, 35), pill_text_col=COLOR_ROSE)
    add_footer(slide, 3, accent_color=COLOR_ROSE)
    
    col_w = Inches(3.75)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    cards_data = [
        ("🛑 Extreme Food Waste", COLOR_ROSE, [
            ("Commercial Overproduction", "Hotels, restaurants, bakeries, and events across Cairo, Alexandria, and Delta generate tons of surplus food daily."),
            ("Landfill Disposal", "High-quality, freshly prepared meals are routinely discarded into landfills due to lack of immediate redistribution channels."),
            ("Economic Loss", "Billions of Egyptian Pounds (EGP) are lost annually in discarded agricultural produce, livestock, and kitchen resources.")
        ], "Over 73 kg of food wasted per capita annually in Egyptian cities."),
        
        ("🌍 Environmental Crisis", COLOR_GOLD, [
            ("Potent Methane Gas", "Decomposing food in landfills emits methane (CH₄), 28x more potent than CO₂ in accelerating atmospheric warming."),
            ("Resource Waste", "Every wasted meal discards Nile irrigation water, subsidized electricity, and logistics carbon footprint."),
            ("Landfill Saturation", "Urban dumpsites in Cairo and Giza are overwhelmed by organic waste, driving public health hazards.")
        ], "Food waste generates ~8-10% of total global greenhouse emissions."),
        
        ("🤝 Charity Resource Gap", COLOR_EMERALD, [
            ("Visibility Deficit", "Legitimate food banks, orphanages, and shelters face unpredictable supplies and zero real-time donor visibility."),
            ("The Spoilage Clock", "Cooked meals spoil within 4-6 hours. Slow phone calls and manual coordination cause food to spoil before pickup."),
            ("Verification Barrier", "Donors fear food safety liability, while charities lack guarantees that meals are hygienic and allergen-safe.")
        ], "Hours of manual delay turn nutritious meals into landfill waste.")
    ]
    
    for idx, (title, accent, bullets, takeaway) in enumerate(cards_data):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_PLUM_CARD, border_color=accent, top_accent_color=accent)
        
        tb = slide.shapes.add_textbox(l + Inches(0.2), Inches(2.15), col_w - Inches(0.4), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_WHITE
        p_t.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=12, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(7))
        
        # Takeaway callout box with larger text
        callout = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l + Inches(0.2), Inches(5.8), col_w - Inches(0.4), Inches(0.75))
        callout.fill.solid()
        callout.fill.fore_color.rgb = RGBColor(55, 25, 42)
        callout.line.color.rgb = accent
        callout.line.width = Pt(1.5)
        p_c = callout.text_frame.paragraphs[0]
        p_c.text = "Key Takeaway: " + takeaway
        p_c.font.size = Pt(10.5)
        p_c.font.bold = True
        p_c.font.color.rgb = COLOR_WHITE
        p_c.alignment = PP_ALIGN.CENTER

def build_slide_4_objectives(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_EMERALD_BG)
    add_header(slide, "Vision & Strategic Alignment", "Project Objectives & Global SDGs Alignment", "Framing FoodBridge within the UN Sustainable Development Goals and Egypt Vision 2030", pill_bg=RGBColor(16, 50, 36), pill_text_col=COLOR_GOLD)
    add_footer(slide, 4, accent_color=COLOR_GOLD)
    
    # Left side: Core Strategic Objectives
    add_card(slide, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.75), bg_color=THEME_EMERALD_CARD, border_color=COLOR_EMERALD, top_accent_color=COLOR_EMERALD)
    tb_l = slide.shapes.add_textbox(Inches(1.05), Inches(2.15), Inches(5.1), Inches(4.4))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0)
    tf_l.margin_top = Inches(0)
    
    p_lt = tf_l.paragraphs[0]
    p_lt.text = "🎯 Core Engineering Objectives"
    p_lt.font.size = Pt(18)
    p_lt.font.bold = True
    p_lt.font.color.rgb = COLOR_WHITE
    p_lt.space_after = Pt(10)
    
    obj_bullets = [
        ("Instant Real-Time Matching", "Connect commercial food donors with nearby verified charities within minutes of meal availability."),
        ("Concurrency-Safe Logistics", "Eliminate double-booking conflicts via atomic database reservation locks so no charity arrives to an empty kitchen."),
        ("End-to-End Traceability", "Track surplus batches from initial packaging through pickup confirmation, allergen warnings, and mutual reviews."),
        ("Automated Platform Self-Healing", "Re-list food automatically if an accepted charity cancels, preventing meals from spoiling."),
        ("Environmental Impact Accounting", "Compute rescued food weight (kg), meal equivalents, and carbon offsets strictly from completed handovers.")
    ]
    add_bullet_list_large(tf_l, obj_bullets, font_size=12, header_color=COLOR_GOLD, text_color=COLOR_TEXT_LIGHT, space_after=Pt(7))
    
    # Right side: UN SDGs & Egypt Vision 2030 (4 stacked cards)
    right_cards = [
        ("🌱 SDG 2: Zero Hunger", COLOR_GOLD, "Ensure vulnerable populations and community shelters gain reliable access to high-nutrition surplus meals from leading food establishments."),
        ("♻️ SDG 12: Responsible Consumption", COLOR_EMERALD, "Divert edible food from commercial waste streams into humanitarian relief, cutting institutional waste at the source."),
        ("🌍 SDG 13: Climate Action", COLOR_CYAN, "Mitigate greenhouse emissions by preventing organic decomposition in landfills, advancing Egypt's climate action commitments."),
        ("🇪🇬 Egypt Vision 2030 Solidarity", COLOR_PURPLE, "Accelerate Egypt's national digital transformation agenda by equipping charitable foundations with enterprise-grade tech.")
    ]
    
    r_top = Inches(2.0)
    for title, accent, desc in right_cards:
        add_card(slide, Inches(6.8), r_top, Inches(5.7), Inches(1.06), bg_color=THEME_EMERALD_CARD, border_color=accent, top_accent_color=accent)
        tb_r = slide.shapes.add_textbox(Inches(7.05), r_top + Inches(0.12), Inches(5.2), Inches(0.85))
        tf_r = tb_r.text_frame
        tf_r.word_wrap = True
        tf_r.margin_left = Inches(0)
        tf_r.margin_top = Inches(0)
        
        p = tf_r.paragraphs[0]
        p.text = title
        p.font.size = Pt(13.5)
        p.font.bold = True
        p.font.color.rgb = accent
        
        p_d = tf_r.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = COLOR_TEXT_LIGHT
        
        r_top += Inches(1.23)

def build_slide_5_stakeholders(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "Stakeholder Engineering", "User Roles & Detailed Stakeholder Personas", "Target audience analysis, persona motivations, and the exact pain points solved by FoodBridge", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 5, accent_color=COLOR_CYAN)
    
    card_w = Inches(3.75)
    card_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    personas = [
        ("👨‍🍳 Food Providers (Donors)", "Restaurants, Hotels, Bakeries, Caterers", COLOR_GOLD, [
            ("Target Profile", "Executive chefs, banquet managers, commercial bakery owners with daily perishable surpluses."),
            ("Core Needs", "Rapid listing creation (< 60s), exact pickup deadlines, allergen disclosure, and protection from liability."),
            ("Pain Points Solved", "Eliminates chaotic phone calls, verifies charity legitimacy before pickup, and automates CSR reporting."),
            ("Key Actions", "Create batch listings, upload meal photos, review reservation requests, trigger packaging alerts, rate charities.")
        ]),
        
        ("🏢 Verified Charities (Recipients)", "Food Banks, Shelters, NGOs, Relief Centers", COLOR_EMERALD, [
            ("Target Profile", "Field logistics coordinators and NGO directors feeding hundreds of vulnerable families daily."),
            ("Core Needs", "Geographic filtering by Egyptian governorate, real-time availability alerts, and zero double-booking."),
            ("Pain Points Solved", "Replaces guesswork with live maps; guarantees listing reservation locking; provides dietary & storage specs."),
            ("Key Actions", "Search regional donations, instant 1-click reserve, coordinate transport, confirm pickup, evaluate donor.")
        ]),
        
        ("🛡️ System Administrators", "Platform Operations & Compliance", COLOR_PURPLE, [
            ("Target Profile", "DEPI Platform moderators, food safety compliance officers, and system reliability engineers."),
            ("Core Needs", "KYC legal document verification, dispute moderation, immutable audit logging, and maintenance mode controls."),
            ("Pain Points Solved", "Prevents fraudulent NGO registrations, audits every administrative action, and enables zero-downtime maintenance."),
            ("Key Actions", "Approve/reject organization licenses, suspend bad actors, toggle platform maintenance mode, review logs.")
        ])
    ]
    
    for idx, (title, subtitle, accent, bullets) in enumerate(personas):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), card_w, card_h, bg_color=THEME_NAVY_CARD, border_color=accent, top_accent_color=accent)
        
        tb = slide.shapes.add_textbox(l + Inches(0.2), Inches(2.15), card_w - Inches(0.4), card_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(15.5)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_WHITE
        
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = accent
        p_sub.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11.5, header_color=COLOR_WHITE, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_6_functional_reqs(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_INDIGO_BG)
    add_header(slide, "Requirements Engineering", "Functional Requirements Specification (FRs)", "Rigorous breakdown of the core business features and system capabilities", pill_bg=RGBColor(35, 30, 75), pill_text_col=COLOR_PURPLE)
    add_footer(slide, 6, accent_color=COLOR_PURPLE)
    
    modules = [
        ("FR-01: Identity, Auth & KYC Verification", COLOR_PURPLE, [
            ("User Registration", "Supports FoodProvider and Charity roles with license document uploads."),
            ("JWT Claim Auth", "HMAC-SHA256 tokens carrying user identity, roles, and status claims."),
            ("Admin KYC Gate", "Unverified accounts cannot publish or reserve until approved by an Admin.")
        ], Inches(0.8), Inches(2.0)),
        
        ("FR-02: Surplus Food Inventory Management", COLOR_EMERALD, [
            ("Listing Creation", "Meal name, description, category (Cooked, Bakery, Meat, Dairy), portion count."),
            ("Critical Constraints", "Mandatory pickup deadline, storage conditions (refrigerated/frozen), allergen tags."),
            ("Photo Uploads", "Automated validation and persistent local file storage for meal preview.")
        ], Inches(4.75), Inches(2.0)),
        
        ("FR-03: Geospatial Search & Discovery", COLOR_CYAN, [
            ("Interactive Map", "Leaflet.js interactive Egypt map spanning 7 regional distribution hubs."),
            ("Multi-Facet Filtering", "Filter surplus donations by Egyptian governorate, meal category, and urgency."),
            ("Modal Reservation", "Instant inspection of food details, donor ratings, and pickup instructions.")
        ], Inches(8.7), Inches(2.0)),
        
        ("FR-04: Concurrency-Safe Reservation Engine", COLOR_ROSE, [
            ("Double-Booking Guard", "Optimistic concurrency locking preventing multiple charities from reserving same batch."),
            ("Provider Approval Gate", "Provider reviews charity profile, proposed collection time, and accepts or declines."),
            ("Auto-Rejection", "Accepting one request automatically transitions all competing requests to Rejected.")
        ], Inches(0.8), Inches(4.5)),
        
        ("FR-05: Real-Time SignalR Communications", COLOR_GOLD, [
            ("Instant Push Alerts", "WebSockets push alerts for new requests, acceptance, packaging, and completion."),
            ("Badge & Audio Signals", "Live navigation header badge count increment and subtle audio notification chime."),
            ("Zero Polling Overhead", "Eliminates network-heavy periodic polling across all authenticated sessions.")
        ], Inches(4.75), Inches(4.5)),
        
        ("FR-06: Mutual Reviews & Anti-Abuse", COLOR_BLUE, [
            ("Post-Completion Only", "Reviews are locked until a reservation is mathematically marked Completed."),
            ("Unique Composite Index", "Database enforces exactly 1 review per party per completed reservation."),
            ("Reputation Tracking", "Calculates dynamic average star ratings (1-5) displayed on public profiles.")
        ], Inches(8.7), Inches(4.5))
    ]
    
    card_w = Inches(3.8)
    card_h = Inches(2.3)
    
    for title, accent, bullets, left, top in modules:
        add_card(slide, left, top, card_w, card_h, bg_color=THEME_INDIGO_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(left + Inches(0.18), top + Inches(0.15), card_w - Inches(0.36), card_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(6)
        
        add_bullet_list_large(tf, bullets, font_size=11, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(4))

def build_slide_7_non_functional_reqs(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "System Quality Attributes", "Non-Functional Requirements (NFRs)", "Architectural quality attributes ensuring enterprise performance, reliability, security, and usability", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 7, accent_color=COLOR_CYAN)
    
    col_w = Inches(2.78)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(3.78), Inches(6.76), Inches(9.74)]
    
    pillars = [
        ("⚡ Performance", COLOR_CYAN, [
            ("Latency Targets", "API responses < 200ms; sub-second SignalR real-time event dispatch."),
            ("High Concurrency", "Optimistic locking enables non-blocking reads while preventing write collision."),
            ("Database Indexing", "B-tree indexes on foreign keys, status flags, deadlines, and timestamps."),
            ("Minimal Payload", "Modular ES6 architecture with zero heavy SPA framework bundle overhead.")
        ]),
        
        ("🔒 Security", COLOR_ROSE, [
            ("JWT Protection", "HMAC-SHA256 signature with secure expiration and automated refresh handling."),
            ("Role-Based RBAC", "Strict endpoint policy enforcement across Admin, Provider, and Charity roles."),
            ("Injection Immunity", "EF Core 10 parameterized queries guarantee 100% protection from SQL injection."),
            ("Data Sanitization", "Centralized validation and HTML escaping to prevent Cross-Site Scripting (XSS).")
        ]),
        
        ("🛡️ Reliability", COLOR_EMERALD, [
            ("99.9% Uptime Target", "Clean Architecture separates services so failure in one module doesn't crash platform."),
            ("Self-Healing Workflows", "Listing status reverts automatically to Available if a reservation is cancelled."),
            ("Hosted Background", "Automated background services continuously handle expirations & reminders."),
            ("Atomic Transactions", "ACID transactions prevent orphaned or desynchronized records.")
        ]),
        
        ("🌐 Usability", COLOR_PURPLE, [
            ("Bilingual i18n", "Dynamic client-side translation engine supporting both English and Arabic RTL."),
            ("Theme Engine", "Dynamic Light / Dark mode engine with synchronized Leaflet map tiles."),
            ("Mobile-First UI", "Tailwind CSS responsive design: mobile drawer, bottom nav bar, desktop grid."),
            ("WCAG Compliance", "Color contrasts, keyboard navigation, and aria labels across all user portals.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(pillars):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.15), Inches(2.15), col_w - Inches(0.3), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_8_use_case_modeling(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "System Analysis & Modeling", "Core Actor Use Cases & System Interactions", "Comprehensive mapping of actor behaviors, permissions, and business boundaries", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 8, accent_color=COLOR_CYAN)
    
    col_w = Inches(3.75)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    actors = [
        ("👨‍🍳 Food Provider Use Cases", COLOR_GOLD, [
            ("UC-P1: Register & Upload KYC", "Submit restaurant registration with legal commercial registration certificate."),
            ("UC-P2: Publish Surplus Food", "Specify meal details, portions, expiry timestamp, allergen warnings, and photos."),
            ("UC-P3: Manage Active Listings", "Edit, update, or cancel unreserved listings; view real-time reservation requests."),
            ("UC-P4: Review & Accept Requests", "Accept reservation with designated pickup location; triggers auto-rejection of competitors."),
            ("UC-P5: Signal Food Ready", "Send real-time alert to charity driver when packages are packed and ready."),
            ("UC-P6: Submit Charity Evaluation", "Rate charity punctuality and hygiene (1-5 stars) upon handover completion.")
        ]),
        
        ("🏢 Charity Partner Use Cases", COLOR_EMERALD, [
            ("UC-C1: Register NGO & Verification", "Submit charitable foundation license for administrative compliance review."),
            ("UC-C2: Explore Geospatial Map", "Browse interactive Egypt map, filter listings by governorate and food category."),
            ("UC-C3: Request Meal Reservation", "Submit reservation request guarded by database-level optimistic concurrency."),
            ("UC-C4: Track Pickup & Notifications", "Receive live push alerts when provider accepts request and packs meals."),
            ("UC-C5: Complete Food Collection", "Confirm physical meal handover and mark reservation as Completed in app."),
            ("UC-C6: Submit Provider Review", "Rate provider food quality and packaging standards upon completion.")
        ]),
        
        ("🛡️ Administrator Use Cases", COLOR_PURPLE, [
            ("UC-A1: Organization Verification", "Inspect uploaded NGO/provider legal documents; approve or reject with logged reason."),
            ("UC-A2: User Account Governance", "Suspend fraudulent or non-compliant users; reactivate accounts after review."),
            ("UC-A3: Content & Dispute Moderation", "Review reported partner ratings, investigate pickup disputes, remove abusive listings."),
            ("UC-A4: System Maintenance Mode", "Toggle platform maintenance mode; evicts non-admin sessions via SignalR WebSockets."),
            ("UC-A5: Immutable Audit Inspection", "Query tamper-proof audit log records capturing timestamps, admin IDs, and actions."),
            ("UC-A6: Analytics & Impact Reporting", "Analyze completed redistribution volumes, meal metrics, and waste logs.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(actors):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.18), Inches(2.15), col_w - Inches(0.36), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(5))

def build_slide_9_state_machines(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_EMERALD_BG)
    add_header(slide, "Architectural Analysis", "Entity Lifecycles & State Machine Workflows", "State transition logic, validation gates, and self-healing automated fallback loops", pill_bg=RGBColor(16, 50, 36), pill_text_col=COLOR_EMERALD)
    add_footer(slide, 9, accent_color=COLOR_EMERALD)
    
    # Top Card: FoodListing State Machine
    add_card(slide, Inches(0.8), Inches(2.0), Inches(11.733), Inches(2.28), bg_color=THEME_EMERALD_CARD, border_color=COLOR_EMERALD, top_accent_color=COLOR_EMERALD)
    tb_top = slide.shapes.add_textbox(Inches(1.05), Inches(2.15), Inches(11.2), Inches(1.98))
    tf_top = tb_top.text_frame
    tf_top.word_wrap = True
    tf_top.margin_left = Inches(0)
    tf_top.margin_top = Inches(0)
    
    p_t1 = tf_top.paragraphs[0]
    p_t1.text = "📦 FoodListing Lifecycle & Self-Healing State Engine"
    p_t1.font.size = Pt(16)
    p_t1.font.bold = True
    p_t1.font.color.rgb = COLOR_WHITE
    p_t1.space_after = Pt(8)
    
    listing_bullets = [
        ("Draft → Available", "Provider publishes listing with portions, expiry, and storage requirements; visible on explore map."),
        ("Available → Reserved", "Provider accepts a charity reservation request; listing is locked to prevent concurrent claims."),
        ("Reserved → Completed", "Charity picks up meals and confirms handover; impact metrics incremented; reviews unlocked."),
        ("Reserved → Available (Self-Healing)", "CRITICAL FAULT TOLERANCE: If charity cancels before deadline, listing status automatically reverts to Available so another charity can rescue the food!"),
        ("Available / Reserved → Expired", "Background hosted service continuously monitors deadlines; transitions uncollected batches to Expired.")
    ]
    add_bullet_list_large(tf_top, listing_bullets, font_size=11.5, header_color=COLOR_GOLD, text_color=COLOR_TEXT_LIGHT, space_after=Pt(4))
    
    # Bottom Card: Reservation & Review Lifecycle
    add_card(slide, Inches(0.8), Inches(4.5), Inches(11.733), Inches(2.28), bg_color=THEME_EMERALD_CARD, border_color=COLOR_CYAN, top_accent_color=COLOR_CYAN)
    tb_bot = slide.shapes.add_textbox(Inches(1.05), Inches(4.65), Inches(11.2), Inches(1.98))
    tf_bot = tb_bot.text_frame
    tf_bot.word_wrap = True
    tf_bot.margin_left = Inches(0)
    tf_bot.margin_top = Inches(0)
    
    p_t2 = tf_bot.paragraphs[0]
    p_t2.text = "🤝 Reservation & Mutual Review Lifecycle"
    p_t2.font.size = Pt(16)
    p_t2.font.bold = True
    p_t2.font.color.rgb = COLOR_WHITE
    p_t2.space_after = Pt(8)
    
    res_bullets = [
        ("Pending (Submitted)", "Verified charity submits reservation request. Listing remains available for viewing but pending approval."),
        ("Accepted (Approved)", "Provider accepts request, designating exact pickup coordinates. All other competing requests become Rejected."),
        ("Cancelled / Rejected", "Charity may cancel with stated reason; Provider may decline request; both trigger logged audit events."),
        ("Completed (Collected)", "Charity and Provider verify handover. Listing and reservation status both transition to Completed."),
        ("Mutual Review Gate", "Review table enforces a composite unique constraint on (ReservationId, ReviewerId) — mathematically restricting each party to exactly 1 review per completed reservation.")
    ]
    add_bullet_list_large(tf_bot, res_bullets, font_size=11.5, header_color=COLOR_CYAN, text_color=COLOR_TEXT_LIGHT, space_after=Pt(4))

def build_slide_10_clean_architecture(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "System Architecture", "Uncle Bob's Clean Architecture Solution", "Decoupling domain business rules from external frameworks, persistence engines, and user interfaces", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 10, accent_color=COLOR_CYAN)
    
    col_w = Inches(2.78)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(3.78), Inches(6.76), Inches(9.74)]
    
    layers = [
        ("1. Domain Layer\n`FoodBridge.Domain`", COLOR_EMERALD, [
            ("Core Enterprise Rules", "Completely independent of databases, UI, and external frameworks."),
            ("Domain Entities", "ApplicationUser, FoodListing, Reservation, Review, Notification, AuditLog."),
            ("Business Enums", "UserType, UserStatus, FoodCategory, FoodListingStatus, ReservationStatus."),
            ("Zero Dependencies", "Pure C# 13 class library ensuring total domain purity and testability.")
        ]),
        
        ("2. Application Layer\n`FoodBridge.Application`", COLOR_CYAN, [
            ("Use Case Services", "AuthService, FoodListingService, ReservationService, ReviewService, AdminService."),
            ("Service Contracts", "IApplicationDbContext, INotificationService, IFileStorageService."),
            ("DTO Contracts", "Request/response Data Transfer Objects preventing domain exposure."),
            ("Result<T> Pattern", "Functional error-handling encapsulation without throwing costly exceptions.")
        ]),
        
        ("3. Infrastructure Layer\n`FoodBridge.Infrastructure`", COLOR_PURPLE, [
            ("Persistence Engine", "Entity Framework Core 10, SQL Server configuration, and Fluent API mappings."),
            ("Identity & Security", "ASP.NET Core Identity, JWT token generation (HMAC-SHA256)."),
            ("SignalR Hubs", "NotificationHub managing real-time WebSocket connections and broadcasts."),
            ("Hosted Services", "ListingExpirationHostedService and PickupReminderHostedService workers.")
        ]),
        
        ("4. Presentation Layer\n`FoodBridge.Web`", COLOR_GOLD, [
            ("Web API Controllers", "RESTful endpoints for Auth, Listings, Reservations, Reviews, Admin, Reports."),
            ("Modular SPA Frontend", "12 decoupled ES6 JavaScript modules with zero bundle bloat."),
            ("Responsive Styling", "Tailwind CSS 3.4 utility styling with glassmorphism components."),
            ("Geospatial UI", "Leaflet.js interactive Egypt map integration with dynamic theme tiles.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(layers):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.15), Inches(2.15), col_w - Inches(0.3), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_11_database_design(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "Data Persistence Architecture", "Database Schema & Domain Entity-Relationship (ERD)", "Relational data modeling, foreign key constraints, indexes, and concurrency tokens", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 11, accent_color=COLOR_CYAN)
    
    # Styled Table with larger text and high contrast
    table_shape = slide.shapes.add_table(7, 4, Inches(0.8), Inches(2.0), Inches(11.733), Inches(4.75))
    table = table_shape.table
    table.columns[0].width = Inches(1.9)
    table.columns[1].width = Inches(1.4)
    table.columns[2].width = Inches(4.7)
    table.columns[3].width = Inches(3.733)
    
    headers = ["Domain Entity", "Primary Key", "Key Attributes & Audit Fields", "Relationships & Integrity Rules"]
    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(16, 50, 36)
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = COLOR_GOLD
        cell.margin_top = Inches(0.06)
        cell.margin_bottom = Inches(0.06)
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.08)
        
    rows_data = [
        ("ApplicationUser", "string Id (GUID)", "FullName, OrganizationName, OrganizationAddress, UserType, SpecificType, IsVerified, Status, CreatedAt", "1-to-N with FoodListings, Reservations, Reviews, Notifications, and AuditLogs"),
        ("FoodListing", "int Id", "FoodName, Description, FoodCategory, Quantity, UnitOfMeasurement, PickupDeadline, StorageConditions, Allergens, ImageUrl, Status, RowVersion (Timestamp)", "N-to-1 with Provider (ApplicationUser); 1-to-N with Reservations. Concurrency-safe via RowVersion."),
        ("Reservation", "int Id", "FoodListingId, CharityId, RequestDate, PickupDateTime, ConfirmedLocation, Status, CancellationReason, ProblemDescription, CompletedAt, RowVersion", "N-to-1 with FoodListing; N-to-1 with Charity. RowVersion concurrency token eliminates double-booking."),
        ("Review", "int Id", "ReservationId, ReviewerId, RevieweeId, Rating (1-5), Comment, IsReported, ReportReason, CreatedAt", "Unique composite index on (ReservationId, ReviewerId) guarantees exactly 1 review per party per completed reservation."),
        ("Notification", "int Id", "UserId, Title, Message, IsRead, RelatedEntityId, CreatedAt", "N-to-1 with ApplicationUser; indexed on (UserId, IsRead) for sub-second badge lookup."),
        ("AuditLog", "int Id", "AdminId, Action, TargetEntity, TargetId, Details, Timestamp", "N-to-1 with Admin; immutable append-only ledger tracking all administrative actions with timestamps.")
    ]
    
    for r_idx, r_data in enumerate(rows_data, start=1):
        for c_idx, val in enumerate(r_data):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(25, 38, 64) if r_idx % 2 == 1 else RGBColor(18, 28, 48)
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_CYAN if c_idx == 0 else COLOR_TEXT_LIGHT
            if c_idx == 0:
                p.font.bold = True
            cell.margin_top = Inches(0.06)
            cell.margin_bottom = Inches(0.06)
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)

def build_slide_12_concurrency_control(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "Data Integrity & Concurrency", "Optimistic Concurrency & Race-Condition Prevention", "Eliminating double-booking anomalies through SQL Server RowVersion timestamps and atomic transactions", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 12, accent_color=COLOR_CYAN)
    
    col_w = Inches(5.7)
    col_h = Inches(4.75)
    
    # Left Card: The Race Condition Challenge
    add_card(slide, Inches(0.8), Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=COLOR_ROSE, top_accent_color=COLOR_ROSE)
    tb_l = slide.shapes.add_textbox(Inches(1.05), Inches(2.15), col_w - Inches(0.4), col_h - Inches(0.3))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0)
    tf_l.margin_top = Inches(0)
    
    p_lt = tf_l.paragraphs[0]
    p_lt.text = "⚠️ The Double-Booking Race Condition Problem"
    p_lt.font.size = Pt(16.5)
    p_lt.font.bold = True
    p_lt.font.color.rgb = COLOR_WHITE
    p_lt.space_after = Pt(10)
    
    prob_bullets = [
        ("Simultaneous Requests", "In high-density zones (e.g. Cairo), multiple charities spot a large surplus batch at the exact same second and submit reservation requests."),
        ("Naive Database Pitfall", "Without concurrency protection, two concurrent requests read listing status as 'Available', both proceed, and both get marked 'Accepted'."),
        ("Real-World Fallout", "Two charity trucks arrive at the donor kitchen; only one gets the food; the other wastes precious fuel, time, and leaves hungry families unassisted."),
        ("Locking Bottlenecks", "Pessimistic table locking degrades read performance across thousands of browsing charities, introducing query timeouts and deadlock risks.")
    ]
    add_bullet_list_large(tf_l, prob_bullets, font_size=12, header_color=COLOR_ROSE, text_color=COLOR_TEXT_LIGHT, space_after=Pt(7))
    
    # Right Card: The FoodBridge Engineering Solution
    add_card(slide, Inches(6.8), Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=COLOR_EMERALD, top_accent_color=COLOR_EMERALD)
    tb_r = slide.shapes.add_textbox(Inches(7.05), Inches(2.15), col_w - Inches(0.4), col_h - Inches(0.3))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0)
    tf_r.margin_top = Inches(0)
    
    p_rt = tf_r.paragraphs[0]
    p_rt.text = "🛡️ The FoodBridge Optimistic Concurrency Engine"
    p_rt.font.size = Pt(16.5)
    p_rt.font.bold = True
    p_rt.font.color.rgb = COLOR_WHITE
    p_rt.space_after = Pt(10)
    
    sol_bullets = [
        ("RowVersion Concurrency Token", "Entity Framework Core configures a byte[] RowVersion column on FoodListing and Reservation via Fluent API (.IsRowVersion())."),
        ("Atomic State Validation", "When Provider approves Request A, SQL Server compares the current RowVersion. If another process modified the row, a DbUpdateConcurrencyException is triggered."),
        ("Atomic Auto-Rejection of Competitors", "In the exact same atomic transaction where Request A is marked Accepted, all competing requests (B, C, D) are transitioned to Rejected with instant SignalR notifications."),
        ("Self-Healing Rollback", "If the winning charity cancels before the deadline, the listing atomically reverts to Available, reopening for community claims.")
    ]
    add_bullet_list_large(tf_r, sol_bullets, font_size=12, header_color=COLOR_EMERALD, text_color=COLOR_TEXT_LIGHT, space_after=Pt(7))

def build_slide_13_frontend_modular(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_INDIGO_BG)
    add_header(slide, "User Interface Architecture", "Modular Single Page Application (12 ES6 Modules)", "High-performance modular architecture engineered with vanilla ES6, Tailwind CSS 3.4, and responsive design", pill_bg=RGBColor(35, 30, 75), pill_text_col=COLOR_PURPLE)
    add_footer(slide, 13, accent_color=COLOR_PURPLE)
    
    col_w = Inches(3.75)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    groups = [
        ("⚙️ Core Client Infrastructure", COLOR_CYAN, [
            ("config.js", "Centralized API endpoints, authentication keys, and role constants."),
            ("auth.js", "JWT token lifecycle management, claims decoding, role inspection, and auto-logout."),
            ("i18n.js", "Client-side bilingual engine supporting English and Arabic RTL directionality."),
            ("theme.js", "Light/Dark mode theme engine with dynamic map tile and icon synchronization."),
            ("ui.js & animations.js", "View router, toast notifications, responsive drawer toggles, and scroll reveals.")
        ]),
        
        ("📡 Real-Time & Geospatial", COLOR_GOLD, [
            ("signalr-client.js", "WebSocket connection lifecycle, auto-reconnect backoff, live badge counters, audio chimes."),
            ("maintenance.js", "WebSocket listener and polling fallback for real-time maintenance lockdown."),
            ("map.js", "Leaflet.js geospatial module rendering 7 regional distribution hubs across Egypt."),
            ("Dynamic Tile Engine", "Swaps between Alidade Smooth (Light) and Dark Matter (Dark) tiles seamlessly.")
        ]),
        
        ("📱 Decoupled Role Portals", COLOR_EMERALD, [
            ("portals/explore.js", "Donation search engine, regional filters, category pills, and reservation modals."),
            ("portals/provider.js", "Listing inventory management, image uploads, and reservation approval gates."),
            ("portals/charity.js", "Charity reservation tracker, pickup coordination, and mutual review modals."),
            ("portals/admin.js", "Administrative dashboard, KYC verification, waste logs, and audit trails."),
            ("portals/impact.js", "Real-time Chart.js environmental analytics and rescued food counters.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(groups):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_INDIGO_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.18), Inches(2.15), col_w - Inches(0.36), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11.5, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_14_geospatial_egypt(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_EMERALD_BG)
    add_header(slide, "Geospatial Intelligence", "Interactive Egypt Coverage Map (Leaflet.js)", "Geospatial distribution infrastructure spanning 7 strategic operational hubs across Egypt", pill_bg=RGBColor(16, 50, 36), pill_text_col=COLOR_EMERALD)
    add_footer(slide, 14, accent_color=COLOR_EMERALD)
    
    # Left side: Hubs Table with larger text
    table_shape = slide.shapes.add_table(8, 3, Inches(0.8), Inches(2.0), Inches(7.5), Inches(4.75))
    table = table_shape.table
    table.columns[0].width = Inches(2.5)
    table.columns[1].width = Inches(2.5)
    table.columns[2].width = Inches(2.5)
    
    hubs_headers = ["Strategic Operational Hub", "Geographic Scope", "Primary Redistribution Focus"]
    for c_idx, h_text in enumerate(hubs_headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(16, 50, 36)
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_GOLD
        cell.margin_top = Inches(0.05)
        cell.margin_bottom = Inches(0.05)
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.08)
        
    hubs_data = [
        ("Greater Cairo & Giza", "Cairo, Giza, New Cairo, 6th October", "High-density hotel and restaurant surplus"),
        ("Alexandria & North Coast", "Alexandria, Borg El Arab, Coast", "Coastal hospitality, resorts, local food banks"),
        ("Nile Delta Agricultural", "Tanta, Mansoura, Zagazig, Menoufia", "Bakeries, agricultural surplus, rural charities"),
        ("Suez Canal Strategic", "Port Said, Ismailia, Suez", "Port facilities, catering, community shelters"),
        ("North & Central Upper Egypt", "Beni Suef, Minya, Asyut", "Community kitchens and rural poverty relief"),
        ("Red Sea Resorts Hub", "Hurghada, El Gouna, Sharm El-Sheikh", "Large-scale hospitality banquet surplus"),
        ("South Upper Egypt Hub", "Luxor, Aswan, Qena", "Tourism partners and remote community care")
    ]
    
    for r_idx, r_data in enumerate(hubs_data, start=1):
        for c_idx, val in enumerate(r_data):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(20, 55, 40) if r_idx % 2 == 1 else RGBColor(14, 42, 30)
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_EMERALD if c_idx == 0 else COLOR_TEXT_LIGHT
            if c_idx == 0:
                p.font.bold = True
            cell.margin_top = Inches(0.05)
            cell.margin_bottom = Inches(0.05)
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            
    # Right side: Interactive Features Callout Card
    add_card(slide, Inches(8.5), Inches(2.0), Inches(4.033), Inches(4.75), bg_color=THEME_EMERALD_CARD, border_color=COLOR_EMERALD, top_accent_color=COLOR_EMERALD)
    tb_feat = slide.shapes.add_textbox(Inches(8.75), Inches(2.15), Inches(3.55), Inches(4.4))
    tf_f = tb_feat.text_frame
    tf_f.word_wrap = True
    tf_f.margin_left = Inches(0)
    tf_f.margin_top = Inches(0)
    
    p_ft = tf_f.paragraphs[0]
    p_ft.text = "🗺️ Map Engineering Highlights"
    p_ft.font.size = Pt(16)
    p_ft.font.bold = True
    p_ft.font.color.rgb = COLOR_WHITE
    p_ft.space_after = Pt(10)
    
    feat_bullets = [
        ("Animated Fly-To Transitions", "Clicking any regional hub card triggers an animated map.flyTo() camera zoom directly to the coordinates."),
        ("Dynamic Dark/Light Tiles", "Automatically swaps between Alidade Smooth (Light) and Dark Matter (Dark) tiles without reloading map markers."),
        ("Interactive Pin Popups", "Pins display available portion counts, donor organization names, and one-click reserve buttons."),
        ("Quick-Filter Pills", "One-tap category filtering across Cairo, Delta, Canal, Alexandria, and Upper Egypt."),
        ("Zero Licensing Overhead", "Leverages OpenStreetMap and Stadia raster tiles with zero third-party API licensing costs.")
    ]
    add_bullet_list_large(tf_f, feat_bullets, font_size=11.5, header_color=COLOR_GOLD, text_color=COLOR_TEXT_LIGHT, space_after=Pt(7))

def build_slide_15_realtime_background(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "Real-Time & Background Infrastructure", "SignalR WebSockets & Hosted Background Services", "Zero-polling bi-directional communications and resilient asynchronous worker threads", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 15, accent_color=COLOR_CYAN)
    
    col_w = Inches(5.7)
    col_h = Inches(4.75)
    
    # Left Card: SignalR Real-Time Communications
    add_card(slide, Inches(0.8), Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=COLOR_GOLD, top_accent_color=COLOR_GOLD)
    tb_l = slide.shapes.add_textbox(Inches(1.05), Inches(2.15), col_w - Inches(0.4), col_h - Inches(0.3))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0)
    tf_l.margin_top = Inches(0)
    
    p_lt = tf_l.paragraphs[0]
    p_lt.text = "⚡ SignalR Core NotificationHub (/hubs/notifications)"
    p_lt.font.size = Pt(16)
    p_lt.font.bold = True
    p_lt.font.color.rgb = COLOR_WHITE
    p_lt.space_after = Pt(10)
    
    sig_bullets = [
        ("Instant Push Notifications", "Dispatches real-time alerts for incoming reservations, status approvals, packaging completion, and partner reviews."),
        ("Targeted User Groups", "Sends targeted notifications directly to specific user IDs (Clients.User(userId)) or broadcasts platform-wide events (Clients.All)."),
        ("Live Navigation Badge Sync", "Dynamic unread notification counter in header updates without page reload, accompanied by subtle audio chime."),
        ("Zero Polling Overhead", "Replaces CPU-intensive HTTP polling intervals, drastically reducing database read queries and server resource utilization."),
        ("Automatic Reconnection", "SignalR client incorporates exponential backoff reconnection logic to recover gracefully from mobile connection drops.")
    ]
    add_bullet_list_large(tf_l, sig_bullets, font_size=12, header_color=COLOR_GOLD, text_color=COLOR_TEXT_LIGHT, space_after=Pt(7))
    
    # Right Card: ASP.NET Core Background Hosted Services
    add_card(slide, Inches(6.8), Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=COLOR_EMERALD, top_accent_color=COLOR_EMERALD)
    tb_r = slide.shapes.add_textbox(Inches(7.05), Inches(2.15), col_w - Inches(0.4), col_h - Inches(0.3))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0)
    tf_r.margin_top = Inches(0)
    
    p_rt = tf_r.paragraphs[0]
    p_rt.text = "🔄 Resilient Background Hosted Services (IHostedService)"
    p_rt.font.size = Pt(16)
    p_rt.font.bold = True
    p_rt.font.color.rgb = COLOR_WHITE
    p_rt.space_after = Pt(10)
    
    bg_bullets = [
        ("ListingExpirationHostedService", "Asynchronous background worker executing periodic scans of active food listings. Any uncollected batch exceeding its pickup deadline is transitioned to Expired."),
        ("Food Safety Shield", "Guarantees expired or potentially spoiled food is mathematically hidden from the map and cannot be reserved by charities."),
        ("PickupReminderHostedService", "Proactive background worker identifying upcoming reservations and dispatching reminder notifications 2 hours prior to deadline."),
        ("Scoped Service Resolution", "Leverages IServiceScopeFactory to safely resolve scoped DbContext instances inside singleton background services."),
        ("Self-Healing Error Recovery", "Robust try-catch loops and logging prevent worker crashes from unhandled database or network exceptions.")
    ]
    add_bullet_list_large(tf_r, bg_bullets, font_size=12, header_color=COLOR_EMERALD, text_color=COLOR_TEXT_LIGHT, space_after=Pt(7))

def build_slide_16_security_governance(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_PLUM_BG)
    add_header(slide, "Security & Compliance", "Authentication, Authorization & Audit Governance", "Multi-layered enterprise defense, KYC compliance, and immutable administrative audit trails", pill_bg=RGBColor(50, 20, 35), pill_text_col=COLOR_ROSE)
    add_footer(slide, 16, accent_color=COLOR_ROSE)
    
    col_w = Inches(3.75)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    sec_cards = [
        ("🔐 Identity & Access Pipeline", COLOR_CYAN, [
            ("ASP.NET Core Identity", "Secure user store with BCrypt password hashing, lockout policies, and email confirmation."),
            ("JWT HMAC-SHA256", "Stateless, cryptographically signed JSON Web Tokens carrying role and status claims."),
            ("Role-Based RBAC", "Enforces strict authorization policies across [Authorize(Roles = 'Admin,Provider,Charity')]."),
            ("Active Status Check", "Middleware inspects account status; automatically blocks suspended or unverified accounts.")
        ]),
        
        ("📜 Regulatory KYC Verification", COLOR_PURPLE, [
            ("Document Verification", "Mandatory legal documentation upload (Commercial Registration for providers, NGO license for charities)."),
            ("Admin Approval Gate", "Unverified accounts are restricted to browse-only mode until reviewed and approved by Platform Admins."),
            ("Admin Rejection", "Rejections immediately transition account status to Suspended with logged reasoning."),
            ("Safety Compliance", "Protects donors and charities by establishing a legally compliant, verified community.")
        ]),
        
        ("📝 Immutable Audit Logging", COLOR_EMERALD, [
            ("Tamper-Proof AuditLog", "Every administrative action (verification, suspension, maintenance toggle) is permanently recorded."),
            ("Audit Data Captured", "AdminId, Action type, TargetEntity, TargetId, detailed justification, and UTC Timestamp."),
            ("Regulatory Audit", "Provides complete transparency for government and donor audit inspections."),
            ("PowerShell Reporting", "Automated export scripts generate comprehensive HTML and text audit summaries on demand.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(sec_cards):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_PLUM_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.18), Inches(2.15), col_w - Inches(0.36), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11.5, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_17_testing_strategy(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_MATRIX_BG)
    add_header(slide, "Quality Assurance & Verification", "Testing Strategy, Methodologies & Test Harnesses", "Rigorous automated testing framework verifying concurrency, state transitions, and business invariants", pill_bg=RGBColor(20, 45, 35), pill_text_col=COLOR_EMERALD)
    add_footer(slide, 17, accent_color=COLOR_EMERALD)
    
    col_w = Inches(5.7)
    col_h = Inches(4.75)
    
    # Left Card: Testing Pyramid & Frameworks
    add_card(slide, Inches(0.8), Inches(2.0), col_w, col_h, bg_color=THEME_MATRIX_CARD, border_color=COLOR_EMERALD, top_accent_color=COLOR_EMERALD)
    tb_l = slide.shapes.add_textbox(Inches(1.05), Inches(2.15), col_w - Inches(0.4), col_h - Inches(0.3))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0)
    tf_l.margin_top = Inches(0)
    
    p_lt = tf_l.paragraphs[0]
    p_lt.text = "🧪 The Testing Pyramid & Framework Stack"
    p_lt.font.size = Pt(16.5)
    p_lt.font.bold = True
    p_lt.font.color.rgb = COLOR_WHITE
    p_lt.space_after = Pt(10)
    
    stack_bullets = [
        ("xUnit Testing Framework", "Modern, parallel test runner providing deterministic test execution and assertion clarity."),
        ("Moq Mocking Library", "Mocking external abstractions (INotificationService, IFileStorageService) to isolate pure business rules."),
        ("EF Core InMemory Database", "TestDbContextFactory generates uniquely named in-memory database instances per test, ensuring total test isolation."),
        ("Unit Testing Tier", "Validates domain business logic, Result<T> error handling, and DTO mapping accuracy."),
        ("Integration Testing Tier", "Validates complex multi-entity transactions, foreign key cascades, and EF Core entity mappings."),
        ("Concurrency Testing Tier", "Simulates simultaneous multi-threaded reservation attempts to verify race-condition immunity.")
    ]
    add_bullet_list_large(tf_l, stack_bullets, font_size=12, header_color=COLOR_EMERALD, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))
    
    # Right Card: Automated Test Harnesses & PowerShell Scripts
    add_card(slide, Inches(6.8), Inches(2.0), col_w, col_h, bg_color=THEME_MATRIX_CARD, border_color=COLOR_CYAN, top_accent_color=COLOR_CYAN)
    tb_r = slide.shapes.add_textbox(Inches(7.05), Inches(2.15), col_w - Inches(0.4), col_h - Inches(0.3))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0)
    tf_r.margin_top = Inches(0)
    
    p_rt = tf_r.paragraphs[0]
    p_rt.text = "⚙️ Automated Test Harnesses & CI Scripts"
    p_rt.font.size = Pt(16.5)
    p_rt.font.bold = True
    p_rt.font.color.rgb = COLOR_WHITE
    p_rt.space_after = Pt(10)
    
    harness_bullets = [
        ("run_comprehensive_tests.ps1", "PowerShell automated test harness running dotnet test with detailed reporting, code assertions, and execution timings."),
        ("test_full_run.ps1", "Automated integration runner validating database creation, migrations, seeding, and API health endpoints."),
        ("export_activity.ps1", "Automated reporting utility extracting live database audit records into structured .txt and .html audit summaries."),
        ("Deterministic Test Data", "Pre-configured mock entities (Bella Italia, Hope Food Bank) ensure tests are 100% reproducible across machines."),
        ("Zero Flaky Tests", "In-memory database isolation and asynchronous task awaits guarantee zero flakiness across test cycles.")
    ]
    add_bullet_list_large(tf_r, harness_bullets, font_size=12, header_color=COLOR_CYAN, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_18_testing_results(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_MATRIX_BG)
    add_header(slide, "Test Execution & Quality Metrics", "Automated Test Suite Verification (17/17 Passed)", "Concrete verification metrics and detailed breakdown of test scenarios across all 6 test suites", pill_bg=RGBColor(20, 45, 35), pill_text_col=COLOR_EMERALD)
    add_footer(slide, 18, accent_color=COLOR_EMERALD)
    
    # Glowing High-Contrast KPI Banner
    banner = add_card(slide, Inches(0.8), Inches(2.0), Inches(11.733), Inches(0.75), bg_color=RGBColor(16, 50, 36), border_color=COLOR_EMERALD)
    tb_b = slide.shapes.add_textbox(Inches(1.0), Inches(2.05), Inches(11.3), Inches(0.65))
    p_b = tb_b.text_frame.paragraphs[0]
    p_b.text = "✅ 100% PASS RATE: 17 of 17 Comprehensive Tests Passing  |  Duration: ~800 ms  |  Zero Failures / Zero Warnings"
    p_b.font.size = Pt(13)
    p_b.font.bold = True
    p_b.font.color.rgb = COLOR_EMERALD
    p_b.alignment = PP_ALIGN.CENTER
    
    # Table of Test Suites with larger text and high contrast
    table_shape = slide.shapes.add_table(7, 4, Inches(0.8), Inches(2.9), Inches(11.733), Inches(3.85))
    table = table_shape.table
    table.columns[0].width = Inches(2.8)
    table.columns[1].width = Inches(1.2)
    table.columns[2].width = Inches(1.2)
    table.columns[3].width = Inches(6.533)
    
    t_headers = ["Test Suite / Class", "Test Count", "Result", "Verified Invariants & Business Logic"]
    for c_idx, h_text in enumerate(t_headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(16, 50, 36)
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_GOLD
        cell.margin_top = Inches(0.05)
        cell.margin_bottom = Inches(0.05)
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.08)
        
    test_suites = [
        ("ReservationConcurrencyTests", "4 Tests", "PASSED", "Verifies pending reservation creation; prevents double-booking; automatically marks competing requests as Rejected; verifies self-healing revert to Available upon cancellation."),
        ("AdminModerationTests", "4 Tests", "PASSED", "Verifies organization approval/rejection workflows; account suspension/reactivation; verifies immutable AuditLog creation with admin operator IDs."),
        ("MaintenanceServiceTests", "3 Tests", "PASSED", "Verifies maintenance mode locking; WebSocket broadcast via SignalR; session eviction; non-admin login rejection; admin bypass validation."),
        ("FoodListingExpirationTests", "2 Tests", "PASSED", "Verifies background worker scans; marks overdue listings as Expired; ensures active and completed listings remain untouched."),
        ("ReviewServiceTests", "2 Tests", "PASSED", "Verifies reviews fail if reservation is not Completed; guarantees duplicate review rejection via composite unique constraint (ReservationId, ReviewerId)."),
        ("ReportingStatisticsTests", "2 Tests", "PASSED", "Verifies platform impact metrics (kg of food rescued, meal equivalents) calculate strictly from Completed donations, excluding cancelled/expired batches.")
    ]
    
    for r_idx, r_data in enumerate(test_suites, start=1):
        for c_idx, val in enumerate(r_data):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(22, 42, 34) if r_idx % 2 == 1 else RGBColor(15, 30, 24)
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(11)
            if c_idx == 2:
                p.font.bold = True
                p.font.color.rgb = COLOR_EMERALD
            elif c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = COLOR_CYAN
            else:
                p.font.color.rgb = COLOR_TEXT_LIGHT
            cell.margin_top = Inches(0.05)
            cell.margin_bottom = Inches(0.05)
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)

def build_slide_19_deployment_devops(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_NAVY_BG)
    add_header(slide, "Release Engineering & DevOps", "Deployment Strategy, Migrations & Environment Setup", "Production deployment pipeline, automated database migrations, and pre-seeded demonstration accounts", pill_bg=RGBColor(25, 40, 70), pill_text_col=COLOR_CYAN)
    add_footer(slide, 19, accent_color=COLOR_CYAN)
    
    col_w = Inches(3.75)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    deploy_cards = [
        ("🗄️ Database Migrations & Seeding", COLOR_EMERALD, [
            ("Code-First Migrations", "Automated EF Core migrations tracking schema versioning (dotnet ef database update)."),
            ("Automated DbInitializer", "Initializes database schema and automatically creates roles and reference seed data."),
            ("Ready-to-Demo Accounts", "Pre-seeds fully configured personas (Admin, Mario Italian Restaurant, Sarah Bakery, Hope Food Bank)."),
            ("LocalDB & SQL Express", "Supports lightweight SQL Server LocalDB for development and SQL Server 2022 for production.")
        ]),
        
        ("⚙️ Configuration & Environment", COLOR_CYAN, [
            ("appsettings.json", "Centralized configuration for ConnectionStrings, JwtSettings, and Logging policies."),
            ("Environment Overrides", "Supports environment variable overrides (ConnectionStrings__DefaultConnection) for containerization."),
            ("Static File Serving", "ASP.NET Core StaticFiles middleware serving optimized modular SPA from wwwroot."),
            ("Health Check Endpoints", "Built-in /health endpoints verifying database connectivity and WebSocket responsiveness.")
        ]),
        
        ("🚀 Production Hosting Architectures", COLOR_PURPLE, [
            ("Docker Containerization", "Multi-stage Dockerfile packaging .NET 10 Web API into lightweight, secure Linux alpine images."),
            ("Cloud Hosting Targets", "Ready for deployment on Azure App Services, AWS Elastic Beanstalk, or Linux VMs with Nginx reverse proxy."),
            ("Windows Server & IIS", "Fully compatible with Windows Server IIS hosting with ASP.NET Core Hosting Bundle."),
            ("SSL / TLS Encryption", "Strict HTTPS redirection and HSTS headers enforced across all production endpoints.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(deploy_cards):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_NAVY_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.18), Inches(2.15), col_w - Inches(0.36), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11.5, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_20_maintenance_operations(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_PLUM_BG)
    add_header(slide, "The Maintain Stage", "Real-Time System Maintenance & Operational Governance", "Live WebSocket session eviction, administrative bypass, automated self-healing, and health audits", pill_bg=RGBColor(50, 20, 35), pill_text_col=COLOR_ROSE)
    add_footer(slide, 20, accent_color=COLOR_ROSE)
    
    col_w = Inches(3.75)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    maint_cards = [
        ("🔒 Real-Time Maintenance Mode", COLOR_ROSE, [
            ("Live WebSocket Eviction", "Activating maintenance pushes an instant SignalR broadcast. Connected non-admin users are immediately redirected to the Maintenance Screen without a page refresh!"),
            ("Guarded Authentication", "Login attempts by non-administrators are blocked with clear localized maintenance notices."),
            ("Admin Bypass & Banner", "Administrators retain full access to test hotfixes and database upgrades, with a persistent top banner indicating active maintenance."),
            ("Instant Global Unlock", "Deactivation instantly unlocks the platform for all users.")
        ]),
        
        ("🔄 Self-Healing & Fault Recovery", COLOR_EMERALD, [
            ("Automated Listing Recovery", "If a charity cancels an accepted reservation, the listing status automatically reverts to Available so food is never wasted."),
            ("Background Worker Resilience", "Hosted services isolate failures with try-catch logic, preventing transient SQL timeouts from crashing background sweeps."),
            ("Concurrency Retry Handlers", "DbUpdateConcurrencyException is caught gracefully; returns human-friendly feedback rather than raw 500 errors."),
            ("Database Integrity", "Foreign key cascade rules prevent orphaned reviews or notifications.")
        ]),
        
        ("📊 Health Monitoring & Audit Reports", COLOR_GOLD, [
            ("PowerShell Audit Exporter", "export_activity.ps1 generates structured HTML and text reports tracking all platform actions."),
            ("Real-Time Activity Logs", "Inspects user suspensions, reactivations, maintenance toggles, and KYC approvals."),
            ("Index Optimization", "Periodic database maintenance scripts to rebuild fragmented indexes on high-churn tables (FoodListings, Reservations)."),
            ("Log Retention Policy", "Automated archiving of stale audit records to cold storage to maintain high transaction throughput.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(maint_cards):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_PLUM_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.18), Inches(2.15), col_w - Inches(0.36), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11.5, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_21_future_roadmap(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_INDIGO_BG)
    add_header(slide, "Platform Evolution", "Future Technical Roadmap & Scalability Vision", "Next-generation enhancements to expand FoodBridge into a national AI-powered humanitarian network", pill_bg=RGBColor(35, 30, 75), pill_text_col=COLOR_PURPLE)
    add_footer(slide, 21, accent_color=COLOR_PURPLE)
    
    col_w = Inches(2.78)
    col_h = Inches(4.75)
    lefts = [Inches(0.8), Inches(3.78), Inches(6.76), Inches(9.74)]
    
    phases = [
        ("Phase 1: AI Shelf-Life Prediction", COLOR_CYAN, [
            ("Machine Learning Models", "Integrate predictive models estimating precise food safety windows based on ambient Egyptian weather and dish type."),
            ("Smart Expiration Adjustment", "Dynamically suggests realistic pickup deadlines based on historical transport times."),
            ("Donation Forecasting", "Predicts surplus spikes during Ramadan, holidays, and wedding seasons.")
        ]),
        
        ("Phase 2: IoT Cold-Chain Monitoring", COLOR_EMERALD, [
            ("Smart Temperature Sensors", "Bluetooth/RFID temperature sensors for high-risk dairy, poultry, and cooked meals."),
            ("Real-Time Spoilage Alerts", "SignalR alerts triggered if food temperature crosses safe safety thresholds during transport."),
            ("Cold-Chain Certification", "Digital badge awarded to charities maintaining compliant refrigerated transport vans.")
        ]),
        
        ("Phase 3: Logistics Fleet Dispatch", COLOR_GOLD, [
            ("Native Mobile Apps", "Dedicated Flutter / React Native applications for volunteer drivers and field collectors."),
            ("Third-Party Delivery APIs", "Automated integration with local courier fleets (Bosta, Mylerz) to sponsor surplus meal deliveries."),
            ("Dynamic Route Optimization", "Optimizes driver collection routes across multiple restaurants in one delivery run.")
        ]),
        
        ("Phase 4: Corporate ESG & Credits", COLOR_PURPLE, [
            ("Certified ESG Reports", "Audited environmental reporting for corporate hotel chains and restaurant franchises."),
            ("Carbon Credit Verification", "Quantifies verified landfill methane prevention for national carbon credit schemes."),
            ("Tax Deductibility Receipts", "Automated tax deduction certificates for corporate philanthropic compliance.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(phases):
        l = lefts[idx]
        add_card(slide, l, Inches(2.0), col_w, col_h, bg_color=THEME_INDIGO_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.15), Inches(2.15), col_w - Inches(0.3), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(6))

def build_slide_22_conclusion(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, THEME_EMERALD_BG)
    
    # Header Tag
    tb_tag = slide.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.7), Inches(0.45))
    p_tag = tb_tag.text_frame.paragraphs[0]
    p_tag.text = "PROJECT SUMMARY & CAPSTONE DEFENSE"
    p_tag.font.size = Pt(12)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_GOLD
    
    # Title - 32pt bold
    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(1.05), Inches(11.7), Inches(0.9))
    p_title = tb_title.text_frame.paragraphs[0]
    p_title.text = "FoodBridge: Empowering Egypt's Zero-Waste Future"
    p_title.font.size = Pt(32)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_WHITE
    
    # 3 Summary Cards with rich backgrounds
    col_w = Inches(3.75)
    col_h = Inches(3.6)
    lefts = [Inches(0.8), Inches(4.8), Inches(8.8)]
    
    summaries = [
        ("🏆 Technical Excellence", COLOR_EMERALD, [
            ("Clean Architecture", "Rigorous 4-layer separation of concerns in .NET 10 (C# 13)."),
            ("Zero Double-Booking", "RowVersion optimistic concurrency token prevents race conditions."),
            ("Real-Time WebSockets", "SignalR Core delivers instant push alerts and live session eviction."),
            ("100% Passing Tests", "17/17 automated xUnit tests passing with comprehensive PowerShell test harnesses.")
        ]),
        
        ("🌍 Real-World Impact", COLOR_GOLD, [
            ("Fighting Hunger", "Directly channels nutritious commercial food surplus to community shelters."),
            ("Preventing Methane", "Reduces organic landfill decomposition and greenhouse gas footprint."),
            ("Egypt Vision 2030", "Contributes directly to national digital transformation and social solidarity goals."),
            ("7 Strategic Hubs", "Operational coverage across Greater Cairo, Alexandria, Delta, and Upper Egypt.")
        ]),
        
        ("🛡️ Operational Reliability", COLOR_CYAN, [
            ("Real-Time Maintenance", "Instant WebSocket eviction and admin bypass for zero-downtime upgrades."),
            ("Self-Healing Workflows", "Automatic listing reversion preserves food availability if reservations cancel."),
            ("Regulatory Compliance", "Mandatory KYC document verification and immutable audit logging."),
            ("Future-Ready Architecture", "Designed for seamless scaling into IoT cold-chains and mobile driver apps.")
        ])
    ]
    
    for idx, (title, accent, bullets) in enumerate(summaries):
        l = lefts[idx]
        add_card(slide, l, Inches(2.05), col_w, col_h, bg_color=THEME_EMERALD_CARD, border_color=accent, top_accent_color=accent)
        tb = slide.shapes.add_textbox(l + Inches(0.18), Inches(2.2), col_w - Inches(0.36), col_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(10)
        
        add_bullet_list_large(tf, bullets, font_size=11, header_color=accent, text_color=COLOR_TEXT_LIGHT, space_after=Pt(5))
        
    # Bottom Defense Note & Q&A Callout
    banner = add_card(slide, Inches(0.8), Inches(5.85), Inches(11.733), Inches(0.95), bg_color=RGBColor(16, 50, 36), border_color=COLOR_GOLD)
    tb_qa = slide.shapes.add_textbox(Inches(1.0), Inches(5.9), Inches(11.3), Inches(0.85))
    tf_qa = tb_qa.text_frame
    tf_qa.word_wrap = True
    
    p1 = tf_qa.paragraphs[0]
    p1.text = "Thank You! Questions & Live System Demonstration"
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_GOLD
    p1.alignment = PP_ALIGN.CENTER
    
    p2 = tf_qa.add_paragraph()
    p2.text = "Digital Egypt Pioneers Initiative (DEPI) Capstone Defense  •  Lead Team: AOPS Team  •  GitHub: github.com/AbdallahAhmed244/FULL-STACK-DEPI"
    p2.font.size = Pt(11)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(3)
    
    add_footer(slide, 22, accent_color=COLOR_GOLD)

# ==============================================================================
# MAIN EXECUTION ROUTINE
# ==============================================================================

def main():
    print("=" * 60)
    print("  FOODBRIDGE PLATFORM - PPTX GENERATOR (CAPABLE COLORS & LARGE SIZES)")
    print("=" * 60)
    
    prs = create_presentation()
    
    print("Building Slide 1: Title Slide (DEPI Capstone)...")
    build_slide_1_title(prs)
    
    print("Building Slide 2: Executive Summary & SDLC Roadmap...")
    build_slide_2_agenda(prs)
    
    print("Building Slide 3: Problem Statement & Egyptian Context...")
    build_slide_3_problem(prs)
    
    print("Building Slide 4: Project Objectives & UN SDGs...")
    build_slide_4_objectives(prs)
    
    print("Building Slide 5: Stakeholder Analysis & User Personas...")
    build_slide_5_stakeholders(prs)
    
    print("Building Slide 6: Functional Requirements (FRs)...")
    build_slide_6_functional_reqs(prs)
    
    print("Building Slide 7: Non-Functional Requirements (NFRs)...")
    build_slide_7_non_functional_reqs(prs)
    
    print("Building Slide 8: System Analysis & Actor Use Cases...")
    build_slide_8_use_case_modeling(prs)
    
    print("Building Slide 9: Entity Lifecycles & State Machines...")
    build_slide_9_state_machines(prs)
    
    print("Building Slide 10: Clean Architecture Solution Structure...")
    build_slide_10_clean_architecture(prs)
    
    print("Building Slide 11: Database Schema & Domain ERD...")
    build_slide_11_database_design(prs)
    
    print("Building Slide 12: Optimistic Concurrency Control Engine...")
    build_slide_12_concurrency_control(prs)
    
    print("Building Slide 13: Modular Frontend (12 ES6 Modules)...")
    build_slide_13_frontend_modular(prs)
    
    print("Building Slide 14: Geospatial Egypt Coverage Map...")
    build_slide_14_geospatial_egypt(prs)
    
    print("Building Slide 15: SignalR Real-Time & Background Services...")
    build_slide_15_realtime_background(prs)
    
    print("Building Slide 16: Security, KYC & Audit Governance...")
    build_slide_16_security_governance(prs)
    
    print("Building Slide 17: Testing Strategy & Test Harnesses...")
    build_slide_17_testing_strategy(prs)
    
    print("Building Slide 18: Test Execution Results (17/17 Passed)...")
    build_slide_18_testing_results(prs)
    
    print("Building Slide 19: Release Engineering & DevOps Pipeline...")
    build_slide_19_deployment_devops(prs)
    
    print("Building Slide 20: Operations & System Maintenance Mode...")
    build_slide_20_maintenance_operations(prs)
    
    print("Building Slide 21: Future Roadmap & Platform Evolution...")
    build_slide_21_future_roadmap(prs)
    
    print("Building Slide 22: Conclusion & Capstone Defense...")
    build_slide_22_conclusion(prs)
    
    output_filename = "FoodBridge_Final_Project_Presentation.pptx"
    prs.save(output_filename)
    abs_path = os.path.abspath(output_filename)
    
    print("=" * 60)
    print(f"SUCCESS: Presentation successfully generated with rich capable backgrounds & larger typography!")
    print(f"Output File: {abs_path}")
    print(f"File Size: {os.path.getsize(abs_path):,} bytes")
    print(f"Total Slides: {len(prs.slides)}")
    print("=" * 60)

if __name__ == "__main__":
    main()
