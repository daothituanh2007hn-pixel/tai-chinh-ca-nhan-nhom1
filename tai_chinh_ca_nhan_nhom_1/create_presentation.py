"""
Script tạo PowerPoint presentation cho Personal Financial Analysis System
5 slides: Intro, System Architecture, Features, AI Insights, Conclusion
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    """Tạo PowerPoint presentation với 5 slides"""
    
    # Tạo presentation object
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Color scheme
    TITLE_COLOR = RGBColor(0, 102, 204)  # Blue
    ACCENT_COLOR = RGBColor(255, 102, 0)  # Orange
    TEXT_COLOR = RGBColor(51, 51, 51)    # Dark gray
    BG_COLOR = RGBColor(240, 245, 250)   # Light blue
    
    def add_slide_with_title(title_text):
        """Helper function để thêm slide với title"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
        # Set background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(255, 255, 255)
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        p = title_frame.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(54)
        p.font.bold = True
        p.font.color.rgb = TITLE_COLOR
        
        # Add separator line
        line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.3), Inches(9), Inches(0))
        line.line.color.rgb = ACCENT_COLOR
        line.line.width = Pt(3)
        
        return slide
    
    # ==================== SLIDE 1: TITLE SLIDE ====================
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide1.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = TITLE_COLOR
    
    # Main title
    title_box = slide1.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = "💰 Personal Financial Analysis System"
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide1.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    p = subtitle_frame.paragraphs[0]
    p.text = "AI-Powered Data Analysis & Smart Financial Insights"
    p.font.size = Pt(28)
    p.font.color.rgb = ACCENT_COLOR
    p.alignment = PP_ALIGN.CENTER
    
    # Footer
    footer_box = slide1.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.8))
    footer_frame = footer_box.text_frame
    p = footer_frame.paragraphs[0]
    p.text = "Group Project | Python Data Science | 2026"
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(200, 200, 200)
    p.alignment = PP_ALIGN.CENTER
    
    # ==================== SLIDE 2: PROJECT OVERVIEW ====================
    slide2 = add_slide_with_title("📊 Project Overview")
    
    # Content
    content_box = slide2.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(8.4), Inches(5))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    objectives = [
        "✅ Track & analyze personal expenses efficiently",
        "✅ Automatically categorize 30+ transaction types",
        "✅ Generate AI-powered financial insights & recommendations",
        "✅ Forecast 12-month financial trends with confidence intervals",
        "✅ Visualize spending patterns with 5+ interactive charts",
        "✅ Apply Pareto analysis (20/80 rule) for expense optimization",
        "✅ Assess financial health with comprehensive risk scoring"
    ]
    
    for i, obj in enumerate(objectives):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        p.text = obj
        p.font.size = Pt(18)
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(8)
        p.space_after = Pt(8)
        p.level = 0
    
    # ==================== SLIDE 3: SYSTEM ARCHITECTURE ====================
    slide3 = add_slide_with_title("🏗️ System Architecture")
    
    # Architecture steps
    steps = [
        ("1️⃣ Data Input", "Read CSV files with transaction data"),
        ("2️⃣ Data Cleaning", "Remove outliers, handle missing values"),
        ("3️⃣ Auto Classification", "Categorize expenses (30+ categories)"),
        ("4️⃣ Financial Analysis", "Calculate metrics & monthly trends"),
        ("5️⃣ Forecasting", "Predict 12-month balance trends"),
        ("6️⃣ Visualization", "Generate 5+ professional charts"),
        ("7️⃣ AI Insights", "Generate smart recommendations & insights")
    ]
    
    y_pos = 1.8
    for step, description in steps:
        # Step number box
        shape = slide3.shapes.add_shape(1, Inches(0.8), Inches(y_pos), Inches(0.4), Inches(0.35))
        shape.fill.solid()
        shape.fill.fore_color.rgb = ACCENT_COLOR
        shape.line.color.rgb = ACCENT_COLOR
        
        # Step text
        step_box = slide3.shapes.add_textbox(Inches(1.4), Inches(y_pos-0.05), Inches(7.5), Inches(0.4))
        step_frame = step_box.text_frame
        p = step_frame.paragraphs[0]
        p.text = step + " → " + description
        p.font.size = Pt(15)
        p.font.color.rgb = TEXT_COLOR
        p.font.bold = True
        
        y_pos += 0.75
    
    # ==================== SLIDE 4: AI INSIGHTS & FEATURES ====================
    slide4 = add_slide_with_title("🤖 AI Insights & Advanced Features")
    
    # Split into two columns
    left_box = slide4.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4.5), Inches(5))
    left_frame = left_box.text_frame
    left_frame.word_wrap = True
    
    features_left = [
        "📊 Spending Pattern Analysis",
        "Automatic weekday/hour detection",
        "",
        "📈 Trend Forecasting",
        "ML-based predictions with confidence",
        "",
        "🎯 Pareto Analysis",
        "20% categories → 80% spending"
    ]
    
    for i, feat in enumerate(features_left):
        if i == 0:
            p = left_frame.paragraphs[0]
        else:
            p = left_frame.add_paragraph()
        p.text = feat
        if feat.startswith("•") or feat.startswith("�"):
            p.font.bold = True
            p.font.size = Pt(16)
        else:
            p.font.size = Pt(14)
        p.font.color.rgb = TEXT_COLOR
        p.level = 0 if "•" in feat else 1
    
    # Right column
    right_box = slide4.shapes.add_textbox(Inches(5.2), Inches(1.8), Inches(4.3), Inches(5))
    right_frame = right_box.text_frame
    right_frame.word_wrap = True
    
    features_right = [
        "💚 Financial Health Score",
        "0-100 score based on 4 metrics",
        "",
        "🛡️ Risk Assessment",
        "Detect spending anomalies",
        "",
        "💡 Smart Recommendations",
        "AI-powered actionable advice"
    ]
    
    for i, feat in enumerate(features_right):
        if i == 0:
            p = right_frame.paragraphs[0]
        else:
            p = right_frame.add_paragraph()
        p.text = feat
        if feat.startswith("•") or feat.startswith("💚") or feat.startswith("🛡️") or feat.startswith("💡"):
            p.font.bold = True
            p.font.size = Pt(16)
        else:
            p.font.size = Pt(14)
        p.font.color.rgb = TEXT_COLOR
        p.level = 0 if any(x in feat for x in ["💚", "🛡️", "💡"]) else 1
    
    # ==================== SLIDE 5: TECHNOLOGY STACK & CONCLUSION ====================
    slide5 = add_slide_with_title("🚀 Technology Stack & Conclusion")
    
    # Technologies
    tech_box = slide5.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(8.4), Inches(3))
    tech_frame = tech_box.text_frame
    tech_frame.word_wrap = True
    
    techs = [
        "🐍 Python 3.x with advanced type hints",
        "📊 pandas, numpy - data manipulation",
        "📈 matplotlib, seaborn, plotly - visualization",
        "🤖 scikit-learn - machine learning algorithms",
        "⚡ Professional code quality (PEP 8, docstrings, error handling)"
    ]
    
    for i, tech in enumerate(techs):
        if i == 0:
            p = tech_frame.paragraphs[0]
        else:
            p = tech_frame.add_paragraph()
        p.text = tech
        p.font.size = Pt(16)
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(6)
        p.space_after = Pt(6)
    
    # Conclusion
    conclusion_box = slide5.shapes.add_textbox(Inches(0.8), Inches(5), Inches(8.4), Inches(2))
    conclusion_frame = conclusion_box.text_frame
    conclusion_frame.word_wrap = True
    
    p = conclusion_frame.paragraphs[0]
    p.text = "✨ Key Achievements"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = ACCENT_COLOR
    
    conclusion = [
        "✅ 8+ specialized Python modules",
        "✅ 7 AI functions for intelligent analysis",
        "✅ 5+ interactive visualizations",
        "✅ Scalable & maintainable architecture"
    ]
    
    for conclusion_item in conclusion:
        p = conclusion_frame.add_paragraph()
        p.text = conclusion_item
        p.font.size = Pt(14)
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(4)
    
    # Save presentation
    output_path = "bao_cao/Financial_Analysis_Presentation.pptx"
    prs.save(output_path)
    print(f"✅ PowerPoint presentation created: {output_path}")
    return output_path

if __name__ == "__main__":
    try:
        create_presentation()
        print("\n🎉 Presentation ready for delivery!")
    except ImportError:
        print("❌ python-pptx not installed")
        print("Install using: pip install python-pptx")
    except Exception as e:
        print(f"❌ Error creating presentation: {e}")
