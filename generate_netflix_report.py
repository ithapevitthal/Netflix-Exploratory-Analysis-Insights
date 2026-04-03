from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

c = canvas.Canvas('netflix_titles_analysis_report.pdf', pagesize=letter)
w, h = letter
c.setFont('Helvetica-Bold', 16)
c.drawString(1*inch, h-1*inch, 'Netflix Titles Dataset – Exploratory Analysis & Insights')

c.setFont('Helvetica', 10)
text = c.beginText(1*inch, h-1.4*inch)
lines = [
    'Dataset: netflix_titles.csv',
    ' ',
    '1. Data Understanding & Cleaning:',
    ' - Converted date_added to datetime, filled missing director/cast.',
    ' - Created release_decade, is_movie, and release_year features.',
    ' ',
    '2. Feature Engineering:',
    ' - Extracted top 5 countries, genre counts, content type distribution.',
    ' ',
    '3. Visualization:',
    ' - Pie: movie vs tv show',
    ' - Line: content released per year',
    ' - Bar: top 10 genres',
    ' - Heatmap: country type volume (top 10 countries)',
    ' ',
    '4. Trend prediction:',
    ' - Linear regression forecasts 2023/2024 content counts.',
    ' ',
    'Use the notebook netflix_titles_analysis.ipynb for full code and charts.',
]
for line in lines:
    text.textLine(line)

c.drawText(text)
c.save()
print('netflix_titles_analysis_report.pdf created successfully')
