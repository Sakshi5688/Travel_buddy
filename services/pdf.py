"""Turn a trip plan into a downloadable PDF."""
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def make_pdf(plan):
    buffer = BytesIO()
    styles = getSampleStyleSheet()

    def line(text, style="BodyText"):
        return Paragraph(escape(str(text)), styles[style])

    story = [line(f"Trip to {plan['destination']}", "Title"), line(plan["summary"])]

    for day in plan["days"]:
        story += [
            Spacer(1, 12),
            line(f"Day {day['day']}: {day['title']}", "Heading2"),
            line(f"Morning: {day['morning']}"),
            line(f"Afternoon: {day['afternoon']}"),
            line(f"Evening: {day['evening']}"),
            line(f"Food to try: {day['food']}"),
        ]

    budget = plan["budget"]
    story += [Spacer(1, 12), line("Estimated budget (INR, per person)", "Heading2")]
    story += [line(f"{name.title()}: {amount:,}") for name, amount in budget.items()]
    story.append(line(f"Total: {sum(budget.values()):,}", "Heading3"))

    SimpleDocTemplate(buffer, title="TravelBuddy trip plan").build(story)
    return buffer.getvalue()
