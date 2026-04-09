from executor import execute_actions
from getJson import get_json
from getIp import get_Ip
import ollama
import subprocess
import sys
import os
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

models = ollama.list()
model_names = [m.model.split(":")[0] for m in models["models"]]
if "manga" not in model_names:
    result = subprocess.run([
        "ollama", "create","manga","-f",
        "./Modelfile"
    ],
    capture_output= True,
    text = True,
    )
    if result.returncode != 0:
        print("Model creating failed")
        print(result.stderr)
        sys.exit()
    
input = get_Ip()
print("You said: ", input)
try:
    actions = get_json(input)
except ValueError as e:
    print(e, "\n\n Something went wrong, please try again.")
    sys.exit()
execute_actions(actions)
print(actions)
