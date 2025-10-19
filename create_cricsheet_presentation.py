from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
import os

# Folder containing saved visualization images
images_folder = r"D:\Cricsheet Match Data Analysis\charts"  # Change this to your charts folder
output_file = r"D:\Cricsheet Match Data Analysis\Cricsheet_Final_Report.pptx"

# Insights to add (example)
insights = [
    ("Total Matches per Format", "Test, ODI, T20, IPL totals: 880, 3022, 5854, 1148 matches."),
    ("Top 10 Venues", "Dubai, Harare, Eden Gardens are the most frequently used venues."),
    ("Top Teams by Wins", "Australia, India, England lead total wins across formats."),
    ("Top Team per Format", "Australia dominates in ODI matches."),
    ("Average Winning Margin in ODIs", "Average margin is ~77 runs."),
    ("Closest ODI Wins", "Narrowest margin victories were just 1 run."),
    ("Most Frequent Player of the Match in T20", "V Kohli and RG Sharma have maximum awards."),
    ("Most Common Toss Winner in Tests", "England has the highest toss wins in Tests."),
    ("Toss Decision Stats in ODIs", "Fielding first is slightly more common than batting first."),
    ("Top Cities Hosting T20 Matches", "Kigali, Mumbai, Kuala Lumpur are the top cities."),
]

# Create a presentation
prs = Presentation()

# Title Slide
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
slide.shapes.title.text = "Cricsheet Cricket Data Analysis"
slide.placeholders[1].text = "By Pranjal Kumari\nOctober 2025"

# Add each chart slide
for idx, (title, insight) in enumerate(insights):
    slide_layout = prs.slide_layouts[5]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_frame.paragraphs[0].font.size = Pt(28)
    title_frame.paragraphs[0].font.bold = True
    
    # Chart image (assumes PNG files named chart1.png, chart2.png, etc.)
    img_path = os.path.join(images_folder, f"chart{idx+1}.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1), width=Inches(9))
    
    # Insight text
    text_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(9), Inches(1))
    text_frame = text_box.text_frame
    text_frame.text = "Insight: " + insight
    text_frame.paragraphs[0].font.size = Pt(20)

# Summary Slide
slide_layout = prs.slide_layouts[1]  # Title and content
slide = prs.slides.add_slide(slide_layout)
slide.shapes.title.text = "Summary & Key Findings"
summary_text = (
    "- Australia has the most total wins.\n"
    "- Test matches: 880, ODI: 3022, T20: 5854, IPL: 1148 matches.\n"
    "- Narrowest ODI wins by 1 run.\n"
    "- Most frequent Player of the Match: V Kohli, RG Sharma.\n"
    "- Most popular venues: Dubai, Harare, Eden Gardens.\n"
)
slide.placeholders[1].text = summary_text

# Save presentation
prs.save(output_file)
print(f"✅ Presentation saved as '{output_file}'")
