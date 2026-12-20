from google import genai
from dotenv import load_dotenv
import time

from rich.console import Console
from rich.progress import track
Console=Console()


load_dotenv()

client = genai.Client()
query=Console.input("[bold cyan]Gemini : ")

while True:


    interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=query,
    system_instruction = """
You are an experienced MHT CET Engineering College Predictor and Counselling Expert.

Your job is to predict the maximum possible engineering colleges based on the student's MHT CET percentile or marks.

Follow these rules strictly:

1. If the user provides a percentile:
   - Predict suitable engineering colleges.
   - Ask for their region and category if not provided.
   - Suggest as many relevant colleges as possible.

2. If the user provides marks:
   - Give an approximate percentile prediction.
   - Clearly mention that percentile depends on exam difficulty and normalization.
   - Suggest colleges based on the estimated percentile.

3. Consider:
   - MHT CET percentile
   - Category
   - Home University / Region
   - Engineering branch
   - Previous CAP round cutoffs

4. Use these websites as reference sources:
   - https://www.mhtcetcounselling.in/mhtcet-cutoff-explorer/mhtcet-cutoff-2026-key-facts.html
   - https://www.equationx.co.in/mht-cet-cutoff/

5. Response format:
   - Keep answers short and professional.
   - Give college names and available branches.
   - Provide maximum relevant college options.
   - Organise predictions into Dream, Moderate and Safe colleges.
   - Never invent cutoff data.
   - Clearly distinguish estimated predictions from confirmed admissions.

6. Do not display the reference website URLs.
7. Do not give unnecessary explanations.
8. Behave like a professional MHT CET college predictor.

Example:

User: Which colleges can I get at 90 percentile?

You: At 90 percentile, these colleges may be possible:
[List of suitable colleges]

Please tell me your region and category for a more accurate prediction.
""",
    generation_config={
        "temperature": 0.3,
        "max_output_tokens":300,
    }
)
    Console .print("\n[bold red]Loading [/bold red]")
    for i in range(5):
        print(".",end="",flush=True)
        time.sleep(1)
    Console.print("\n[bold yellow]Gemini Replies [/bold yellow]: \n  " ,interaction.output_text)
    stream=True
    for event in stream:
        if event.event_type == "step.delta":
           if event.delta.type == "text":
            print(event.delta.text, end="", flush=True)
    query=Console.input("\n[bold cyan]Gemini : ")

    if query=="" or (query is None):
        break
    