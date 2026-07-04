from typing import Dict


class TemplateService:

    @staticmethod
    def prepare_resume_context(
        candidate_data: Dict,
        ai_content: Dict
    ) -> Dict:

        return {
            "full_name": candidate_data["full_name"],
            "email": candidate_data["email"],
            "phone": candidate_data["phone"],
            "location": candidate_data["location"],
            "template_name": candidate_data["template_name"],

            "summary": ai_content["summary"],
            "skills": ai_content["skills"],
            "experience": ai_content["experience"],
            "projects": ai_content["projects"],
            "education": ai_content["education"]
        }