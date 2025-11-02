import asyncio
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage

# --- CONFIG ---
NUM_SAMPLES = 10
BATCH_SIZE = 2
OUTPUT_DIR = "copybooks"

# Ensure output folder exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- GEMINI MODEL SETUP ---
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

# --- FEW-SHOT EXAMPLE COPYBOOK 
FEW_SHOT_EXAMPLE = """\
   01 EMASSTRT.
  * Notify CICS System Start Event
     02 CMASNAME       PIC X(0008).
  * CMAS Name
     02 PLEXNAME       PIC X(0008).
  * CICSPlex Name
     02 CSYSNAME       PIC X(0008).
  * CICS System Name
     02 MON-SPEC       PIC X(0008).
  * Monitor Spec Name
     02 RTA-SPEC       PIC X(0008).
  * Real Time Analysis Spec Name
     02 WLM-SPEC       PIC X(0008).
  * Work Load Manager Spec Name
     02 STATUS-R       PIC X(0001).
  * Status                              -- RESERVED WORD --
       88 LOCAL        VALUE X'80'.
  * Local MAS
       88 REMOTE       VALUE X'40'.
  * Remote MAS
     02 DYNROUTE       PIC X(0001).
  * Dynamic Routing Mode
       88 ACTIVE       VALUE X'01'.
  * Routing ACTIVE
       88 SUSPEND      VALUE X'02'.
  * Routing SUSPENDED
     02 DYNTYPE        PIC X(0003).
  * Dynamic Routing Type
       88 WLMTOR       VALUE 'TOR'.
  * Routing TOR
       88 WLMAOR       VALUE 'AOR'.
  * Routing AOR
     02 DESC           PIC X(0030).
  * Description
     02 CSYSAPPL       PIC X(0008).
  * CICS System VTAM APPLID
     02 EYU-RSV0015    PIC X(0005).
"""

# --- PROMPT TEMPLATE ---
template = PromptTemplate(
    input_variables=["sample_id", "example"],
    template="""
You are an expert COBOL copybook generator for mainframe systems.

Given the following reference copybook:
{example}

Generate a **new, realistic COBOL copybook** similar in structure and comments.
Follow these rules:
- Keep indentation, formatting, and commenting style consistent with the example.
- Change the top-level record name (e.g., EMASSTRT) to something unique like COPYBOOK-{sample_id}.
- Use different but meaningful field names and comments.
- Preserve the general COBOL data layout and syntax (e.g., PIC clauses, 88-level conditions).
- Output only the COBOL copybook (no explanations, markdown, or quotes).

Output:
"""
)

# --- ASYNC BATCH GENERATOR ---
async def generate_batch(start, end):
    tasks = []
    for i in range(start, end):
        msg = HumanMessage(content=template.format(sample_id=i, example=FEW_SHOT_EXAMPLE))
        tasks.append(model.ainvoke([msg]))
    responses = await asyncio.gather(*tasks)
    return [resp.content for resp in responses]

async def main():
    for i in range(0, NUM_SAMPLES, BATCH_SIZE):
        print(f"🚀 Generating batch {i}–{i+BATCH_SIZE}...")
        batch = await generate_batch(i, min(i+BATCH_SIZE, NUM_SAMPLES))
        for idx, content in enumerate(batch, start=i):
            filename = os.path.join(OUTPUT_DIR, f"COPYBOOK-{idx:04}.cpy")
            with open(filename, "w") as f:
                f.write(content.strip() + "\n")
        print(f"✅ Saved {len(batch)} files in {OUTPUT_DIR}")

    print(f"🎯 Done! Generated {NUM_SAMPLES} COBOL copybooks.")

if __name__ == "__main__":
    asyncio.run(main())
