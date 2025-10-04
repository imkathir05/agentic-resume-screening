from openai import OpenAI
from dotenv import load_dotenv
import os
from pydantic import BaseModel, Field
from app.prompts import EXTRACT_JD_DETAILS
import json

client = OpenAI()

def analyze_jd(text: str) -> str:
    """
    Function to analyze the extracted text from a job description using OpenAI's API.
    """
    prompt = EXTRACT_JD_DETAILS.format(jd_text=text)
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
        )
        response_content = response.choices[0].message.content
        print("Response from OpenAI API for JD:", response_content)
        
        # Validate that the response is valid JSON
        if response_content and response_content.strip():
            try:
                # Try to parse as JSON to validate
                json.loads(response_content)
                return response_content
            except json.JSONDecodeError:
                # If not valid JSON, return default structure
                return json.dumps({
                    "min_work_experience": None,
                    "max_work_experience": None,
                    "skills": []
                })
        else:
            # Empty response
            return json.dumps({
                "min_work_experience": None,
                "max_work_experience": None,
                "skills": []
            })
    except Exception as e:
        return json.dumps({
            "min_work_experience": None,
            "max_work_experience": None,
            "skills": []
        })
    





