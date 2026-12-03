#!/usr/bin/env python3
"""Generate the project presentation using the repository's recorded facts."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "report" / "twin-jet-project-presentation.pptx"

NAVY = RGBColor(14, 30, 50)
NAVY_LIGHT = RGBColor(25, 47, 70)
TEAL = RGBColor(32, 190, 174)
CYAN = RGBColor(116, 218, 228)
ORANGE = RGBColor(255, 170, 91)
RED = RGBColor(239, 112, 111)
WHITE = RGBColor(246, 249, 252)
PALE = RGBColor(196, 209, 222)
MID = RGBColor(125, 147, 168)
DARK = RGBColor(10, 23, 39)

SW, SH = 13.333, 7.5


def rgb(hex_value: str) -> RGBColor:
    return RGBColor.from_string(hex_value)


def text(slide, x, y, w, h, value, size=18, color=WHITE, bold=False,
         font="Aptos", align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP,
         margin=0.03, italic=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin)
    tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_after = Pt(0)
    r = p.add_run()
    r.text = value
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return box


def rect(slide, x, y, w, h, fill, radius=True, line=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(
        shape_type, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background() if line is None else None
    if line is not None:
        shape.line.color.rgb = line
        shape.line.width = Pt(1)
    return shape


def line(slide, x1, y1, x2, y2, color=TEAL, width=2, dash=None):
    shape = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    shape.line.color.rgb = color
    shape.line.width = Pt(width)
    if dash is not None:
        shape.line.dash_style = dash
    return shape


def new_slide(prs, number, title, kicker=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = NAVY
    rect(slide, 0, 0, SW, 0.08, TEAL, radius=False)
    if kicker:
        text(slide, 0.62, 0.35, 11.8, 0.28, kicker.upper(), 10, TEAL, True)
    text(slide, 0.62, 0.72, 12.0, 0.55, title, 26, WHITE, True)
    line(slide, 0.65, 1.38, 12.68, 1.38, NAVY_LIGHT, 1)
    text(slide, 0.65, 7.12, 10.8, 0.18,
         "PARALLEL SUPERSONIC JETS  •  PROJECT UPDATE", 8, MID, True)
    text(slide, 12.1, 7.08, 0.55, 0.24, f"{number:02d}", 10, CYAN, True,
         align=PP_ALIGN.RIGHT)
    return slide


def card(slide, x, y, w, h, heading, body, accent=TEAL,
         body_size=15, heading_size=15):
    rect(slide, x, y, w, h, NAVY_LIGHT)
    rect(slide, x, y, 0.06, h, accent, radius=False)
    text(slide, x + 0.2, y + 0.15, w - 0.38, 0.32,
         heading, heading_size, accent, True)
    text(slide, x + 0.2, y + 0.55, w - 0.4, h - 0.68,
         body, body_size, WHITE)


def bullet_list(slide, x, y, w, items, size=16, color=WHITE, gap=0.66,
                bullet_color=TEAL):
    for i, item in enumerate(items):
        yy = y + i * gap
        dot = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(x), Inches(yy + 0.12), Inches(0.10), Inches(0.10)
        )
        dot.fill.solid()
        dot.fill.fore_color.rgb = bullet_color
        dot.line.fill.background()
        text(slide, x + 0.22, yy, w - 0.22, gap - 0.06, item, size, color)


def add_nozzle_schematic(slide, x, y, scale=1.0, labels=True):
    """Illustrative schematic; deliberately not an output from CFD."""
    bx, by = x, y
    # Twin nozzle exits and the paired jet envelopes, viewed from above.
    for cy in (by + 0.68 * scale, by + 1.58 * scale):
        rect(slide, bx, cy - 0.16 * scale, 0.72 * scale, 0.32 * scale,
             NAVY_LIGHT, radius=False, line=CYAN)
        line(slide, bx + 0.72 * scale, cy, bx + 2.85 * scale, cy,
             TEAL, max(1, int(4 * scale)))
        line(slide, bx + 0.72 * scale, cy - 0.16 * scale,
             bx + 2.85 * scale, cy - 0.40 * scale, CYAN, 1)
        line(slide, bx + 0.72 * scale, cy + 0.16 * scale,
             bx + 2.85 * scale, cy + 0.40 * scale, CYAN, 1)
        dot = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(bx + 2.70 * scale), Inches(cy - 0.05 * scale),
            Inches(0.10 * scale), Inches(0.10 * scale)
        )
        dot.fill.solid()
        dot.fill.fore_color.rgb = ORANGE
        dot.line.fill.background()
    if labels:
        text(slide, bx, by + 2.03 * scale, 0.8 * scale, 0.25 * scale,
             "NOZZLES", 9, PALE, True)
        text(slide, bx + 1.0 * scale, by + 2.03 * scale, 1.9 * scale,
             0.28 * scale, "parallel jet axes", 9, PALE)
        line(slide, bx + 0.28 * scale, by + 2.32 * scale,
             bx + 0.28 * scale, by + 2.68 * scale, ORANGE, 1)
        line(slide, bx + 0.28 * scale, by + 2.32 * scale,
             bx + 0.28 * scale, by + 2.32 * scale, ORANGE, 1)
        text(slide, bx + 0.4 * scale, by + 2.35 * scale, 1.35 * scale,
             0.24 * scale, "spacing S", 9, ORANGE, True)


def build():
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    prs.core_properties.title = (
        "Flow Dynamics and Jet-Jet Interaction in Parallel Supersonic Jets"
    )
    prs.core_properties.subject = "Project presentation and progress update"
    prs.core_properties.author = "Nir Nawaz Parvez"
    prs.core_properties.keywords = "supersonic jets, CFD, OpenFOAM, twin jets"

    # 1 — Cover
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = NAVY
    rect(slide, 0, 0, SW, 0.10, TEAL, radius=False)
    text(slide, 0.75, 0.65, 6.7, 0.35, "FINAL-YEAR CFD PROJECT  /  PROGRESS PRESENTATION",
         11, TEAL, True)
    text(slide, 0.72, 1.35, 7.0, 1.65,
         "Flow Dynamics and\nJet–Jet Interaction", 34, WHITE, True)
    text(slide, 0.75, 3.18, 6.6, 0.65,
         "in Parallel Supersonic Jets", 25, CYAN, True)
    line(slide, 0.78, 4.12, 6.2, 4.12, NAVY_LIGHT, 2)
    text(slide, 0.78, 4.38, 5.8, 0.38, "Nir Nawaz Parvez  •  Roll No. 23ME8025",
         16, WHITE, True)
    text(slide, 0.78, 4.85, 5.8, 0.35, "Guide: Prof. Saif Akram",
         15, PALE)
    text(slide, 0.78, 6.55, 5.8, 0.28,
         "Department of Mechanical Engineering  |  NIT Durgapur",
         10, MID)
    rect(slide, 7.65, 1.35, 4.8, 4.65, NAVY_LIGHT)
    text(slide, 8.00, 1.68, 4.1, 0.35, "TWIN ROUND-JET CONCEPT", 11, TEAL, True)
    add_nozzle_schematic(slide, 8.15, 2.15, scale=1.08)
    text(slide, 8.00, 5.35, 4.0, 0.34,
         "Illustrative schematic — not CFD output", 10, ORANGE, italic=True)

    # 2 — question and objectives
    slide = new_slide(prs, 2, "The question: what does nozzle spacing change?",
                      "01 / Research focus")
    rect(slide, 0.72, 1.72, 11.9, 1.12, NAVY_LIGHT)
    text(slide, 1.02, 1.94, 11.25, 0.6,
         "How does centre-to-centre spacing affect near-field interaction of two parallel supersonic round jets?",
         22, WHITE, True, valign=MSO_ANCHOR.MIDDLE)
    card(slide, 0.76, 3.18, 3.78, 2.45, "CONTROLLED VARIABLE",
         "Spacing ratio S/D\n\nPlanned cases: 2, 3, 4", TEAL, 17)
    card(slide, 4.77, 3.18, 3.78, 2.45, "KEEP CONSTANT",
         "Nozzle geometry, exit conditions, solver setup and post-processing approach",
         CYAN, 16)
    card(slide, 8.78, 3.18, 3.78, 2.45, "COMPARE",
         "Shock-cell structure, pressure, velocity, turbulent kinetic energy and a defined mixing measure",
         ORANGE, 15)
    text(slide, 0.9, 6.08, 11.7, 0.48,
         "Engineering principle: change one parameter at a time, then compare like-for-like outputs.",
         16, PALE, True, align=PP_ALIGN.CENTER)

    # 3 — literature
    slide = new_slide(prs, 3, "What the supplied literature contributes",
                      "02 / Literature context")
    card(slide, 0.76, 1.74, 5.78, 3.72,
         "Khan, Akram & Kumar (2020)",
         "Experimental twin jets at nominal Mach 1.6.\n\n"
         "Vortex-generator orientation changed spreading and decay; "
         "reported supersonic-core-length reductions were about 58.5–85%.\n\n"
         "Relevance: twin-jet mixing responds strongly to flow and geometry details.",
         TEAL, 16, 16)
    card(slide, 6.78, 1.74, 5.78, 3.72,
         "Xie et al. (2016)",
         "Numerical + PIV study of parallel round jets; RNG k–ε RANS.\n\n"
         "Examined spacing 2D–20D and pressure ratios 3.4, 6.8 and 8.1; "
         "spacing and pressure ratio affected interaction and merge/combine locations.\n\n"
         "Relevance: motivates a controlled spacing comparison and validation.",
         CYAN, 15, 16)
    rect(slide, 0.78, 5.78, 11.72, 0.72, NAVY_LIGHT)
    text(slide, 1.02, 5.95, 11.2, 0.38,
         "Our proposed study: S/D = 2, 3, 4 at one provisional operating point — not a direct reproduction of either paper.",
         15, ORANGE, True)

    # 4 — configuration
    slide = new_slide(prs, 4, "Proposed baseline and spacing matrix",
                      "03 / Problem definition")
    card(slide, 0.76, 1.72, 4.0, 3.95,
         "BASELINE INPUTS",
         "Air; γ = 1.4; R = 287 J/(kg·K)\n\n"
         "Design exit Mach: 1.5\n"
         "Exit diameter D: 20 mm\n"
         "Total temperature T₀: 300 K\n"
         "Ambient pressure: 101.325 kPa abs\n\n"
         "Assumptions require guide approval.",
         TEAL, 15)
    text(slide, 5.12, 1.83, 6.8, 0.35, "CENTRE-TO-CENTRE SPACING", 12, PALE, True)
    rows = [("S/D = 2", "40 mm", TEAL), ("S/D = 3", "60 mm", CYAN),
            ("S/D = 4", "80 mm", ORANGE)]
    for i, (label, distance, accent) in enumerate(rows):
        yy = 2.35 + i * 0.92
        rect(slide, 5.12, yy, 6.8, 0.70, NAVY_LIGHT)
        text(slide, 5.38, yy + 0.15, 2.5, 0.35, label, 19, accent, True)
        text(slide, 8.0, yy + 0.15, 3.4, 0.35, distance, 19, WHITE, True,
             align=PP_ALIGN.RIGHT)
    text(slide, 5.18, 5.50, 6.8, 0.54,
         "S is measured between nozzle centre axes; D is the exit diameter.",
         14, PALE)
    rect(slide, 0.78, 6.12, 11.76, 0.48, NAVY_LIGHT)
    text(slide, 0.98, 6.20, 11.35, 0.28,
         "Nozzle contour details and external-domain dimensions are additional modelling assumptions.",
         13, ORANGE, True)

    # 5 — calculation
    slide = new_slide(prs, 5, "Analytical calculations: the design check",
                      "04 / Ideal-gas baseline")
    values = [
        ("p₀", "371.97 kPa", "stagnation pressure"),
        ("Tₑ", "206.90 K", "exit static temperature"),
        ("Uₑ", "432.49 m/s", "exit speed"),
        ("ṁ", "0.23185 kg/s", "mass flow per jet"),
    ]
    for i, (symbol, val, desc) in enumerate(values):
        xx = 0.78 + (i % 2) * 3.15
        yy = 1.82 + (i // 2) * 1.62
        rect(slide, xx, yy, 2.85, 1.30, NAVY_LIGHT)
        text(slide, xx + 0.2, yy + 0.12, 2.4, 0.25, symbol, 12, TEAL, True)
        text(slide, xx + 0.2, yy + 0.38, 2.45, 0.38, val, 20, WHITE, True)
        text(slide, xx + 0.2, yy + 0.88, 2.45, 0.24, desc, 11, PALE)
    rect(slide, 7.35, 1.82, 5.15, 2.92, NAVY_LIGHT)
    text(slide, 7.68, 2.10, 4.45, 0.35, "WHAT WAS CALCULATED", 12, CYAN, True)
    bullet_list(slide, 7.7, 2.58, 4.45, [
        "Isentropic exit state and area ratio",
        "Estimated throat diameter: 18.44 mm",
        "Reynolds number: 1.079 × 10⁶",
        "Ideal momentum thrust: 100.27 N per jet",
    ], size=14, gap=0.48)
    rect(slide, 0.78, 5.40, 11.72, 0.94, RGBColor(69, 49, 45))
    text(slide, 1.04, 5.60, 11.15, 0.52,
         "Important: these are isentropic analytical estimates — not CFD predictions, measured data, or shock/mixing results.",
         17, ORANGE, True, valign=MSO_ANCHOR.MIDDLE)
    text(slide, 0.88, 6.53, 11.4, 0.25,
         "Ideal expansion assumed: pₑ = p∞ = 101.325 kPa absolute; perfect-gas air.",
         11, MID)

    # 6 — workflow / model geometry
    slide = new_slide(prs, 6, "CFD workflow and current case setup",
                      "05 / Method")
    steps = [
        ("1", "Geometry", "Twin circular CD nozzles"),
        ("2", "Mesh", "Gmsh 3D tetrahedral pilot"),
        ("3", "Solver", "OpenFOAM v1912"),
        ("4", "Inspect", "VTK → ParaView"),
    ]
    for i, (n, head, body) in enumerate(steps):
        xx = 0.78 + i * 3.05
        rect(slide, xx, 1.80, 2.65, 1.22, NAVY_LIGHT)
        text(slide, xx + 0.18, 1.97, 0.42, 0.38, n, 18, TEAL, True)
        text(slide, xx + 0.68, 1.95, 1.78, 0.32, head, 15, WHITE, True)
        text(slide, xx + 0.68, 2.36, 1.77, 0.48, body, 11, PALE)
        if i < 3:
            line(slide, xx + 2.69, 2.40, xx + 2.98, 2.40, TEAL, 2)
    rect(slide, 0.78, 3.42, 5.52, 2.62, NAVY_LIGHT)
    text(slide, 1.03, 3.66, 4.9, 0.32, "STARTER GEOMETRY", 12, CYAN, True)
    bullet_list(slide, 1.04, 4.12, 4.95, [
        "15° diverging / 30° converging half-angle",
        "2 mm throat land; inlet radius 15 mm",
        "Domain: 20D downstream; ±5D and ±4D",
    ], size=13, gap=0.53)
    rect(slide, 6.58, 3.42, 5.92, 2.62, NAVY_LIGHT)
    text(slide, 6.86, 3.66, 5.15, 0.32, "WHAT THE CASE IS FOR", 12, TEAL, True)
    text(slide, 6.86, 4.13, 5.18, 1.46,
         "A starter pipeline to generate a 3D mesh, initialize the transient solver, and export fields.\n\n"
         "Contour fields from the short pilot are not reliable project findings.",
         16, WHITE)
    text(slide, 0.88, 6.36, 11.5, 0.30,
         "Geometry, mesh extents and turbulence inputs not specified in the brief are provisional assumptions.",
         12, ORANGE, True)

    # 7 — numerics
    slide = new_slide(prs, 7, "Numerical model: what is being solved",
                      "06 / OpenFOAM case")
    card(slide, 0.78, 1.78, 3.76, 2.05,
         "SOLVER", "rhoCentralFoam\nTransient, compressible, shock-capturing formulation\nTarget: OpenFOAM v1912",
         TEAL, 15)
    card(slide, 4.78, 1.78, 3.76, 2.05,
         "TURBULENCE", "3D RANS\nk–ω SST\nInlet turbulence estimated at 5% intensity",
         CYAN, 15)
    card(slide, 8.78, 1.78, 3.76, 2.05,
         "BOUNDARIES", "Total pressure + total temperature inlet\nAmbient far-field pressure\nNo-slip, adiabatic walls",
         ORANGE, 15)
    rect(slide, 0.78, 4.28, 11.75, 1.38, NAVY_LIGHT)
    text(slide, 1.06, 4.51, 11.2, 0.32,
         "Why transient and compressible?", 15, TEAL, True)
    text(slide, 1.06, 4.93, 11.1, 0.58,
         "The target flow is supersonic and contains strong density / pressure changes and moving shock structures. "
         "The chosen solver is intended for compressible transient flow; the model still needs verification and validation.",
         15, WHITE)
    text(slide, 0.94, 6.08, 11.2, 0.60,
         "A turbulence model approximates unresolved turbulence; it does not resolve every turbulent scale or screech phenomenon.",
         13, PALE, italic=True)

    # 8 — pilot facts
    slide = new_slide(prs, 8, "Pilot run: execution worked; mesh quality did not",
                      "07 / Evidence and limitation")
    stats = [
        ("171,569", "tetrahedral cells", CYAN),
        ("0.2 ms", "simulated time", TEAL),
        ("~568 s", "single-process runtime", ORANGE),
    ]
    for i, (value, label, accent) in enumerate(stats):
        xx = 0.78 + i * 3.95
        rect(slide, xx, 1.86, 3.55, 1.24, NAVY_LIGHT)
        text(slide, xx + 0.2, 2.02, 3.12, 0.43, value, 23, accent, True,
             align=PP_ALIGN.CENTER)
        text(slide, xx + 0.2, 2.55, 3.12, 0.30, label, 13, PALE,
             align=PP_ALIGN.CENTER)
    rect(slide, 0.78, 3.46, 5.55, 2.22, RGBColor(69, 49, 45))
    text(slide, 1.06, 3.70, 4.9, 0.34, "MESH CHECK FAILED", 14, RED, True)
    bullet_list(slide, 1.08, 4.18, 4.93, [
        "310 underdetermined cells reported",
        "Cell-determinant check failed",
    ], size=15, gap=0.58, bullet_color=RED)
    rect(slide, 6.70, 3.46, 5.80, 2.22, NAVY_LIGHT)
    text(slide, 6.98, 3.70, 5.1, 0.34, "WHAT THE PILOT DEMONSTRATES", 13, TEAL, True)
    bullet_list(slide, 6.98, 4.18, 5.13, [
        "Solver case can start and reach its short end time",
        "Fields can be exported for inspection",
    ], size=14, gap=0.58)
    text(slide, 0.94, 6.12, 11.3, 0.45,
         "It does NOT demonstrate mesh independence, validation, developed flow, or trustworthy contours.",
         15, ORANGE, True, align=PP_ALIGN.CENTER)

    # 9 — result status
    slide = new_slide(prs, 9, "Results status: honest separation of evidence",
                      "08 / What can be presented today")
    rect(slide, 0.78, 1.75, 5.62, 3.84, NAVY_LIGHT)
    text(slide, 1.08, 2.02, 4.9, 0.37, "COMPLETED / REPRODUCIBLE", 14, TEAL, True)
    bullet_list(slide, 1.10, 2.58, 4.95, [
        "Ideal-gas operating-point calculator",
        "Calculated S/D = 2, 3, 4 spacing matrix",
        "3D OpenFOAM starter case and one S/D = 2 pilot",
        "Solver output exported to VTK",
    ], size=15, gap=0.68)
    rect(slide, 6.70, 1.75, 5.80, 3.84, RGBColor(69, 49, 45))
    text(slide, 7.00, 2.02, 5.10, 0.37, "NOT YET AVAILABLE AS FINDINGS", 14, ORANGE, True)
    bullet_list(slide, 7.02, 2.58, 5.05, [
        "Validated Mach / pressure / velocity contours",
        "Turbulent kinetic energy comparison",
        "Mesh-independence or reference validation",
        "S/D = 3 and S/D = 4 CFD comparisons",
    ], size=15, gap=0.68, bullet_color=ORANGE)
    text(slide, 0.93, 5.93, 11.4, 0.68,
         "Therefore: no claim is made yet that one spacing mixes faster, merges earlier, or produces stronger shocks.",
         16, WHITE, True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 10 — plan
    slide = new_slide(prs, 10, "What must happen before the final conclusions",
                      "09 / Next work")
    tasks = [
        ("01", "Fix mesh quality", "Remove checkMesh failures; resolve nozzle walls and shear layers."),
        ("02", "Verify one jet", "Check mass balance, residuals, Courant number and single-nozzle behavior."),
        ("03", "Mesh sensitivity", "Compare coarse / medium / fine results using preselected profiles."),
        ("04", "Validate", "Compare a compatible quantity against a published experiment or computation."),
        ("05", "Run spacing cases", "Use the same verified setup for S/D = 2, 3 and 4."),
        ("06", "Post-process", "Define mixing/merging measure; use consistent planes, scales and averaging."),
    ]
    for i, (n, head, body) in enumerate(tasks):
        col, row = i % 2, i // 2
        xx = 0.80 + col * 6.0
        yy = 1.72 + row * 1.40
        rect(slide, xx, yy, 5.63, 1.13, NAVY_LIGHT)
        text(slide, xx + 0.18, yy + 0.18, 0.55, 0.35, n, 15, TEAL, True)
        text(slide, xx + 0.80, yy + 0.15, 4.45, 0.28, head, 15, WHITE, True)
        text(slide, xx + 0.80, yy + 0.53, 4.48, 0.48, body, 12, PALE)
    rect(slide, 0.82, 6.12, 11.60, 0.45, RGBColor(69, 49, 45))
    text(slide, 1.03, 6.20, 11.15, 0.28,
         "Immediate decision: agree with the guide on operating conditions, geometry assumptions and available compute.",
         13, ORANGE, True)

    # 11 — summary and discussion prompt
    slide = new_slide(prs, 11, "Take-home message & discussion",
                      "10 / Closing")
    rect(slide, 0.80, 1.80, 7.20, 3.95, NAVY_LIGHT)
    text(slide, 1.12, 2.10, 6.4, 0.40, "THREE THINGS TO REMEMBER", 14, TEAL, True)
    bullet_list(slide, 1.14, 2.70, 6.3, [
        "The research question is a controlled comparison of nozzle spacing.",
        "The analytical design point and OpenFOAM pilot are documented.",
        "The pilot is not yet a validated CFD result; mesh work comes first.",
    ], size=17, gap=0.88)
    rect(slide, 8.38, 1.80, 4.08, 3.95, RGBColor(25, 61, 75))
    text(slide, 8.73, 2.12, 3.35, 0.40, "GUIDANCE REQUESTED", 13, CYAN, True)
    text(slide, 8.73, 2.70, 3.30, 2.12,
         "1  Confirm the operating point\n\n"
         "2  Approve geometry / domain assumptions\n\n"
         "3  Recommend validation data and compute resources",
         16, WHITE)
    text(slide, 0.95, 6.18, 11.5, 0.42,
         "Thank you  •  Questions", 22, WHITE, True, align=PP_ALIGN.CENTER)

    # 12 — references
    slide = new_slide(prs, 12, "References and project files",
                      "Appendix / Sources")
    card(slide, 0.78, 1.75, 11.72, 1.50,
         "Khan, A., Akram, S. & Kumar, R. (2020)",
         "Experimental study on enhancement of supersonic twin-jet mixing by vortex generators. "
         "Aerospace Science and Technology, 96, 105521. DOI: 10.1016/j.ast.2019.105521",
         TEAL, 14, 15)
    card(slide, 0.78, 3.52, 11.72, 1.50,
         "Xie, Z., Xie, J., Jiang, W. & Du, W. (2016)",
         "Numerical and Experimental Investigation of Near-Field Mixing in Parallel Dual Round Jets. "
         "International Journal of Aerospace Engineering, Article 7935101. DOI: 10.1155/2016/7935101",
         CYAN, 14, 15)
    rect(slide, 0.78, 5.38, 11.72, 0.88, NAVY_LIGHT)
    text(slide, 1.04, 5.58, 11.1, 0.45,
         "Project repository: calculations, OpenFOAM starter case, pilot record, thesis draft and this presentation.",
         14, WHITE)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUTPUT)
    print(f"Created {OUTPUT}")
    print(f"Slides: {len(prs.slides)}")


if __name__ == "__main__":
    build()
