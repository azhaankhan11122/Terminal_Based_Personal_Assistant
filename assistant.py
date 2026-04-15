import os
import subprocess
from groq import Groq
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm

# Initialize Console and Client
console = Console()
client = Groq(api_key="YOUR_GROQ_API_KEY")


SYSTEM_PROMPT = """
You are a Terminal Assistant. Convert the user's natural language request into a valid macOS/Linux terminal command.
Return ONLY a JSON object with the keys:
'command': The bash command to execute.
'explanation': A brief 1-sentence explanation of what it does.
Do not include markdown code blocks.
"""

def get_ai_command(user_input):
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ],
        model="llama3-8b-8192", # Lightweight and fast
        response_format={"type": "json_object"}
    )
    return eval(chat_completion.choices[0].message.content)

def main():
    console.print("[bold cyan]Personal AI Terminal Assistant[/bold cyan] (Type 'exit' to quit)")
    
    while True:
        query = console.input("\n[bold green]What do you want to do?[/bold green] > ")
        
        if query.lower() in ['exit', 'quit']:
            break

        try:
            with console.status("[bold yellow]Thinking..."):
                response = get_ai_command(query)
            
            cmd = response['command']
            explanation = response['explanation']

            console.print(Panel(f"[yellow]Command:[/yellow] {cmd}\n[blue]Info:[/blue] {explanation}", title="AI Suggestion"))

            # Safety check before executing
            if Confirm.ask(f"Execute this command?"):
                os.system(cmd)
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}")

if __name__ == "__main__":
    main()