from flask import current_app

def improve_text(text, task="improve"):
    key = current_app.config.get("OPENAI_API_KEY")
    if not key or key == "your-openai-api-key-here":
        return ("AI is not configured yet. Add your API key to the .env file. "
                "For now, review your wording manually. Original text: " + text)
    from openai import OpenAI
    client = OpenAI(api_key=key)
    instructions = {
        "summary": "Write a concise, compelling professional resume summary based only on the supplied facts.",
        "experience": "Rewrite this work experience as 3 concise, achievement-focused resume bullet points. Do not invent metrics.",
        "improve": "Improve the clarity, grammar and professional tone of this resume text without adding facts."
    }
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You are an expert resume writer. Never fabricate qualifications, employers, dates, skills or achievements."},
            {"role":"user","content":instructions.get(task,instructions["improve"]) + "\n\n" + text}
        ],
        temperature=0.4
    )
    return response.choices[0].message.content.strip()
