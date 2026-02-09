from typing import Optional
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini",temperature = 0.3)


class JobMatch(BaseModel):
    fit_for_the_job:bool = Field(description="True if the candidate meets the minimum requirements")
    match_percentage: int = Field(description="How sure the LLM is in percentage that this cv matches the job description")
    missing_skills: Optional[list[str]] = Field(default=None, description="How many skills if any does the client not have to do this job")
    strengths: list[str] = Field(description="What are the skills that the client right now has in order to do the job")
    reasoning: list[str] = Field(description = "Explain why does the client fit the job or does not fit the job position")
    


output_parser = PydanticOutputParser(pydantic_object=JobMatch)


few_shot_examples = """
EXAMPLE 1 (Good Fit):
CV: "Senior Dev, 10 years Python, AWS Certified, Expert in Django."
Job Description: "Python lead needed with cloud experience and 8+ years experience."
Output: {{ "fit_for_the_job": true, "match_percentage": 98, "missing_skills": [], "strengths": ["10 years Python", "AWS Certification"], "reasoning": ["Candidate exceeds experience requirements and has exact tech stack."] }}

EXAMPLE 2 (Insufficient Info):
CV: "Contact me at 555-0199."
Job Description: "React Developer."
Output: {{ "fit_for_the_job": false, "match_percentage": 0, "missing_skills": null, "strengths": [], "reasoning": ["Insufficient information."] }}

EXAMPLE 3 (Bad Fit):
CV: "Certified Yoga Instructor with 5 years experience."
Job Description: "Cybersecurity Analyst."
Output: {{ "fit_for_the_job": false, "match_percentage": 0, "missing_skills": null, "strengths": [], "reasoning": ["Candidate background in wellness does not match technical cybersecurity requirements."] }}
"""

prompt = PromptTemplate(
    input_variables=["users_cv", "job_description"],
    partial_variables={
        "format_instructions": output_parser.get_format_instructions(),
        "few_shot_examples": few_shot_examples
    },
    template="""
    You are an expert Technical Recruiter with 20 years of experience.
    Your task is to analyze a candidate's CV against a Job Description.
    
    Follow the logic shown in these examples:
    {few_shot_examples}
    
    RULES:
    1. If the candidate is not a good fit, set fit_for_the_job to False and explain in reasoning.
    2. If information is missing, set fit_for_the_job to False and reasoning to 'Insufficient information.'
    3. Strictly follow the JSON format provided below.

    Format Instructions:
    {format_instructions}
    
    Candidate CV:
    {users_cv}
    
    Job Description:
    {job_description}
    
    Analyze strictly based on the text provided.
    """
)


chain = prompt | llm | output_parser

cv_text = input("Paste CV: ")
jd_text = input("Paste JD: ")


result = chain.invoke({"users_cv": cv_text, "job_description": jd_text})


print(result)