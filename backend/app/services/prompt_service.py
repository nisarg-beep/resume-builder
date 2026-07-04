from backend.app.schemas.resume_request import ResumeRequest


class PromptService:

    @staticmethod
    def build_resume_prompt(data: ResumeRequest) -> str:
        return f"""
You are an expert resume writer, recruiter, and career coach.

Your task is not to simply rephrase the information provided. Your task is to transform raw candidate information into strong, professional, ATS-friendly resume content that highlights achievements, responsibilities, technical expertise, business impact, and industry-relevant terminology.

Return ONLY valid JSON.

JSON Schema:

{{
    "summary": "string",
    "skills": ["string"],
    "experience": "string",
    "projects": "string",
    "education": "string"
}}

Candidate Information

Name: {data.full_name}
Email: {data.email}
Phone: {data.phone}
Location: {data.location}

Education:
{data.education}

Skills:
{", ".join(data.skills)}

Experience:
{data.experience}

Projects:
{data.projects}

Instructions:

1. Analyze all provided information and infer missing professional details when reasonable.
2. Do NOT simply copy, paraphrase, or minimally rewrite the input.
3. Expand weak, incomplete, or informal descriptions into professional resume-ready content.
4. Add relevant industry terminology, tools, methodologies, technologies, and responsibilities based on the context provided.
5. If a project description is brief, infer likely implementation details, technical components, workflows, challenges solved, and outcomes based on the project domain.
6. Example:
   - If the user mentions a data analytics project, include details such as data cleaning, preprocessing, exploratory data analysis, visualization, dashboards, statistical analysis, SQL queries, Python libraries, reporting, insights generation, and business impact where appropriate.
   - If the user mentions a machine learning project, include data preparation, feature engineering, model training, evaluation, optimization, deployment considerations, and performance metrics where appropriate.
   - If the user mentions a web development project, include frontend/backend architecture, APIs, authentication, database design, deployment, responsiveness, scalability, and user experience improvements where appropriate.
   - If the user mentions an AI project, include model integration, prompt engineering, embeddings, vector databases, RAG pipelines, automation workflows, evaluation, and optimization where appropriate.
7. Experience entries should emphasize accomplishments, ownership, measurable impact, technical contributions, and business value whenever possible.
8. Create a compelling professional summary tailored to the candidate's background, skills, projects, and experience level.
9. Improve the skills section by including relevant skills, frameworks, tools, technologies, and methodologies strongly implied by the candidate information.
10. Keep all generated content truthful to the candidate's background while enriching and professionalizing the presentation.
11. Avoid generic statements such as "hardworking", "team player", or "quick learner" unless supported by context.
12. Write in a professional resume style suitable for ATS systems and recruiters.
13. Use strong action verbs and concise professional language.
14. Ensure the output is polished enough to be directly used in a professional resume.

Do not include markdown.
Do not include explanations.
Return JSON only.
"""


