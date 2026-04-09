import ollama 
import json

def get_json(user_input):
    client = ollama.Client()


    prompt = f"""
    Convert this user text to structured json list of actions
    user_text = "{user_input}"
    """

    response = ollama.generate(
        model="manga",
        prompt=prompt,
        options={
            "temperature": 0,
            "format": "json",
            "num_predict": 80,
            "top_p": 0.9,
            "repeat_penalty": 1.1
        }
    )

    raw_op = response["response"]
    try:
        actions = json.loads(raw_op)
    except json.JSONDecodeError:
        raise ValueError("Model didn't return only json")
    
    return actions   
