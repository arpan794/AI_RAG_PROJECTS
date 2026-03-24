import os
import csv
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_folder(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

def create_sample_pdf(path):
    c = canvas.Canvas(path, pagesize=letter)
    c.drawString(100, 750, "Hello, this is a sample PDF file.")
    c.drawString(100, 730, "It has multiple lines of text.")
    c.drawString(100, 710, "Extract me if you can!")
    c.showPage()
    c.save()

def create_sample_csv(path):
    rows = [
        ["Name", "Age", "Role"],
        ["Alice", "30", "Engineer"],
        ["Bob", "25", "Designer"],
        ["Charlie", "35", "Manager"]
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

def create_sample_html(path):
    html_content = """<!DOCTYPE html>
<html>
<head>
    <title>Sample HTML</title>
</head>
<body>
    <h1>Hello from HTML!</h1>
    <p>This is a sample HTML file with some text.</p>
    <p>BeautifulSoup will extract this text.</p>
</body>
</html>
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_content)

if __name__ == "__main__":
    folder = "rawdata"
    create_folder(folder)

    create_sample_pdf(os.path.join(folder, "sample.pdf"))
    create_sample_csv(os.path.join(folder, "sample.csv"))
    create_sample_html(os.path.join(folder, "sample.html"))

    print(" Sample files created in 'data/' folder")

