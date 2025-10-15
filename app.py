import time

def process_text(text):
    """Simple echo function for testing RunPod."""
    return {
        "input_text": text,
        "response": f"RunPod is working! You said: {text}",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
