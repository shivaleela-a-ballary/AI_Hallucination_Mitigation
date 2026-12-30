# Script to assemble and validate the full report
import os
import shutil
import sys

# Add scratch to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from preliminary import get_preliminary
from chapter1 import get_chapter1
from chapter2 import get_chapter2
from chapter3 import get_chapter3
from chapter4 import get_chapter4
from chapter5 import get_chapter5
from chapter6 import get_chapter6
from chapter7 import get_chapter7
from chapter8_references import get_chapter8_and_references

def assemble():
    print("Beginning assembly...")
    
    # Backup original file if not already backed up
    if os.path.exists("AI_Hallucination_Mitigation_Project_Report.tex") and not os.path.exists("AI_Hallucination_Mitigation_Project_Report_backup.tex"):
        shutil.copyfile("AI_Hallucination_Mitigation_Project_Report.tex", "AI_Hallucination_Mitigation_Project_Report_backup.tex")
        print("Created backup of original file.")

    prelim = get_preliminary()
    ch1 = get_chapter1()
    ch2 = get_chapter2()
    ch3 = get_chapter3()
    ch4 = get_chapter4()
    ch5 = get_chapter5()
    ch6 = get_chapter6()
    ch7 = get_chapter7()
    ch8_ref = get_chapter8_and_references()

    # Combine
    full_latex = prelim + ch1 + ch2 + ch3 + ch4 + ch5 + ch6 + ch7 + ch8_ref

    # Validate pages
    body_text = ch1 + ch2 + ch3 + ch4 + ch5 + ch6 + ch7 + ch8_ref
    body_pages = body_text.split(r"\newpage")
    
    # Note: the last page in ch8_ref does not end with \newpage, it ends with \end{document}
    # Let's count pages in body
    total_body_pages = len(body_pages)
    if body_pages[-1].strip() == "" or r"\end{document}" in body_pages[-1]:
        # If the last split element contains \end{document}, it is indeed the last page
        pass
    
    print(f"Total preliminary length: {len(prelim)} characters")
    print(f"Total body text length: {len(body_text)} characters")
    print(f"Total document length: {len(full_latex)} characters")
    print(f"Total words in body: {len(body_text.split())} words")
    print(f"Total body pages separated by \\newpage: {len(body_pages)}")
    
    # Inspect word count per page in body
    for idx, page in enumerate(body_pages, 1):
        if r"\end{document}" in page:
            p_clean = page.replace(r"\end{document}", "")
        else:
            p_clean = page
        words = len(p_clean.split())
        has_fig = "imageplaceholder" in page
        has_tab = "begin{table}" in page
        tag = ""
        if has_fig: tag += "[FIG] "
        if has_tab: tag += "[TAB] "
        print(f"Page {idx:2d}: {words:3d} words {tag}")

    # Write out
    with open("AI_Hallucination_Mitigation_Project_Report.tex", "w", encoding="utf-8") as f:
        f.write(full_latex)
    
    print("Successfully generated AI_Hallucination_Mitigation_Project_Report.tex!")

if __name__ == "__main__":
    assemble()
