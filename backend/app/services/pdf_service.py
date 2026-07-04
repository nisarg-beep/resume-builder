from pathlib import Path

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


class PdfService:

    PDF_DIRECTORY = Path(
        "backend/generated/pdf"
    )

    @classmethod
    def generate_pdf(
        cls,
        resume_data: dict,
        filename: str
    ) -> str:

        cls.PDF_DIRECTORY.mkdir(
            parents=True,
            exist_ok=True
        )

        pdf_path = (
            cls.PDF_DIRECTORY / filename
        )

        document = SimpleDocTemplate(
            str(pdf_path)
        )

        styles = getSampleStyleSheet()

        content = []

        content.append(
            Paragraph(
                resume_data["full_name"],
                styles["Title"]
            )
        )

        content.append(
            Paragraph(
                resume_data["email"],
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                resume_data["phone"],
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                resume_data["location"],
                styles["Normal"]
            )
        )

        content.append(
            Spacer(1, 20)
        )

        sections = [
            "summary",
            "education",
            "experience",
            "projects"
        ]

        for section in sections:

            content.append(
                Paragraph(
                    section.title(),
                    styles["Heading2"]
                )
            )

            content.append(
                Paragraph(
                    str(
                        resume_data.get(
                            section,
                            ""
                        )
                    ),
                    styles["BodyText"]
                )
            )

            content.append(
                Spacer(1, 10)
            )

        content.append(
            Paragraph(
                "Skills",
                styles["Heading2"]
            )
        )

        skills = ", ".join(
            resume_data.get(
                "skills",
                []
            )
        )

        content.append(
            Paragraph(
                skills,
                styles["BodyText"]
            )
        )

        document.build(
            content
        )

        return str(pdf_path)