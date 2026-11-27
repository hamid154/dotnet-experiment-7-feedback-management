#!/usr/bin/env python3
"""Build Experiment 7 PDF in the Practical 6 template format.
Letter size, Times 12pt body (1.5 spacing, justified), Courier 10pt code,
header 'Hamid Hussain(92400103509) Batch-B' + continuous page number.
Ex-7 starts at page 30 (Practical 6 was pages 13-29).
"""
import os
from fpdf import FPDF, XPos, YPos

START_PAGE = 30
OUT = "/home/hatch/workspace/your_files/92400103509_HAMID_HUSSAIN_Experiment7.pdf"
SHOTS = "/home/hatch/workspace/feedback-module/screenshots"
REPO_URL = "https://github.com/hamid154/dotnet-experiment-7-feedback-management"
TITLE = ("Develop Feedback Management Module using MVC Layout, Partial View "
         "& Validation. (HTML Helpers, Validation, Layouts)")

AIM = ("To develop a Feedback Management Module in ASP.NET Core MVC that "
       "lets users submit feedback through a validated form, stores it, and "
       "displays all feedback on a single page, using a shared Layout, "
       "reusable Partial Views and HTML Helpers for the form and validation.")

THEORY = [
    ("MVC Layout: ", "A Layout (_Layout.cshtml) defines the common page "
     "structure - header, navigation menu, footer and script references - once. "
     "Every view uses the same layout through @RenderBody(), so the header, "
     "menu and footer stay the same on all pages and are changed in only one file."),
    ("Partial View: ", "A Partial View is a reusable piece of a view. The "
     "feedback form is kept in _FeedbackForm.cshtml and the single feedback card "
     "in _FeedbackCard.cshtml. They are rendered with the <partial> tag helper, "
     "so the same form and the same card can be used on many pages without "
     "copying the code."),
    ("Validation: ", "Validation is done with Data Annotations on the model "
     "([Required], [EmailAddress], [Range], [StringLength]). The server checks "
     "ModelState.IsValid before saving; the same rules also run in the browser "
     "through jQuery Validation, so wrong input shows an error message at once "
     "and is never saved."),
    ("HTML Helpers: ", "HTML Helpers (LabelFor, TextBoxFor, TextAreaFor, "
     "DropDownListFor, ValidationMessageFor) generate the HTML for form fields "
     "from the model properties. They keep the field name, label and validation "
     "message connected to the model, so the form stays correct when the model changes."),
]

def _read(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read()


CODE_FILES = [
    ("Models:", "Feedback.cs (Model with Validation)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Models/Feedback.cs")),
    ("Controllers:", "FeedbackController.cs (Controller)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Controllers/FeedbackController.cs")),
    ("Views:", "Views/Feedback/Index.cshtml (List View)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Views/Feedback/Index.cshtml")),
    ("Views:", "Views/Feedback/Create.cshtml (Create View)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Views/Feedback/Create.cshtml")),
    ("Views:", "Views/Feedback/ThankYou.cshtml (Thank You View)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Views/Feedback/ThankYou.cshtml")),
    ("Partial Views:", "Views/Shared/_FeedbackForm.cshtml (Partial View - Form)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Views/Shared/_FeedbackForm.cshtml")),
    ("Partial Views:", "Views/Shared/_FeedbackCard.cshtml (Partial View - Card)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Views/Shared/_FeedbackCard.cshtml")),
    ("Layout:", "Views/Shared/_Layout.cshtml (Shared Layout - trimmed to the changed parts)",
     _read("/home/hatch/workspace/feedback-module/FeedbackManagement/Views/Shared/_Layout.cshtml")),
]

FIGURES = [
    ("01-feedback-list.png", "Figure 7.1: All Feedback page - list of submitted feedback with rating cards."),
    ("02-create-form.png", "Figure 7.2: Give Feedback page - the feedback form rendered from the Partial View."),
    ("03-validation-errors.png", "Figure 7.3: Validation errors - submitting the empty form shows one error message per field."),
    ("04-thank-you.png", "Figure 7.4: Thank You page - shown after a valid feedback is submitted."),
    ("05-list-after-submit.png", "Figure 7.5: All Feedback page after submission - the new feedback (Amit Shah) is listed, total is now 3."),
]


class Exp(FPDF):
    def header(self):
        n = START_PAGE + self.page_no() - 1
        self.set_y(10)
        self.set_font("times", "", 11)
        self.set_text_color(0, 0, 0)
        self.cell(12, 6, str(n), new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.cell(0, 6, "Hamid Hussain(92400103509) Batch-B", align="C")
        self.ln(10)

    def h_underlined(self, text, size=14):
        self.set_font("times", "BU", size)
        self.multi_cell(0, 7, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def body(self, text):
        self.set_font("times", "", 12)
        self.multi_cell(0, 6.4, text, align="J",
                        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def code_block(self, code):
        self.set_font("courier", "", 10)
        for line in code.split("\n"):
            line = line.rstrip()
            if line == "":
                self.ln(4.2)
                continue
            self.multi_cell(0, 4.2, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(3)


def build():
    pdf = Exp("P", "mm", "Letter")
    pdf.set_margins(25.4, 20, 25.4)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_title("Experiment 7 - Feedback Management Module")
    pdf.set_author("Hamid Hussain")
    pdf.add_page()

    # title
    pdf.set_font("times", "BU", 15)
    pdf.multi_cell(0, 8, "Experiment 7", align="C",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    pdf.set_font("times", "B", 12)
    pdf.multi_cell(0, 6.4, "AIM: " + TITLE, align="J",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    pdf.set_font("times", "B", 12)
    pdf.multi_cell(0, 6.4, "Source : Practical_7",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)

    # theory
    pdf.h_underlined("Theory:", 13)
    for bold_part, rest in THEORY:
        pdf.set_font("times", "B", 12)
        pdf.write(6.4, bold_part)
        pdf.set_font("times", "", 12)
        pdf.multi_cell(0, 6.4, rest, align="J",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(2)

    # code
    pdf.h_underlined("Code:", 13)
    last_group = None
    for group, fname, code in CODE_FILES:
        if group != last_group:
            pdf.h_underlined(group, 12)
            last_group = group
        pdf.set_font("times", "B", 11)
        pdf.multi_cell(0, 6, fname, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1)
        pdf.code_block(code)

    # output
    pdf.h_underlined("Output:", 13)
    for img, caption in FIGURES:
        path = os.path.join(SHOTS, img)
        if pdf.get_y() > 150:
            pdf.add_page()
        pdf.image(path, x=pdf.l_margin, w=165)
        pdf.ln(2)
        pdf.set_font("times", "B", 11)
        pdf.multi_cell(0, 5.5, caption, align="C",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(4)

    # github url at the end
    pdf.ln(4)
    pdf.set_font("times", "B", 12)
    pdf.multi_cell(0, 6.4, "GitHub URL: " + REPO_URL,
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    pdf.output(OUT)
    print("Wrote:", OUT, os.path.getsize(OUT), "bytes")
    print("Pages:", pdf.pages_count,
          "| manual pages:", START_PAGE, "to", START_PAGE + pdf.pages_count - 1)


if __name__ == "__main__":
    build()
