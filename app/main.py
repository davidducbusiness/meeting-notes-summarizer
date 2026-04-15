from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import anthropic
import json
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://davidduchesne.dev"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are an expert meeting analyst. Your job is to extract structured information from meeting transcripts.

Always return valid JSON with exactly this structure:
{
  "summary": "2-3 sentence overview of what the meeting was about and the key outcome",
  "decisions": ["decision 1", "decision 2"],
  "action_items": [
    { "task": "description of task", "owner": "person responsible or 'Unassigned'", "deadline": "deadline if mentioned or 'Not specified'" }
  ],
  "key_topics": ["topic 1", "topic 2", "topic 3"]
}

Be concise and specific. Extract real information — do not invent anything not present in the transcript."""

class TranscriptRequest(BaseModel):
    transcript: str

@app.get("/health")
async def health():
    return {"ok": True}


@app.post("/summarize")
async def summarize(request: TranscriptRequest):
    if not request.transcript.strip():
        raise HTTPException(status_code=400, detail="Transcript cannot be empty.")
    if len(request.transcript) > 50000:
        raise HTTPException(status_code=400, detail="Transcript too long (max 50,000 characters).")

    try:
        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[
                {
                    "role": "user",
                    "content": f"Please summarize this meeting transcript:\n\n{request.transcript}"
                }
            ]
        )
        raw = message.content[0].text.strip()

        # Strip markdown code fences if present
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()

        result = json.loads(raw)
        return result

    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Failed to parse AI response as JSON.")
    except anthropic.APIError as e:
        raise HTTPException(status_code=500, detail=f"API error: {str(e)}")

