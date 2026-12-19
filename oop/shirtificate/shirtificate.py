from fpdf import FPDF


class Shirtificate(FPDF):
    def header(self):
        self.set_font("helvetica", "B", 45)
        self.cell(0, 60, "CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")


def main():
    name = input("Name: ").strip()
    pdf = Shirtificate(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()
    pdf.image("shirtificate.png", x=10, y=70, w=190)
    pdf.set_font("helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(140)
    pdf.cell(0, 10, f"{name} took CS50", align="C")
    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
