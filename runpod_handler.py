import runpod
from app import process_text

def handler(event):
    """RunPod handler — echoes input back."""
    text = event.get("input", {}).get("text", "No input provided")
    return process_text(text)

# Start the RunPod serverless listener
runpod.serverless.start({"handler": handler})
