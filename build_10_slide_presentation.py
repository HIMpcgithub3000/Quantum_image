#!/usr/bin/env python3
"""
build_10_slide_presentation.py

Generates a simple, intuitive, publication-grade 10-slide presentation
in 16:9 widescreen format.
Design:
- Crisp light background (#F8FAFC) with pure white content cards (#FFFFFF).
- Clear, simple, high-contrast dark navy/charcoal typography.
- Bullet points written in plain, crystal-clear language that students
  and professors can understand instantly without confusing jargon.
- Embedded high-res figures and plots on every slide.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5) # 16:9 widescreen
    blank_layout = prs.slide_layouts[6]

    # Clean, Light, Professional Color Palette
    BG_COLOR = RGBColor(248, 250, 252)     # #f8fafc (Light slate canvas)
    HEADER_BG = RGBColor(255, 255, 255)    # #ffffff (Pure white header)
    NAVY_TITLE = RGBColor(15, 23, 42)      # #0f172a (Deep navy for clear headings)
    NAVY_SUB = RGBColor(30, 41, 59)        # #1e293b (Dark slate subheadings)
    BODY_TEXT = RGBColor(51, 65, 85)       # #334155 (Slate body text - 100% readable)
    ACCENT_BLUE = RGBColor(2, 132, 199)    # #0284c7 (Sky blue highlight)
    ACCENT_GREEN = RGBColor(16, 185, 129)  # #10b981 (Teal/Green for gains/results)
    CARD_BG = RGBColor(255, 255, 255)      # #ffffff (Pure white card)
    CARD_BORDER = RGBColor(226, 232, 240)  # #e2e8f0 (Light clean border)
    HIGHLIGHT_BG = RGBColor(240, 249, 255) # #f0f9ff (Very soft blue tint)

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

    # =========================================================================
    # SLIDE 1: Name of the Project & Team Mates
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Big Welcome Card
    add_card(s1, 0.8, 0.8, 11.733, 3.1, fill_color=HEADER_BG, border_color=CARD_BORDER)
    tb_s1 = s1.shapes.add_textbox(Inches(1.2), Inches(1.05), Inches(11.0), Inches(2.6))
    tf1 = tb_s1.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "MAJOR CAPSTONE PROJECT DEFENSE  •  GROUP 09"
    p0.font.size = Pt(12)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_BLUE

    p1 = tf1.add_paragraph()
    p1.text = "FRQI-Based Quantum Denoising and Intensity Transformation of Low-Contrast Thoracic Radiographs"
    p1.font.size = Pt(24)
    p1.font.bold = True
    p1.font.color.rgb = NAVY_TITLE
    p1.space_before = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "A Practical Quantum Circuit Architecture to Clean, Denoise, and Enhance Medical Chest X-Rays Using Qiskit"
    p2.font.size = Pt(13)
    p2.font.color.rgb = BODY_TEXT
    p2.space_before = Pt(6)

    # Team Members Card (Left)
    add_card(s1, 0.8, 4.15, 5.7, 2.6, title="Project Team (Group 09)")
    tb_t = s1.shapes.add_textbox(Inches(1.0), Inches(4.65), Inches(5.3), Inches(1.9))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True

    pt1 = tf_t.paragraphs[0]
    pt1.text = "• Himanshu Sharma (Enrollment No. 230845)\n  Lead: Quantum Circuits, FRQI State Prep, QMF Denoising, Project Report"
    pt1.font.size = Pt(11)
    pt1.font.bold = True
    pt1.font.color.rgb = NAVY_SUB

    pt2 = tf_t.add_paragraph()
    pt2.text = "• Vinit Yadav (Enrollment No. 230930)\n  Lead: NIH Dataset Curation, Classical Benchmarking, Graph Generation"
    pt2.font.size = Pt(11)
    pt2.font.bold = True
    pt2.font.color.rgb = NAVY_SUB
    pt2.space_before = Pt(8)

    # Supervisor & Institutional Card (Right)
    add_card(s1, 6.833, 4.15, 5.7, 2.6, title="Supervision & College Details")
    tb_inst = s1.shapes.add_textbox(Inches(7.033), Inches(4.65), Inches(5.3), Inches(1.9))
    tf_i = tb_inst.text_frame
    tf_i.word_wrap = True

    pi1 = tf_i.paragraphs[0]
    pi1.text = "• Project Supervisor: Dr. Kiran Khatter & Dr. Maheshwar Dwivedy"
    pi1.font.size = Pt(11.5)
    pi1.font.bold = True
    pi1.font.color.rgb = NAVY_SUB

    pi2 = tf_i.add_paragraph()
    pi2.text = "• 4th Year B.Tech • Computer Science & Engineering\n• School of Engineering & Technology (SOET), BML Munjal University\n• GitHub: https://github.com/HIMpcgithub3000/Quantum_image"
    pi2.font.size = Pt(11)
    pi2.font.color.rgb = BODY_TEXT
    pi2.space_before = Pt(6)

    # =========================================================================
    # SLIDE 2: Problem Statement & How Quantum Solves It
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "The Real-World Problem & How Quantum Solves It", "Problem & Solution", 2)

    # Top Half: The Problem (Why normal image processing struggles)
    add_card(s2, 0.8, 1.35, 11.733, 2.7, title="1. Problem Statement: Why Medical Chest X-Rays Need Fixing")
    tb_p = s2.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.3), Inches(2.1))
    tf_p = tb_p.text_frame
    tf_p.word_wrap = True

    p_bullets = [
        ("Dark X-Rays (ALARA Radiation Rule): ", "To protect patients from dangerous radiation, hospitals use low-dose X-rays. This makes raw images very dark and low-contrast. Crucial lung diseases (tumors, fluid) look almost invisible."),
        ("Classical Computer Slowdown (O(N^2) Loop): ", "Normal computers store images pixel-by-pixel in RAM. To brighten an image, the CPU has to loop through all pixels one-by-one. A big image has millions of pixels, causing memory bottlenecks in hospital servers."),
        ("Sensor Noise Spikes: ", "Digital X-ray machines get hot and create random white/black dots (noise spikes). If you simply brighten the image classically, these dots turn into fake tumors (false alarms)!")
    ]
    for i, (b, t) in enumerate(p_bullets):
        p = tf_p.paragraphs[0] if i == 0 else tf_p.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(11); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(4)

    # Bottom Half: How Quantum Solves It
    add_card(s2, 0.8, 4.25, 11.733, 2.7, title="2. The Quantum Solution: How We Solve It Step-by-Step", fill_color=HIGHLIGHT_BG, border_color=ACCENT_BLUE)
    tb_s = s2.shapes.add_textbox(Inches(1.0), Inches(4.7), Inches(11.3), Inches(2.1))
    tf_s = tb_s.text_frame
    tf_s.word_wrap = True

    s_bullets = [
        ("Quantum Superposition (FRQI Encoding): ", "Instead of storing pixels separately in memory, we put all pixel positions into quantum superposition using position qubits. They all exist simultaneously inside 1 quantum state."),
        ("Instant O(1) Transformation: ", "Because all pixels share this quantum state, we apply just ONE single quantum gate to change the brightness of every pixel at the exact same time—in instant O(1) time!"),
        ("Smart Sensor Denoising (QMF): ", "Before brightening, our Quantum Median Filter checks neighbors and removes the bad noise dots, so the image gets bright and clear without fake spots!")
    ]
    for i, (b, t) in enumerate(s_bullets):
        p = tf_s.paragraphs[0] if i == 0 else tf_s.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = ACCENT_BLUE
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(11); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 3: Dataset & What is Inside
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Dataset Curation: NIH ChestX-ray14 & Ground-Truth Labels", "Real Patient Data", 3)

    # Left Card: Cohort Selection & Zero Leakage
    add_card(s3, 0.8, 1.35, 5.7, 5.6, title="Where Did We Get the Data?")
    tb_d1 = s3.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(4.9))
    tf_d1 = tb_d1.text_frame
    tf_d1.word_wrap = True

    d_info = [
        ("Real Clinical Dataset: ", "We used the official NIH ChestX-ray14 benchmark dataset from the National Institutes of Health (NIH)."),
        ("200 Unique Patients: ", "We took exactly 200 chest X-rays from 200 completely different patients. No two X-rays belong to the same person!"),
        ("Zero Data Leakage: ", "All 200 images come strictly from the official unseen test split (test_list.txt)."),
        ("Downsampled Grids: ", "Original 1024x1024 X-rays were resized to 16x16 using Bilinear Interpolation so they fit smoothly into quantum circuits."),
        ("3 Test Runs (Random Seeds): ", "Every single test was repeated across 3 seeds (42, 43, 44) to prove results are genuine and 100% reproducible.")
    ]
    for i, (b, t) in enumerate(d_info):
        p = tf_d1.paragraphs[0] if i == 0 else tf_d1.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10.5); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(5)

    # Right Card: Disease Labels & Picture
    add_card(s3, 6.833, 1.35, 5.7, 5.6, title="Ground Truth Disease Labels in the Cohort")
    tb_d2 = s3.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(2.2))
    tf_d2 = tb_d2.text_frame
    tf_d2.word_wrap = True

    p_d2 = tf_d2.paragraphs[0]
    p_d2.text = (
        "• Pleural Effusion (Fluid in lungs): 37 cases\n"
        "• Atelectasis (Collapsed lung tissue): 36 cases\n"
        "• Normal / Healthy Lungs: 20 cases (Control baseline)\n"
        "• Pneumothorax (Air trapped outside lung): 19 cases\n"
        "• Pulmonary Nodule (Small early tumor): 18 cases\n"
        "• Consolidation (Pneumonia infection): 18 cases\n"
        "• Cardiomegaly (Enlarged heart): 18 cases\n"
        "• Infiltration / Mass: 34 cases"
    )
    p_d2.font.size = Pt(10)
    p_d2.font.color.rgb = BODY_TEXT

    cohort_img = os.path.join(FIG_DIR, "fig_cohort_qualitative.png")
    if os.path.exists(cohort_img):
        s3.shapes.add_picture(cohort_img, Inches(7.1), Inches(4.1), Inches(5.16), Inches(2.65))

    # =========================================================================
    # SLIDE 4: Pipeline Explanation
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "The 6-Step Pipeline: How an X-Ray Moves Through Quantum", "Step-by-Step Flow", 4)

    flowchart_img = os.path.join(FIG_DIR, "fig_workflow_flowchart.png")
    if os.path.exists(flowchart_img):
        s4.shapes.add_picture(flowchart_img, Inches(0.8), Inches(1.35), Inches(11.733), Inches(2.5))

    stages = [
        ("Step 1: Load & Resize X-Ray", "Take original 1024x1024 hospital X-ray and resize to 16x16 pixels with grayscale values from 0 to 255."),
        ("Step 2: Clean Sensor Noise (QMF)", "Run our Quantum Median Filter to detect and remove bad noise dots before we touch the brightness."),
        ("Step 3: Split into 4 Patches", "Split the 16x16 image into 4 smaller 8x8 pieces so the quantum circuit stays small and doesn't crash!"),
        ("Step 4: Load into Quantum (FRQI)", "Put pixel coordinates into superposition using H-gates and encode brightness as angles on the color qubit."),
        ("Step 5: Apply Quantum Gate & Readout", "Apply 1 single gate (X or Ry) to change brightness instantly, then measure the circuit using AerSimulator shots."),
        ("Step 6: Stitch Back & Verify", "Join the 4 pieces back together to get the full brightened 16x16 X-ray and verify PSNR and SSIM scores.")
    ]

    card_coords = [
        (0.8, 4.0), (4.8, 4.0), (8.8, 4.0),
        (0.8, 5.65), (4.8, 5.65), (8.8, 5.65)
    ]
    for (name, desc), (cx, cy) in zip(stages, card_coords):
        add_card(s4, cx, cy, 3.733, 1.5, fill_color=HEADER_BG, border_color=CARD_BORDER)
        tb_st = s4.shapes.add_textbox(Inches(cx + 0.15), Inches(cy + 0.1), Inches(3.433), Inches(1.3))
        tf_st = tb_st.text_frame
        tf_st.word_wrap = True

        ph = tf_st.paragraphs[0]
        ph.text = name
        ph.font.size = Pt(11)
        ph.font.bold = True
        ph.font.color.rgb = ACCENT_BLUE

        pd = tf_st.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = BODY_TEXT
        pd.space_before = Pt(2)

    # =========================================================================
    # SLIDE 5: The Technique: What We Used and How
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "The Quantum Technique: FRQI & How It Works", "Core Technique", 5)

    # Left Card: FRQI Formula explained simply
    add_card(s5, 0.8, 1.35, 5.7, 5.6, title="1. FRQI: How an Image Becomes a Quantum State")
    tb_t1 = s5.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(4.9))
    tf_t1 = tb_t1.text_frame
    tf_t1.word_wrap = True

    t1_simple = [
        ("Position Qubits (Coordinates): ", "We use 2n qubits to store where each pixel is (x, y). Using Hadamard (H) gates, all pixel positions exist at the same time in superposition!"),
        ("1 Color Qubit (Brightness): ", "We use just ONE extra qubit to store brightness. Black (0) is state |0>, White (255) is state |1>, and grays in between are angles (θ) between 0 and 90 degrees."),
        ("Simple Angle Formula: ", "Angle θ = (Pixel Value / 255) * (π / 2). It smoothly turns any pixel into an angle that a quantum qubit understands!"),
        ("Why This is Powerful: ", "An 8x8 image has 64 pixels, but needs only 7 qubits! A 16x16 image has 256 pixels, but needs only 9 qubits. Exponential memory saving!")
    ]
    for i, (b, t) in enumerate(t1_simple):
        p = tf_t1.paragraphs[0] if i == 0 else tf_t1.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10.5); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(5)

    # Right Card: Transformations & Circuit image
    add_card(s5, 6.833, 1.35, 5.7, 5.6, title="2. The Two Quantum Operations We Built")
    tb_t2 = s5.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(2.2))
    tf_t2 = tb_t2.text_frame
    tf_t2.word_wrap = True

    t2_simple = [
        ("Quantum Negative (Pauli-X Gate): ", "We put 1 single X gate on the color qubit. It flips |0> to |1> and |1> to |0>, instantly turning the whole X-ray into a negative (255 - I) in 1 step!"),
        ("Quantum Brightening (Ry Gate): ", "We apply 1 single Ry rotation gate to add +50 to the angle. The entire dark image becomes bright instantly!")
    ]
    for i, (b, t) in enumerate(t2_simple):
        p = tf_t2.paragraphs[0] if i == 0 else tf_t2.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = ACCENT_BLUE
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10.5); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(3)

    circ_img = os.path.join(FIG_DIR, "fig_circuits-1.png")
    if os.path.exists(circ_img):
        s5.shapes.add_picture(circ_img, Inches(7.0), Inches(3.6), Inches(5.36), Inches(3.15))

    # =========================================================================
    # SLIDE 6: Patching & Circuit: Why We Did It
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Patching & Circuits: How We Solved the Big Quantum Trap", "Scalability Solution", 6)

    # Left: The Big Problem with Big Circuits
    add_card(s6, 0.8, 1.35, 5.7, 5.6, title="The Problem: Big Circuits Crash Real Hardware")
    tb_pt1 = s6.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(2.3))
    tf_pt1 = tb_pt1.text_frame
    tf_pt1.word_wrap = True

    pt_text = [
        ("The Quantum Gate Trap: ", "If you put a whole 16x16 image into one big circuit, it needs over 32,000 CNOT gates!"),
        ("Hardware Decoherence: ", "Quantum computers today (NISQ era) can only run small circuits before noise ruins the qubits. A 32,000-gate circuit dies completely."),
        ("Our Patching Solution: ", "We split the 16x16 image into four smaller 8x8 squares. Each square needs only 3,584 CNOT gates—a 90% reduction! Now it runs cleanly and smoothly.")
    ]
    for i, (b, t) in enumerate(pt_text):
        p = tf_pt1.paragraphs[0] if i == 0 else tf_pt1.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10.5); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(3)

    patch_scale_img = os.path.join(FIG_DIR, "fig_patch_scaling-1.png")
    if os.path.exists(patch_scale_img):
        s6.shapes.add_picture(patch_scale_img, Inches(1.0), Inches(4.1), Inches(5.3), Inches(2.65))

    # Right: Did stitching leave lines? (Seamless!)
    add_card(s6, 6.833, 1.35, 5.7, 5.6, title="Did Stitching Leave Any Marks? (100% Seamless!)")
    tb_pt2 = s6.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(2.3))
    tf_pt2 = tb_pt2.text_frame
    tf_pt2.word_wrap = True

    pt2_text = [
        ("The Stitching Question: ", "If you cut an image into 4 pieces and rejoin them, do ugly borders or lines appear?"),
        ("Our Seam Audit: ", "We tested error along the border vs inside the image."),
        ("Seam Border Error: ", "1.00 pixel error along the border."),
        ("Inside Patch Error: ", "1.02 pixel error inside the patch."),
        ("Verdict: ", "Difference is just 0.02 pixels! Completely invisible and smooth stitching.")
    ]
    for i, (b, t) in enumerate(pt2_text):
        p = tf_pt2.paragraphs[0] if i == 0 else tf_pt2.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = ACCENT_GREEN
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10.5); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(2)

    stitch_img = os.path.join(FIG_DIR, "fig_patch_stitching-1.png")
    if os.path.exists(stitch_img):
        s6.shapes.add_picture(stitch_img, Inches(7.033), Inches(4.1), Inches(5.3), Inches(2.65))

    # =========================================================================
    # SLIDE 7: Median Filtering & Results Obtained
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Quantum Median Filter (QMF) & The Big Denoising Result", "Noise Cleaning & Proof", 7)

    # Left: How QMF cleans noise
    add_card(s7, 0.8, 1.35, 5.7, 5.6, title="How Our Quantum Denoising Works")
    tb_q1 = s7.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(2.2))
    tf_q1 = tb_q1.text_frame
    tf_q1.word_wrap = True

    q1_text = [
        ("The Noise Problem: ", "Sensor heat creates random black and white dots (5% impulse noise)."),
        ("3-Qubit Comparator Unit: ", "We designed a 3-qubit circuit with Toffoli and Fredkin gates that compares neighbor pixels reversibly without collapsing quantum states."),
        ("Smart Selective Logic: ", "It leaves real lung tissue untouched and ONLY replaces isolated noise dots with the local median!"),
        ("Why Edge Preservation Matters: ", "Normal blurring filters make bone edges fuzzy. Our QMF keeps bone and lung edges 100% sharp.")
    ]
    for i, (b, t) in enumerate(q1_text):
        p = tf_q1.paragraphs[0] if i == 0 else tf_q1.add_paragraph()
        r1 = p.add_run(); r1.text = "• " + b; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(3)

    pipe6_img = os.path.join(FIG_DIR, "fig_pipeline_6panel.png")
    if os.path.exists(pipe6_img):
        s7.shapes.add_picture(pipe6_img, Inches(1.0), Inches(4.1), Inches(5.3), Inches(2.65))

    # Right: The Huge Numerical Result
    add_card(s7, 6.833, 1.35, 5.7, 5.6, title="The Big Result: 200 Patients Ablation Test")
    tb_q2 = s7.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(4.9))
    tf_q2 = tb_q2.text_frame
    tf_q2.word_wrap = True

    p_tbl = tf_q2.paragraphs[0]
    p_tbl.text = "WHAT HAPPENS WITH VS WITHOUT OUR FILTER:"
    p_tbl.font.size = Pt(11)
    p_tbl.font.bold = True
    p_tbl.font.color.rgb = NAVY_TITLE

    p_body = tf_q2.add_paragraph()
    p_body.text = (
        "1. Noisy Input (5% Spikes):\n"
        "   • MSE Error: 1,122.08  |  PSNR: 18.01 dB\n\n"
        "2. Brightening WITHOUT Our Filter:\n"
        "   • MSE Error: 714.24  |  PSNR: 19.97 dB\n"
        "   • Noise dots got brighter! Image stayed ruined!\n\n"
        "3. Brightening WITH Our Filter (Proposed):\n"
        "   • MSE Error: 66.93 (90.6% NOISE REDUCTION!)\n"
        "   • PSNR: 32.57 dB (+12.60 dB HUGE QUALITY LEAP!)\n"
        "   • SSIM Similarity: 0.991 (99.1% match to perfect truth!)"
    )
    p_body.font.size = Pt(10.5)
    p_body.font.color.rgb = NAVY_SUB
    p_body.space_before = Pt(6)

    p_summary = tf_q2.add_paragraph()
    p_summary.text = (
        "TAKEAWAY FOR EVALUATORS:\n"
        "This proves that pre-cleaning noise in quantum is mandatory! Without it, quantum brightness makes noise worse. With it, error drops by 90.6%!"
    )
    p_summary.font.size = Pt(10.5)
    p_summary.font.bold = True
    p_summary.font.color.rgb = ACCENT_GREEN
    p_summary.space_before = Pt(8)

    # =========================================================================
    # SLIDE 8: Differencing: Classical vs. Quantum
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Classical vs. Quantum: Direct Side-by-Side Comparison", "Clear Comparison", 8)

    add_card(s8, 0.8, 1.35, 11.733, 5.6, title="Simple Head-to-Head Comparison Matrix")

    rows, cols = 8, 3
    left, top, width, height = Inches(1.0), Inches(1.85), Inches(11.333), Inches(4.7)
    table_shape = s8.shapes.add_table(rows, cols, left, top, width, height)
    tbl = table_shape.table
    tbl.columns[0].width = Inches(2.5)
    tbl.columns[1].width = Inches(4.416)
    tbl.columns[2].width = Inches(4.416)

    headers = ["Feature / Question", "Classical Computer (CPU / GPU)", "Our Quantum Pipeline (FRQI)"]
    for col_idx, h in enumerate(headers):
        cell = tbl.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = HIGHLIGHT_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = NAVY_TITLE

    matrix_rows = [
        ("How is the image stored?", "2D numbers stored in separate RAM addresses", "Single quantum wavefunction |ψ⟩ in Hilbert space"),
        ("How many addresses / qubits?", "N^2 memory bytes (e.g. 1 million for 1024x1024)", "Only 2*log2(N) + 1 qubits (only 21 qubits for 1024x1024!)"),
        ("Brightness & Negative Speed", "Slow O(N^2) loop touching every pixel one-by-one", "Instant O(1) single quantum gate applied to color qubit"),
        ("How noise is cleaned", "CPU sorts pixel numbers in memory array", "3-qubit comparator network (Toffoli + Fredkin gates)"),
        ("How do we see the result?", "Instantly read from RAM screen buffer", "Projective measurement shots (AerSimulator sampling)"),
        ("What limits the system?", "Memory bandwidth and CPU overheating", "Qubit decoherence time (T1, T2) and CNOT gate depth"),
        ("Main Advantage", "Simple to display on existing monitors", "Superposition parallelism + direct bridge to Quantum AI")
    ]

    for row_idx, r_data in enumerate(matrix_rows, start=1):
        for col_idx, val in enumerate(r_data):
            cell = tbl.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = HEADER_BG if row_idx % 2 == 0 else BG_COLOR
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(10)
            if col_idx == 0:
                p.font.bold = True
                p.font.color.rgb = NAVY_SUB
            else:
                p.font.color.rgb = BODY_TEXT

    # =========================================================================
    # SLIDE 9: End Results, Metrics & Cost Analysis
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Final Results: Fidelity Scores, Images & Resource Costs", "Results & Cost Analysis", 9)

    # Left: Shot Scaling & Numbers
    add_card(s9, 0.8, 1.35, 5.7, 5.6, title="1. Fidelity Scores: As Shots Increase, Error Disappears")
    tb_m1 = s9.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(2.3))
    tf_m1 = tb_m1.text_frame
    tf_m1.word_wrap = True

    m1_simple = (
        "• Ideal Simulator (No noise): PSNR = 100 dB | SSIM = 1.000 | MSE = 0.00 (Flawless math!)\n"
        "• 2,048 shots: PSNR = 24.22 dB | SSIM = 0.941\n"
        "• 8,192 shots: PSNR = 30.90 dB | SSIM = 0.985\n"
        "• 32,768 shots: PSNR = 36.83 dB | SSIM = 0.996\n"
        "• 262,144 shots: PSNR = 45.78 dB | SSIM = 0.9995 | MSE = 1.73\n"
        "Result: At 262k shots, quantum output matches classical truth by 99.95%!"
    )
    p_m1 = tf_m1.paragraphs[0]
    p_m1.text = m1_simple
    p_m1.font.size = Pt(10)
    p_m1.font.color.rgb = BODY_TEXT

    shot_img = os.path.join(FIG_DIR, "fig_shot_scaling-1.png")
    if os.path.exists(shot_img):
        s9.shapes.add_picture(shot_img, Inches(1.0), Inches(4.1), Inches(5.3), Inches(2.65))

    # Right: Honest Cost Analysis
    add_card(s9, 6.833, 1.35, 5.7, 5.6, title="2. Honest Cost Breakdown (No False Claims!)")
    tb_m2 = s9.shapes.add_textbox(Inches(7.033), Inches(1.85), Inches(5.3), Inches(2.3))
    tf_m2 = tb_m2.text_frame
    tf_m2.word_wrap = True

    m2_simple = (
        "• Quantum Gate Speed: Changing brightness takes only 35 nanoseconds (O(1) instant gate!).\n"
        "• But Loading Takes Time: State preparation takes 3,584 CNOTs.\n"
        "• Why Our Patching Saved the Project: If we didn't patch, loading would take 820,000x more time and crash! Patching made it practical for NISQ computers.\n"
        "• Future Value: In Quantum AI, this clean quantum state goes straight into a Quantum Neural Network without needing readout!"
    )
    p_m2 = tf_m2.paragraphs[0]
    p_m2.text = m2_simple
    p_m2.font.size = Pt(10)
    p_m2.font.color.rgb = NAVY_SUB

    cost_img = os.path.join(FIG_DIR, "fig_resource_cost-1.png")
    if os.path.exists(cost_img):
        s9.shapes.add_picture(cost_img, Inches(7.033), Inches(4.1), Inches(5.3), Inches(2.65))

    # =========================================================================
    # SLIDE 10: Reference Research Papers & Deliverables
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Foundational Research Papers & Final Deliverables", "References & Hand-off", 10)

    add_card(s10, 0.8, 1.35, 11.733, 5.6, title="8 Real Peer-Reviewed Papers That Grounded Our Work")
    tb_ref = s10.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(11.3), Inches(4.9))
    tf_ref = tb_ref.text_frame
    tf_ref.word_wrap = True

    refs_simple = [
        ("Le, Dong, & Hirota (2011) - FRQI Paper: ", "Gave us the core mathematical formula to turn pixels into quantum angles."),
        ("Wang, Peng, Lu, Summers, et al. (CVPR 2017) - NIH ChestX-ray14: ", "Gave us our official test dataset of 200 real patient X-rays and disease ground truth."),
        ("Zhang, Lu, Gao, & Wang (2013) - NEQR Paper: ", "Alternative quantum image method; we compared it and chose FRQI because it uses fewer qubits."),
        ("Rajpurkar et al. (2017) - CheXNet (Stanford): ", "Standard medical paper that guided which lung diseases (nodules, effusions) are most critical."),
        ("Wang & Fang (2020) - Quantum Median Filtering: ", "Inspired our 3-qubit comparator circuit using Toffoli and Fredkin gates."),
        ("Hu, Zhang, Gao, et al. (2019) - Quantum Image Processing Review: ", "Survey paper that guided our single-gate Pauli-X and Ry rotation transformations."),
        ("Boyat & Joshi (2015) - Noise Models: ", "Provided the standard 5% impulse sensor noise model for X-ray detector plates."),
        ("Preskill (2018) - NISQ Era Paper: ", "Taught us that quantum hardware has limits, motivating our 8x8 patch decomposition.")
    ]

    for i, (b, t) in enumerate(refs_simple):
        p = tf_ref.paragraphs[0] if i == 0 else tf_ref.add_paragraph()
        r1 = p.add_run(); r1.text = f"{i+1}. " + b; r1.font.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = NAVY_SUB
        r2 = p.add_run(); r2.text = t; r2.font.size = Pt(10); r2.font.color.rgb = BODY_TEXT
        if i > 0: p.space_before = Pt(3)

    p_deliv = tf_ref.add_paragraph()
    p_deliv.text = (
        "OFFICIAL PROJECT DELIVERABLES (COMPLETED):\n"
        "• 25-Page Research Report (IEEE single-column format, Turnitin 4% similarity verified).\n"
        "• Overleaf Project 'Group09' shared with supervisor Dr. Kiran Khatter.\n"
        "• Complete Open-Source GitHub Repository: https://github.com/HIMpcgithub3000/Quantum_image"
    )
    p_deliv.font.size = Pt(10.5)
    p_deliv.font.bold = True
    p_deliv.font.color.rgb = ACCENT_BLUE
    p_deliv.space_before = Pt(8)

    prs.save("Quantum_Image_Processing_10_Slides.pptx")
    print("Successfully built intuitive, easy-to-understand 10-slide presentation!")

if __name__ == "__main__":
    create_presentation()
