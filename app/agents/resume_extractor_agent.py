from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import EXTRACT_CANDIDATE_DETAILS
import json

# Load environment variables from .env file
load_dotenv()
# Initialize OpenAI client with API key
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def analyze_resume(text: str) -> str:
    """
    Function to analyze the extracted text from a resume using OpenAI's API.
    """
    prompt=EXTRACT_CANDIDATE_DETAILS.format(resume_text=text)
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
        )
        response_content = response.choices[0].message.content
        print("Response from Resume Extractor Agent:", response_content)
        
        # Validate that the response is valid JSON
        if response_content and response_content.strip():
            try:
                # Try to parse as JSON to validate
                json.loads(response_content)
                return response_content
            except json.JSONDecodeError:
                # If not valid JSON, return default structure
                return json.dumps({
                    "name": "Unknown",
                    "email": "unknown@example.com",
                    "phone": "Unknown",
                    "education": None,
                    "work_experience": None,
                    "skills": [],
                    "certifications": []
                })
        else:
            # Empty response
            return json.dumps({
                "name": "Unknown",
                "email": "unknown@example.com",
                "phone": "Unknown",
                "education": None,
                "work_experience": None,
                "skills": [],
                "certifications": []
            })
    except Exception as e:
        return json.dumps({
            "name": "Unknown",
            "email": "unknown@example.com",
            "phone": "Unknown",
            "education": None,
            "work_experience": None,
            "skills": [],
            "certifications": []
        })