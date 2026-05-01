import os
import random

# Optional imports for AI providers
try:
    from anthropic import Anthropic
    HAS_ANTHROPIC = True
except ImportError:
    HAS_ANTHROPIC = False

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

try:
    from google import genai
    HAS_GEMINI = True
except ImportError:
    HAS_GEMINI = False

def _parse_ai_response(text: str) -> dict:
    lines = text.split('\n')
    score = 1.0
    explanation = "Could not parse AI response."
    
    for line in lines:
        if line.startswith("SCORE:"):
            try:
                score = float(line.replace("SCORE:", "").strip())
            except:
                pass
        elif line.startswith("EXPLANATION:"):
            explanation = line.replace("EXPLANATION:", "").strip()
            
    return {
        "multiplier": score,
        "explanation": explanation,
        "ai_used": True
    }

def analyze_repository_concept(repo_data: dict) -> dict:
    """
    Analyzes the repository concept using Anthropic, OpenAI, or Gemini to generate
    a 'virality score' multiplier and a textual explanation.
    Tries Anthropic first, then OpenAI, then Gemini.
    """
    name = repo_data.get("name", "Unknown")
    description = repo_data.get("description", "")
    topics = repo_data.get("topics", [])
    
    prompt = f"""
You are an expert GitHub repository analyst and software engineer.
Analyze the following repository idea for its potential popularity (virality, usefulness, and community interest).

Repository Name: {name}
Description: {description}
Topics: {', '.join(topics) if topics else 'None'}

Provide a score between 0.5 and 3.0, where 1.0 means average potential, 3.0 means extremely high viral potential (like a new trending AI tool), and 0.5 means very niche or low potential.
Also provide a short explanation (2-3 sentences) of why you gave this score.

Format your response EXACTLY like this (no markdown or extra text):
SCORE: [your score]
EXPLANATION: [your explanation]
"""

    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")
    gemini_key = os.environ.get("GEMINI_API_KEY")
    
    # 1. Try Anthropic
    if HAS_ANTHROPIC and anthropic_key:
        try:
            client = Anthropic(api_key=anthropic_key)
            response = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=200,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return _parse_ai_response(response.content[0].text)
        except Exception as e:
            print(f"Anthropic error: {e}")

    # 2. Try OpenAI
    if HAS_OPENAI and openai_key:
        try:
            client = OpenAI(api_key=openai_key)
            response = client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200
            )
            return _parse_ai_response(response.choices[0].message.content)
        except Exception as e:
            print(f"OpenAI error: {e}")

    # 3. Try Gemini
    if HAS_GEMINI and gemini_key:
        try:
            client = genai.Client(api_key=gemini_key)
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
            )
            return _parse_ai_response(response.text.strip())
        except Exception as e:
            print(f"Gemini error: {e}")

    # 4. Fallback (Mock) if no APIs available
    mock_score = round(random.uniform(0.8, 1.5), 2)
    return {
        "multiplier": mock_score,
        "explanation": "This is a simulated AI analysis because no API keys (Anthropic, OpenAI, Gemini) were found. The concept seems reasonable and could attract some niche interest.",
        "ai_used": False
    }
