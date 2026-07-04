from pydantic import BaseModel


class ResumeResponse(BaseModel):
    html_content: str
    pdf_filename: str
    selected_template: str