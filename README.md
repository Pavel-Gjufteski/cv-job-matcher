CV–Job Matcher

A Python project that uses an LLM to evaluate how well a candidate’s CV matches a given Job Description.
The output is structured, deterministic, and machine-readable using Pydantic.

This tool is useful for:

Automated CV screening

Job–candidate fit analysis

HR tooling and internal recruitment systems

AI agents and pipelines (Airflow, APIs, LangChain workflows)

Features

Compares a candidate CV against a job description

Returns structured JSON output

Uses Pydantic for strict schema validation

Handles good fit, bad fit, and insufficient information cases

Easy to extend into an API, agent, or batch pipeline

Output Schema

The model returns the following structured object:
{
  "fit_for_the_job": true,
  "match_percentage": 85,
  "missing_skills": ["Docker", "Kubernetes"],
  "strengths": ["Python", "AWS", "Django"],
  "reasoning": [
    "Candidate meets core backend requirements",
    "Lacks container orchestration experience"
  ]
}
Tech Stack

Python 3.10+

LangChain

OpenAI Chat Models

Pydantic

python-dotenv

Project Structure
cv-job-matcher/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── .env

Setup
1. Clone the repository
git clone https://github.com/Pavel-Gjufteski/cv-job-matcher.git
cd cv-job-matcher

2. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Environment variables

Create a .env file:

OPENAI_API_KEY=your_api_key_here

Usage

Run the script:

python main.py


You will be prompted to paste:

The candidate CV

The job description

The script will return a structured evaluation object.

How It Works

A prompt template defines the evaluation rules

Few-shot examples guide consistent reasoning

The LLM generates output

PydanticOutputParser validates and enforces schema correctness

This ensures predictable, production-safe outputs.

Notes

The model evaluates only the provided text

If information is missing, the result will indicate insufficient data

This project is designed to be easily embedded into larger systems