import os

#llm
from langchain_openai import ChatOpenAI

#prompt
from langchain_core.prompts import ChatPromptTemplate

#parser
from langchain_core.output_parsers import PydanticOutputParser

#dotenv
from dotenv import load_dotenv

load_dotenv()

# pydantic model for resume review
from models import ResumeReview

# utils
from utils import extract_text_from_pdf

# pydantic parser
parser = PydanticOutputParser(pydantic_object=ResumeReview)

def build_chain():
    """
    Build and return chain.
    The parser will ensure the LLM output conforms to ResumeReview.
    """

    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY environment variable is required")

    # System and human message templates
    system_template = (
        """
        You are an expert AI resume reviewer.
        Analyze the resume text below and output a JSON with the following fields:
        - name
        - strengths (skills, experiences)
        - weaknesses (skills gaps)
        - recommendations (advice to improve)
        """
    )

    human_template = (
        """
        Resume:\n\n{text}\n\n
        Return only JSON that matches the format instructions below. No extra commentary.
        {format_instructions}
        """
    )
    
    # Build a chat prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_template),
        ("human", human_template),
    ])

    # LLM initialization
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0  # Deterministic output
    )

    # chain using pipe operator
    chain = prompt | llm | parser

    return chain


def review_resume(resume_path: str) -> ResumeReview | None:
    """
    Review a resume and return a JSON with the following fields:
    - name
    - strengths (skills, experiences)
    - weaknesses (skills gaps)
    - recommendations (advice to improve)
    """
    try:
        chain = build_chain()
        print("Resume Reviewer is running...\n")
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please set your OPENAI_API_KEY environment variable.")
        return None
        
    # extract text from resume
    resume_text = extract_text_from_pdf(resume_path)

    response =  chain.invoke({"text": resume_text, "format_instructions": parser.get_format_instructions()})

    print('--------------------------------')
    print(f"name: {response.name}")
    print(f"strengths: {response.strengths}")
    print(f"weaknesses: {response.weaknesses}")
    print(f"recommendations: {response.recommendations}")
    print('--------------------------------')

    return response

if __name__ == "__main__":
    review_resume("resume.pdf")