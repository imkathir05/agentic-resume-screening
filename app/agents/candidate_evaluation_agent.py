from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import CANDIDATE_EVALUATION
import json

client = OpenAI()

def evaluate_candidate(candidate_details: str, jd: str) -> str:
    """
    Function to analyze the extracted text from a resume using OpenAI's API.
    """
    prompt = CANDIDATE_EVALUATION.format(resume_json=candidate_details, jd_json=jd)
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        response_content = response.choices[0].message.content
        print("Response from OpenAI API:", response_content)
        
        # Validate that the response is valid JSON
        if response_content and response_content.strip():
            try:
                # Try to parse as JSON to validate
                json.loads(response_content)
                return response_content
            except json.JSONDecodeError:
                # If not valid JSON, wrap in error format
                return json.dumps({
                    "candidate_status": "Error",
                    "reason": "Invalid response format from AI",
                    "matched_skills": [],
                    "skill_match_percentage": 0,
                    "experience": 0
                })
        else:
            # Empty response
            return json.dumps({
                "candidate_status": "Error",
                "reason": "Empty response from AI",
                "matched_skills": [],
                "skill_match_percentage": 0,
                "experience": 0
            })
    except Exception as e:
        return json.dumps({
            "candidate_status": "Error",
            "reason": f"AI processing error: {str(e)}",
            "matched_skills": [],
            "skill_match_percentage": 0,
            "experience": 0
        })