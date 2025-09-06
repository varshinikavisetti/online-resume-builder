from flask import Flask, render_template, request, send_file
from fpdf import FPDF
import os

app = Flask(__name__)

# Professional PDF class
class PDF(FPDF):
    def header(self):
        # Navy blue header bar for name
        self.set_fill_color(44, 62, 80)  # Navy Blue
        self.rect(0, 0, 210, 30, 'F')

        self.set_xy(10, 8)
        self.set_font("Arial", 'B', 20)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, self.name, ln=True, align="C")
        self.ln(20)  # spacing below header

    def add_contact_info(self, email, phone, linkedin, github):
        self.set_font("Arial", '', 11)
        self.set_text_color(0, 0, 0)

        # Contact info inline with icons
        contact_line = f"[Email] {email}   |   [Phone] {phone}   |   [LinkedIn] {linkedin}   |   [GitHub] {github}"
        self.multi_cell(0, 8, contact_line, align="C")
        self.ln(5)

        # Divider line below contact info
        self.set_draw_color(180, 180, 180)
        self.set_line_width(0.3)
        self.line(20, self.get_y(), 190, self.get_y())
        self.ln(8)

    def section_title(self, title):
        # Colored background for section titles
        self.set_fill_color(220, 230, 241)  # light blue background
        self.set_font("Arial", 'B', 13)
        self.set_text_color(44, 62, 80)  # Dark blue text
        self.cell(0, 8, title, ln=True, fill=True)
        self.ln(3)

    def section_body(self, text):
        self.set_font("Arial", '', 11)
        self.set_text_color(51, 51, 51)
        self.multi_cell(0, 7, text)
        self.ln(5)  # spacing after each section


@app.route('/')
def index():
    return render_template("index.html")


@app.route('/generate', methods=['POST'])
def generate_resume():
    # Collect form data
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    linkedin = request.form['linkedin']
    github = request.form['github']
    objective = request.form['objective']
    education_level = request.form['education_level']
    college = request.form['college']
    year = request.form['year']
    cgpa = request.form['cgpa']
    skills = request.form['skills']
    experience = request.form['experience']
    projects = request.form['projects']
    achievements = request.form['achievements']

    # Initialize PDF
    pdf = PDF()
    pdf.name = name
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Add contact info
    pdf.add_contact_info(email, phone, linkedin, github)

    # Sections with professional styling
    pdf.section_title("Career Objective")
    pdf.section_body(objective if objective.strip() else "N/A")

    pdf.section_title("Education")
    edu_text = f"{education_level} - {college} ({year}) | CGPA: {cgpa}"
    pdf.section_body(edu_text)

    pdf.section_title("Skills")
    pdf.section_body(skills if skills.strip() else "N/A")

    pdf.section_title("Work Experience / Internships")
    pdf.section_body(experience if experience.strip() else "N/A")

    pdf.section_title("Projects")
    pdf.section_body(projects if projects.strip() else "N/A")

    pdf.section_title("Achievements / Awards")
    pdf.section_body(achievements if achievements.strip() else "N/A")

    # Save PDF
    if not os.path.exists("resume_data"):
        os.makedirs("resume_data")
    file_path = f"resume_data/{name}_resume.pdf"
    pdf.output(file_path)

    return send_file(file_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
