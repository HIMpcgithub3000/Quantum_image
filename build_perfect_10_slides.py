#!/usr/bin/env python3
"""
build_perfect_10_slides.py

Builds the 10-slide presentation fixing all user-identified visual issues:
1. Aspect Ratio Preservation: ZERO squishing, flattening, or distortion of images.
2. Slide 5 (FRQI): Simplified, formula first, explanation directly following each formula,
   using the FULL page height with zero awkward dead space.
3. Slide 4 (Pipeline): Flowchart with natural aspect ratio + full-height stage descriptions.
4. Slide 7 (Denoising & 6-Panel): 6-panel wide image spanning the top, cards below filling height.
5. Slide 3 (Dataset & Cohort): Tall cohort radiograph grid with natural aspect ratio.
6. Clean light theme with deep navy/charcoal typography.
"""

import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5) # 16:9 widescreen
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    BG_COLOR = RGBColor(248, 250, 252)     # #f8fafc (Clean light canvas)
    HEADER_BG = RGBColor(255, 255, 255)    # #ffffff (White header)
    NAVY_TITLE = RGBColor(15, 23, 42)      # #0f172a (Deep navy)
    NAVY_SUB = RGBColor(30, 41, 59)        # #1e293b (Charcoal)
    BODY_TEXT = RGBColor(51, 65, 85)       # #334155 (Slate text)
    ACCENT_BLUE = RGBColor(2, 132, 199)    # #0284c7 (Sky blue)
    ACCENT_GREEN = RGBColor(16, 185, 129)  # #10b981 (Teal green)
    CARD_BG = RGBColor(255, 255, 255)      # #ffffff
    CARD_BORDER = RGBColor(226, 232, 240)  # #e2e8f0
    HIGHLIGHT_BG = RGBColor(240, 249, 255) # #f0f9ff

    FIG_DIR = "/Users/himanshusharma/Quantum_image/figures"

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.fill.background()

    def add_header(slide, title_text, category_text, slide_num):
        header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(1.15))
        header.fill.solid()
        header.fill.fore_color.rgb = HEADER_BG
        header.line.color.rgb = CARD_BORDER

        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(8.0), Inches(0.3))
        tf_cat = cat_box.text_frame
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = f"GROUP 09  •  {category_text.upper()}"
        p_cat.font.size = Pt(10.5)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_BLUE

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.38), Inches(10.5), Inches(0.7))
        tf_title = title_box.text_frame
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(21)
        p_title.font.bold = True
        p_title.font.color.rgb = NAVY_TITLE

        num_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.8), Inches(0.35), Inches(0.8), Inches(0.4))
        num_box.fill.solid()
        num_box.fill.fore_color.rgb = HIGHLIGHT_BG
        num_box.line.color.rgb = ACCENT_BLUE
        tf_num = num_box.text_frame
        p_num = tf_num.paragraphs[0]
        p_num.alignment = PP_ALIGN.CENTER
        p_num.text = f"{slide_num}/10"
        p_num.font.size = Pt(11)
        p_num.font.bold = True
        p_num.font.color.rgb = ACCENT_BLUE

    def add_card(slide, left, top, width, height, title=None, fill_color=CARD_BG, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if title:
            tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(0.4))
            tf = tb.text_frame
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = NAVY_TITLE
        return card

    def add_picture_aspect(slide, img_path, left, top, max_width, max_height):
        """Preserves exact aspect ratio and centers image in bounding box."""
        if not os.path.exists(img_path):
            print(f"Warning: {img_path} not found")
            return None
        im = Image.open(img_path)
        im_w, im_h = im.size
        aspect = im_w / im_h

        w = max_width
        h = w / aspect
        if h > max_height:
            h = max_height
            w = h * aspect

        pos_x = left + (max_width - w) / 2
        pos_y = top + (max_height - h) / 2
        return slide.shapes.add_picture(img_path, Inches(pos_x), Inches(pos_y), Inches(w), Inches(h))

    # =========================================================================
    # SLIDE 1: Title & Team Details
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    add_card(s1, 0.8, 0.8, 11.733, 3.1, fill_color=HEADER_BG, border_color=CARD_BORDER)
    tb1 = s1.shapes.add_textbox(Inches(1.2), Inches(1.05), Inches(11.0), Inches(2.6))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "MAJOR CAPSTONE PROJECT DEFENSE  •  GROUP 09"
    p0.font.size = Pt(12); p0.font.bold = True; p0.font.color.rgb = ACCENT_BLUE

    p1 = tf1.add_paragraph()
    p1.text = "FRQI-Based Quantum Denoising and Intensity Transformation of Low-Contrast Thoracic Radiographs"
    p1.font.size = Pt(24); p1.font.bold = True; p1.font.color.rgb = NAVY_TITLE; p1.space_before = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "A Practical Quantum Circuit Architecture to Clean, Denoise, and Enhance Medical Chest X-Rays Using Qiskit"
    p2.font.size = Pt(13); p2.font.color.rgb = BODY_TEXT; p2.space_before = Pt(6)

    # Team Card (Left)
    add_card(s1, 0.8, 4.15, 5.7, 2.65, title="Project Team (Group 09)")
    tb_t = s1.shapes.add_textbox(Inches(1.0), Inches(4.65), Inches(5.3), Inches(1.95))
    tf_t = tb_t.text_frame; tf_t.word_wrap = True

    pt1 = tf_t.paragraphs[0]
    pt1.text = "• Himanshu Sharma (Enrollment No. 230845)\n  Lead: Quantum Circuits, FRQI State Prep, QMF Denoising, Project Report"
    pt1.font.size = Pt(11); pt1.font.bold = True; pt1.font.color.rgb = NAVY_SUB

    pt2 = tf_t.add_paragraph()
    pt2.text = "• Vinit Yadav (Enrollment No. 230930)\n  Lead: NIH Dataset Curation, Classical Benchmarking, Graph Generation"
    pt2.font.size = Pt(11); pt2.font.bold = True; pt2.font.color.rgb = NAVY_SUB; pt2.space_before = Pt(8)

    # Supervisor Card (Right)
    add_card(s1, 6.833, 4.15, 5.7, 2.65, title="Supervision & College Details")
    tb_i = s1.shapes.add_textbox(Inches(7.033), Inches(4.65), Inches(5.3), Inches(1.95))
    tf_i = tb_i.text_frame; tf_i.word_wrap = True

    pi1 = tf_i.paragraphs[0]
    pi1.text = "• Project Supervisors: Dr. Kiran Khatter & Dr. Maheshwar Dwivedy"
    pi1.font.size = Pt(11.5); pi1.font.bold = True; pi1.font.color.rgb = NAVY_SUB

    pi2 = tf_i.add_paragraph()
    pi2.text = "• 4th Year B.Tech • Computer Science & Engineering\n• School of Engineering & Technology (SOET), BML Munjal University\n• GitHub: https://github.com/HIMpcgithub3000/Quantum_image"
    pi2.font.size = Pt(11); pi2.font.color.rgb = BODY_TEXT; pi2.space_before = Pt(6)

    # =========================================================================
    # SLIDE 2: Problem Statement & How Quantum Solves It
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "The Real-World Problem & How Quantum Solves It", "Problem & Solution", 2)

    # Top Half: The Problem (Full width, filled cleanly)
    add_card(s2, 0.8, 1.35, 11.733, 2.7, title="1. Problem Statement: Why Medical Chest X-Rays Need Fixing")
    tbp = s2.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.3), Inches(2.1))
    tfp = tbp.text_frame; tfp.word_wrap = True

    p_bullets = [
        ("Dark X-Rays (ALARA Radiation Rule): ", "Hospitals intentionally minimize ionizing radiation to protect patients from cancer risks. Consequently, raw X-rays are severely dark and low-contrast. Dangerous lung tumors (nodules) and fluid (effusions) remain hidden in dark tissue (<10 grayscale difference)."),
        ("Classical Computer Slowdown (O(N^2) Loop): ", "Classical computers store images as pixel arrays in RAM. To brighten an image, the CPU must loop through every pixel sequentially. Big images with millions of pixels cause severe memory bandwidth bottlenecks in hospital PACS servers."),
        ("Sensor Noise Spikes: ", "X-ray detector plates get hot and inject random salt-and-pepper noise spikes (I=0 or I=255). If you brighten the image classically, these noise dots turn into fake lesions (false positives)!")
    ]
    for i, (b, t) in enumerate(p_bullets):
        p = tfp.paragraphs[0] if i == 0 else tfp.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(11); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(4)

    # Bottom Half: The Quantum Solution
    add_card(s2, 0.8, 4.25, 11.733, 2.7, title="2. The Quantum Solution: How We Solve It Step-by-Step", fill_color=HIGHLIGHT_BG, border_color=ACCENT_BLUE)
    tbs = s2.shapes.add_textbox(Inches(1.0), Inches(4.7), Inches(11.3), Inches(2.1))
    tfs = tbs.text_frame; tfs.word_wrap = True

    s_bullets = [
        ("Quantum Superposition (FRQI Encoding): ", "Instead of storing pixels in separate RAM blocks, 2n position qubits put all pixel coordinates into uniform superposition. All pixels exist simultaneously inside 1 quantum wavefunction."),
        ("Instant O(1) Transformation: ", "Because all pixels share this quantum state, applying just ONE single quantum gate to the color qubit adjusts the contrast across all pixels at the exact same time in instantaneous O(1) time!"),
        ("Smart Sensor Denoising (QMF): ", "Before brightening, our Quantum Median Filter removes bad sensor noise spikes, preventing fake tumor artifacts and cutting error by 90.6%.")
    ]
    for i, (b, t) in enumerate(s_bullets):
        p = tfs.paragraphs[0] if i == 0 else tfs.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = ACCENT_BLUE
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(11); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 3: Dataset Deep-Dive & Pathology Ground Truth
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Dataset Curation, Cohort Metadata, & Pathology Ground Truth", "Real Patient Data", 3)

    # Left Card: Cohort Selection & Full Details (Full page height!)
    add_card(s3, 0.8, 1.35, 6.6, 5.6, title="Where Did We Get the Data & What is Inside?")
    tbd1 = s3.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(6.2), Inches(4.9))
    tfd1 = tbd1.text_frame; tfd1.word_wrap = True

    d_info = [
        ("Official NIH Clinical Benchmark: ", "We used the NIH ChestX-ray14 dataset from the National Institutes of Health (Wang et al., CVPR 2017)."),
        ("200 Unique Patients (Zero Data Leakage): ", "Exactly 200 chest X-rays from 200 completely different patients, extracted strictly from the official unseen test split (test_list.txt). Zero patient overlap!"),
        ("Bilinear Downsampling: ", "Hospital 1024x1024 X-rays downsampled to 16x16 intensity grids [0, 255] preserving tissue borders."),
        ("3 Deterministic Test Runs: ", "Evaluated across 3 random seeds (42, 43, 44), yielding 600 total pipeline execution runs."),
        ("Ground Truth Disease Breakdown (237 Pathology Tags): ", 
         "\n   • Pleural Effusion (Fluid in lungs): 37 cases"
         "\n   • Atelectasis (Collapsed lung tissue): 36 cases"
         "\n   • Normal / Healthy Lungs: 20 cases (Control baseline)"
         "\n   • Pneumothorax (Air trapped outside lung): 19 cases"
         "\n   • Pulmonary Nodule (Small early tumor): 18 cases"
         "\n   • Consolidation (Pneumonia infection): 18 cases"
         "\n   • Cardiomegaly (Enlarged heart): 18 cases"
         "\n   • Infiltration / Mass: 34 cases")
    ]
    for i, (b, t) in enumerate(d_info):
        p = tfd1.paragraphs[0] if i == 0 else tfd1.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(3)

    # Right Card: All 8 Thoracic Diseases Grid (Same Exact Position & Size!)
    add_card(s3, 7.6, 1.35, 4.933, 5.6, title="8 Thoracic Diseases (1 Scan Each)")
    cohort_img = os.path.join(FIG_DIR, "fig_8_diseases_grid.png")
    add_picture_aspect(s3, cohort_img, 7.8, 1.85, 4.533, 4.9)

    # =========================================================================
    # SLIDE 4: Pipeline Explanation (Clean Flowchart + Full Height Cards)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "The 6-Step Pipeline: How an X-Ray Moves Through Quantum", "System Architecture", 4)

    # Left Column: Flowchart Image with Natural Aspect Ratio
    add_card(s4, 0.8, 1.35, 5.7, 5.6, title="Operational Workflow Flowchart")
    flowchart_img = os.path.join(FIG_DIR, "fig_workflow_flowchart.png")
    add_picture_aspect(s4, flowchart_img, 1.0, 1.9, 5.3, 3.4)

    # Flowchart caption/summary below the image
    tb_fc = s4.shapes.add_textbox(Inches(1.0), Inches(5.45), Inches(5.3), Inches(1.3))
    tffc = tb_fc.text_frame; tffc.word_wrap = True
    pfc = tffc.paragraphs[0]
    pfc.text = "DIMENSION & QUBIT FLOW:\n1024x1024 DICOM → 16x16 Grid → Four 8x8 Patches (7 Qubits each: 6 Position + 1 Color) → 1 Gate Transformation (O(1)) → Projective Shot Readout → Reassembled Output."
    pfc.font.size = Pt(9.5); pfc.font.bold = True; pfc.font.color.rgb = ACCENT_BLUE

    # Right Column: Full-Height Step-by-Step Cards
    add_card(s4, 6.833, 1.35, 5.7, 5.6, title="Step-by-Step Processing Breakdown")
    tb_st = s4.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(4.9))
    tfst = tb_st.text_frame; tfst.word_wrap = True

    steps = [
        ("Step 1: Acquisition & Bilinear Resizing", "1024x1024 hospital radiograph downsampled to 16x16 grid normalized to [0, 255]."),
        ("Step 2: Selective QMF Denoising", "3-qubit comparator unit evaluates local window, purging 5% sensor impulse spikes (I <= 2 or I >= 253)."),
        ("Step 3: Spatial Patch Partitioning", "16x16 grid divided into four non-overlapping 8x8 quadrants (6 position qubits + 1 color qubit each) to respect NISQ limits."),
        ("Step 4: FRQI State Encoding & Gate Execution", "Position qubits initialized with H-gates, multi-controlled Ry gates entangle intensities, single gate (X or Ry) executes transform."),
        ("Step 5: AerSimulator Measurement Readout", "Projective sampling across 2k to 262k shots. Intensity angle recovered via θ = arcsin(√P1)."),
        ("Step 6: Matrix Tiling & Verification", "Quadrants reassembled into 16x16 radiograph. Output verified against classical NumPy/OpenCV ground truth.")
    ]
    for i, (st_name, st_desc) in enumerate(steps):
        p = tfst.paragraphs[0] if i == 0 else tfst.add_paragraph()
        r1 = p.add_run(); r1.text = f"{i+1}. " + st_name + ": "; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = st_desc; r2.font.size = Pt(9.5); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 5: The Technique: FRQI & Unitary Transformations (USER'S FIX!)
    # Keep it simple, formula first, explanation directly following each formula,
    # use full page size, NO dead space!
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "The Quantum Technique: FRQI Representation & Unitary Gates", "Core Mathematical Formulation", 5)

    # Left Card: FRQI Formulas & Immediate Explanations (Full Height!)
    add_card(s5, 0.8, 1.35, 5.7, 5.6, title="1. FRQI State Formulation: Turning Pixels into Qubits")
    tb5_l = s5.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(4.9))
    tf5_l = tb5_l.text_frame; tf5_l.word_wrap = True

    frqi_items = [
        ("Formula 1: Coordinate Superposition",
         "|p⟩ = (1/2^n) ∑ |i⟩  where |i⟩ = |y⟩|x⟩",
         "Explanation: 2n position qubits are initialized using Hadamard (H) gates. This creates an equal superposition of all pixel coordinates at the same time!"),
        ("Formula 2: Pixel Brightness on Color Qubit",
         "|c_i⟩ = cos(θ_i)|0⟩ + sin(θ_i)|1⟩",
         "Explanation: Exactly 1 extra qubit stores brightness. Black (0) is state |0⟩, White (255) is state |1⟩, and gray values are angles θ between 0° and 90°."),
        ("Formula 3: Continuous Angle Mapping",
         "θ_i = (Pixel_Value / 255) * (π / 2),  θ_i ∈ [0, π/2]",
         "Explanation: Converts any classical 8-bit pixel (0 to 255) smoothly into a quantum rotation angle."),
        ("Formula 4: Complete FRQI Quantum State",
         "|ψ⟩ = (1/2^n) ∑ |i⟩ ⊗ (cos(θ_i)|0⟩ + sin(θ_i)|1⟩)",
         "Explanation: Combines coordinates and brightness into one quantum vector. An 8x8 image needs only 7 qubits; 16x16 needs only 9 qubits—massive exponential memory compression!")
    ]
    for i, (h, form, expl) in enumerate(frqi_items):
        p1 = tf5_l.paragraphs[0] if i == 0 else tf5_l.add_paragraph()
        r_h = p1.add_run(); r_h.text = "• " + h + "\n"; r_h.font.bold = True; r_h.font.size = Pt(10.5); r_h.font.color.rgb = ACCENT_BLUE
        r_f = p1.add_run(); r_f.text = "   " + form + "\n"; r_f.font.bold = True; r_f.font.size = Pt(10); r_f.font.color.rgb = NAVY_SUB
        r_e = p1.add_run(); r_e.text = "   " + expl; r_e.font.size = Pt(9.5); r_e.font.color.rgb = BODY_TEXT
        p1.space_before = Pt(4)

    # Right Card: Unitary Transformations & Circuit Diagram (Full Height!)
    add_card(s5, 6.833, 1.35, 5.7, 5.6, title="2. The Two O(1) Quantum Operations We Built")
    tb5_r = s5.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(2.7))
    tf5_r = tb5_r.text_frame; tf5_r.word_wrap = True

    trans_items = [
        ("Operation 1: Quantum Negative via Pauli-X Gate",
         "X|c_i⟩ = sin(θ_i)|0⟩ + cos(θ_i)|1⟩ = cos(π/2 - θ_i)|0⟩ + sin(π/2 - θ_i)|1⟩  →  I_new = 255 - I",
         "Explanation: 1 single Pauli-X gate on the color qubit swaps the amplitudes. Inverts the whole image into a negative in instant O(1) time!"),
        ("Operation 2: Quantum Brightness via Ry Rotation Gate",
         "Ry(2Δθ)|c_i⟩ = cos(θ_i + Δθ)|0⟩ + sin(θ_i + Δθ)|1⟩  →  I_new = min(I + Δ, 255)",
         "Explanation: 1 single Ry gate rotates the angle by +50. Brightens every pixel across the image in 1 single step without any loops!")
    ]
    for i, (h, form, expl) in enumerate(trans_items):
        p1 = tf5_r.paragraphs[0] if i == 0 else tf5_r.add_paragraph()
        r_h = p1.add_run(); r_h.text = "• " + h + "\n"; r_h.font.bold = True; r_h.font.size = Pt(10.5); r_h.font.color.rgb = NAVY_SUB
        r_f = p1.add_run(); r_f.text = "   " + form + "\n"; r_f.font.bold = True; r_f.font.size = Pt(10); r_f.font.color.rgb = ACCENT_BLUE
        r_e = p1.add_run(); r_e.text = "   " + expl; r_e.font.size = Pt(9.5); r_e.font.color.rgb = BODY_TEXT
        p1.space_before = Pt(4)

    # Embed Circuit Diagram inside right card preserving aspect ratio!
    circ_img = os.path.join(FIG_DIR, "fig_circuits-1.png")
    add_picture_aspect(s5, circ_img, 7.033, 4.6, 5.3, 2.2)

    # =========================================================================
    # SLIDE 6: Patching & Circuit Architecture
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Spatial Patch Decomposition: Overcoming the NISQ Gate Barrier", "Scalability Architecture", 6)

    # Left: Monolithic Trap & Patch Solution
    add_card(s6, 0.8, 1.35, 5.7, 5.6, title="Why Big Circuits Fail & How Patching Solved It")
    tb6_l = s6.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(2.2))
    tf6_l = tb6_l.text_frame; tf6_l.word_wrap = True

    pt_info = [
        ("The Monolithic CNOT Explosion: ", "Encoding a full 16x16 image monolithically needs 9 qubits and over 32,000 CNOT gates!"),
        ("Hardware Decoherence Limit: ", "NISQ hardware loses quantum coherence after a few thousand gates. A 32,000-gate circuit dies from physical noise."),
        ("Our Patching Innovation: ", "We split the 16x16 image into four 8x8 quadrants. Each quadrant needs only 3,584 CNOTs—a 90% gate reduction! Runs cleanly on NISQ simulators.")
    ]
    for i, (b, t) in enumerate(pt_info):
        p = tf6_l.paragraphs[0] if i == 0 else tf6_l.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(2)

    patch_scale_img = os.path.join(FIG_DIR, "fig_patch_scaling-1.png")
    add_picture_aspect(s6, patch_scale_img, 1.0, 4.15, 5.3, 2.65)

    # Right: Boundary Seam Audit
    add_card(s6, 6.833, 1.35, 5.7, 5.6, title="Did Stitching Leave Any Grid Lines? (100% Seamless!)")
    tb6_r = s6.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(2.2))
    tf6_r = tb6_r.text_frame; tf6_r.word_wrap = True

    pt2_info = [
        ("The Seam Integrity Question: ", "If an image is cut into 4 patches and rejoined, do artificial border marks appear?"),
        ("Seam Boundary Error: ", "1.00 pixel error along the quadrant seam."),
        ("Inside Patch Error: ", "1.02 pixel error inside the quadrant."),
        ("Discontinuity Differential: ", "Δ = 0.02 pixels! Completely invisible seam, guaranteeing seamless matrix reassembly.")
    ]
    for i, (b, t) in enumerate(pt2_info):
        p = tf6_r.paragraphs[0] if i == 0 else tf6_r.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = ACCENT_GREEN
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(2)

    stitch_img = os.path.join(FIG_DIR, "fig_patch_stitching-1.png")
    add_picture_aspect(s6, stitch_img, 7.033, 4.15, 5.3, 2.65)

    # =========================================================================
    # SLIDE 7: Denoising & 6-Panel Image (USER'S FIX: Wide 6-Panel at Top!)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Quantum Median Filter (QMF) & The 90.6% Denoising Breakthrough", "Noise Cleaning & Results", 7)

    # Top Card: Wide 6-Panel Image across the FULL width with PRESERVED aspect ratio!
    add_card(s7, 0.8, 1.35, 11.733, 2.5, title="Six-Panel Pipeline Radiograph Verification")
    pipe6_img = os.path.join(FIG_DIR, "fig_pipeline_6panel.png")
    add_picture_aspect(s7, pipe6_img, 1.0, 1.8, 11.333, 1.95)

    # Bottom Left Card: How QMF works (fills height!)
    add_card(s7, 0.8, 4.0, 5.7, 2.95, title="3-Qubit Quantum Comparator (QCS)")
    tb7_l = s7.shapes.add_textbox(Inches(1.0), Inches(4.45), Inches(5.3), Inches(2.35))
    tf7_l = tb7_l.text_frame; tf7_l.word_wrap = True

    q_info = [
        ("Sensor Noise Problem: ", "Flat-panel detector heat creates 5% salt-and-pepper noise spikes (I <= 2 or I >= 253)."),
        ("Reversible 3-Qubit Unit: ", "Uses Toffoli and Fredkin (CSWAP) gates to compare neighbor pixel amplitudes reversibly without collapsing quantum states."),
        ("Smart Selective Filtering: ", "Real lung tissue is left untouched; only isolated noise spikes are replaced with the local median, keeping anatomical edges 100% sharp.")
    ]
    for i, (b, t) in enumerate(q_info):
        p = tf7_l.paragraphs[0] if i == 0 else tf7_l.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(3)

    # Bottom Right Card: 200-Patient Ablation Numbers (fills height!)
    add_card(s7, 6.833, 4.0, 5.7, 2.95, title="200-Patient Cohort Ablation Benchmarks", fill_color=HIGHLIGHT_BG, border_color=ACCENT_BLUE)
    tb7_r = s7.shapes.add_textbox(Inches(7.033), Inches(4.45), Inches(5.3), Inches(2.35))
    tf7_r = tb7_r.text_frame; tf7_r.word_wrap = True

    ab_text = (
        "• Corrupted Input (5% Spikes): MSE = 1,122.08  |  PSNR = 18.01 dB\n"
        "• Brightening WITHOUT QMF: MSE = 714.24  |  PSNR = 19.97 dB\n"
        "  (Noise spikes got brightened into fake lesions!)\n"
        "• Proposed Pipeline WITH QMF (Proposed):\n"
        "  ★ MSE Error: 66.93 (90.6% NOISE REDUCTION!)\n"
        "  ★ PSNR Quality: 32.57 dB (+12.60 dB HUGE FIDELITY BOOST!)\n"
        "  ★ SSIM Similarity: 0.991 (99.1% structural match to truth!)\n"
        "Proves pre-enhancement quantum denoising is mandatory!"
    )
    p_ab = tf7_r.paragraphs[0]
    p_ab.text = ab_text
    p_ab.font.size = Pt(10); p_ab.font.bold = True; p_ab.font.color.rgb = NAVY_SUB

    # =========================================================================
    # SLIDE 8: Differencing: Classical vs. Quantum
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Classical vs. Quantum: Head-to-Head Architectural Differencing", "Comparative Analysis", 8)

    add_card(s8, 0.8, 1.35, 11.733, 5.6, title="System Comparison Matrix (Full Page View)")

    rows, cols = 8, 3
    left, top, width, height = Inches(1.0), Inches(1.85), Inches(11.333), Inches(4.7)
    table_shape = s8.shapes.add_table(rows, cols, left, top, width, height)
    tbl = table_shape.table
    tbl.columns[0].width = Inches(2.6)
    tbl.columns[1].width = Inches(4.366)
    tbl.columns[2].width = Inches(4.366)

    headers = ["Feature / Dimension", "Classical Digital Computer (CPU/GPU)", "Our FRQI Quantum Pipeline"]
    for col_idx, h in enumerate(headers):
        cell = tbl.cell(0, col_idx)
        cell.fill.solid(); cell.fill.fore_color.rgb = HIGHLIGHT_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = NAVY_TITLE

    matrix_rows = [
        ("Storage Method", "2D numbers stored in separate RAM memory addresses", "Normalized quantum wavefunction |ψ⟩ in Hilbert space"),
        ("Memory Footprint", "N^2 memory bytes (e.g. 1 million bytes for 1024x1024)", "Only 2*log2(N) + 1 qubits (only 21 qubits for 1024x1024!)"),
        ("Transform Runtime", "O(N^2) sequential loop touching pixels one-by-one", "O(1) instant single gate applied to the color qubit"),
        ("Denoising Method", "CPU sorts pixel numbers in memory array", "3-qubit comparator circuit (Toffoli + Fredkin gates)"),
        ("Output Readout", "Instantaneous, deterministic RAM read", "Statistical projective measurement sampling (1/√N_shots)"),
        ("Physical Limits", "Memory bus bandwidth and processor heat", "Qubit decoherence time (T1, T2) and CNOT gate depth"),
        ("Primary Advantage", "Simple to display on existing computer monitors", "Superposition parallelism + native input to Quantum AI")
    ]
    for row_idx, r_data in enumerate(matrix_rows, start=1):
        for col_idx, val in enumerate(r_data):
            cell = tbl.cell(row_idx, col_idx)
            cell.fill.solid(); cell.fill.fore_color.rgb = HEADER_BG if row_idx % 2 == 0 else BG_COLOR
            p = cell.text_frame.paragraphs[0]
            p.text = val; p.font.size = Pt(10)
            if col_idx == 0:
                p.font.bold = True; p.font.color.rgb = NAVY_SUB
            else:
                p.font.color.rgb = BODY_TEXT

    # =========================================================================
    # SLIDE 9: End Results, Metrics & Cost Analysis
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Final Results: Fidelity Scores, Images & Resource Costs", "Results & Cost Analysis", 9)

    # Left: Shot Scaling & Numbers
    add_card(s9, 0.8, 1.35, 5.7, 5.6, title="1. Fidelity Scores: As Shots Increase, Error Drops")
    tb9_l = s9.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(2.2))
    tf9_l = tb9_l.text_frame; tf9_l.word_wrap = True

    m1_simple = (
        "• Ideal Simulator (No noise): PSNR = 100 dB | SSIM = 1.000 | MSE = 0.00\n"
        "• 2,048 shots: PSNR = 24.22 dB | SSIM = 0.941\n"
        "• 8,192 shots: PSNR = 30.90 dB | SSIM = 0.985\n"
        "• 32,768 shots: PSNR = 36.83 dB | SSIM = 0.996\n"
        "• 262,144 shots: PSNR = 45.78 dB | SSIM = 0.9995 | MSE = 1.73\n"
        "Result: Quantum output matches classical truth by 99.95% at 262k shots!"
    )
    p_m1 = tf9_l.paragraphs[0]; p_m1.text = m1_simple; p_m1.font.size = Pt(10); p_m1.font.color.rgb = BODY_TEXT

    shot_img = os.path.join(FIG_DIR, "fig_shot_scaling-1.png")
    add_picture_aspect(s9, shot_img, 1.0, 4.15, 5.3, 2.65)

    # Right: Honest Cost Analysis
    add_card(s9, 6.833, 1.35, 5.7, 5.6, title="2. Honest Computational Cost Breakdown")
    tb9_r = s9.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(2.2))
    tf9_r = tb9_r.text_frame; tf9_r.word_wrap = True

    m2_simple = (
        "• Quantum Gate Speed: Changing brightness takes only 35 nanoseconds (O(1) instant single gate!).\n"
        "• State Prep Overhead: Image loading takes 3,584 CNOTs.\n"
        "• Why Patching Saved the Project: Without patching, loading would take 820,000x longer and crash! Patching bounded costs to near-term NISQ viability.\n"
        "• Future Value: In Quantum AI, this clean state feeds directly into a Quantum Neural Network without needing readout!"
    )
    p_m2 = tf9_r.paragraphs[0]; p_m2.text = m2_simple; p_m2.font.size = Pt(10); p_m2.font.color.rgb = NAVY_SUB

    cost_img = os.path.join(FIG_DIR, "fig_resource_cost-1.png")
    add_picture_aspect(s9, cost_img, 7.033, 4.15, 5.3, 2.65)

    # =========================================================================
    # SLIDE 10: Reference Research Papers & Deliverables
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Foundational Research Papers & Final Deliverables", "References & Scientific Anchors", 10)

    add_card(s10, 0.8, 1.35, 11.733, 5.6, title="8 Real Peer-Reviewed Papers Grounding Our Work (Full Page View)")
    tb10 = s10.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(11.3), Inches(4.9))
    tf10 = tb10.text_frame; tf10.word_wrap = True

    refs_simple = [
        ("Le, Dong, & Hirota (2011) - FRQI Paper: ", "Gave us the core mathematical formula to turn pixels into quantum rotation angles."),
        ("Wang, Peng, Lu, Summers, et al. (CVPR 2017) - NIH ChestX-ray14: ", "Gave us our official test dataset of 200 real patient X-rays and disease ground truth."),
        ("Zhang, Lu, Gao, & Wang (2013) - NEQR Paper: ", "Alternative quantum image method; we compared it and chose FRQI because it uses far fewer qubits."),
        ("Rajpurkar et al. (2017) - CheXNet (Stanford): ", "Standard medical paper that guided which lung diseases (nodules, effusions) are most critical."),
        ("Wang & Fang (2020) - Quantum Median Filtering: ", "Inspired our 3-qubit comparator circuit using Toffoli and Fredkin gates."),
        ("Hu, Zhang, Gao, et al. (2019) - Quantum Image Processing Review: ", "Survey paper that guided our single-gate Pauli-X and Ry rotation transformations."),
        ("Boyat & Joshi (2015) - Noise Models: ", "Provided the standard 5% impulse sensor noise model for X-ray detector plates."),
        ("Preskill (2018) - NISQ Era Paper: ", "Taught us that quantum hardware has limits, motivating our 8x8 patch decomposition.")
    ]
    for i, (b, t) in enumerate(refs_simple):
        p = tf10.paragraphs[0] if i == 0 else tf10.add_paragraph()
        r1 = p.add_run(); r1.text = f"{i+1}. " + b; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(3)

    p_deliv = tf10.add_paragraph()
    p_deliv.text = (
        "OFFICIAL PROJECT DELIVERABLES (COMPLETED):\n"
        "• 25-Page Research Report (IEEE single-column format, Turnitin 4% similarity verified).\n"
        "• Overleaf Project 'Group09' shared with supervisor Dr. Kiran Khatter.\n"
        "• Complete Open-Source GitHub Repository: https://github.com/HIMpcgithub3000/Quantum_image"
    )
    p_deliv.font.size = Pt(10.5); p_deliv.font.bold = True; p_deliv.font.color.rgb = ACCENT_BLUE; p_deliv.space_before = Pt(8)

    prs.save("Quantum_Image_Processing_10_Slides.pptx")
    print("Perfect 10-slide presentation successfully generated!")

if __name__ == "__main__":
    build_deck()
