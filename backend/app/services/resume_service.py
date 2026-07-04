import json
from uuid import uuid4

from backend.app.schemas.resume_request import ResumeRequest
from backend.app.services.prompt_service import PromptService
from backend.app.services.ollama_service import OllamaService
from backend.app.services.template_service import TemplateService
from backend.app.services.pdf_service import PdfService


class ResumeService:

    MODEL_NAME = "hhao/qwen2.5-coder-tools:latest"

    @classmethod
    def generate_resume(
        cls,
        request_data: ResumeRequest
    ):

        prompt = PromptService.build_resume_prompt(
            request_data
        )

        ai_response = OllamaService.generate_resume_content(
            model=cls.MODEL_NAME,
            prompt=prompt
        )

        ai_content = json.loads(
            ai_response
        )

        resume_context = (
            TemplateService.prepare_resume_context(
                candidate_data=request_data.model_dump(),
                ai_content=ai_content
            )
        )

        pdf_filename = (
            f"resume_{uuid4().hex}.pdf"
        )

        pdf_path = PdfService.generate_pdf(
            resume_data=resume_context,
            filename=pdf_filename
        )

        return {
            "resume_data": resume_context,
            "pdf_path": pdf_filename
        }