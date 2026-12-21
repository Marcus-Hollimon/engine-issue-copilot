from typing import Literal
from pydantic import BaseModel
from ollama import chat

# THe Blueprint (Pydantic model)
# This tells Python AND the LLM the exact shape of the JSON we want back.

class IssueTag(BaseModel):
	category: Literal ["thermal", "mechanical", "supply_chain", "test", "other"]
	priority:Literal["low","medium","high","critical"]
	one_line_summary:str
issues=["The supply chain for this most recent air-craft is having some issues",
"The mechanical parts of this plane, aren't up to par with tolerances yet",
"The thermal tolerances of the jet engine must be checked by the engineers ASAP",
"The validation/testing team has substantial work left to do.",
"The office is having an HVAC issue that is causing a variety of issues"] 
for issue in issues:
	response= chat(
		model="gemma4:e2b",
		messages=[
			{"role": "system","content": "Classify the issues using the JSON schema."},
			{"role": "user", "content": issue},
		],
		format=IssueTag.model_json_schema(),
		options={"temperature":0}, #0 = most predictable, least "creative"
	)
	raw_text= response.message.content
	parsed=IssueTag.model_validate_json(raw_text)
	print(parsed.model_dump_json(indent=2))
