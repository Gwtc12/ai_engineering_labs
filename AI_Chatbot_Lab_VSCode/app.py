"""Phase 2: IBM Flask backend and browser integration.

We'll build this after Phase 1 and move it beside the IBM-provided
static/ and templates/ files when we reach that step in Lab 4.
"""

model_name = "facebook/blenderbot-400M-distill"
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from flask import Flask, request, jsonify, render_template

model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

# We'll code the Flask routes together, starting with a Hello World server.

app = Flask(__name__)

@app.route("/")
def return_text(): 
    return render_template("index.html")
   

@app.route("/chatbot", methods = ["POST"])
def chat_bot():

    data = request.get_json()
    client_prompt = data["prompt"]

    encoded_input = tokenizer(
        client_prompt,                       
        truncation=True,
        max_length=512,
        return_tensors="pt"
        )

    outputs = model.generate(**encoded_input, max_new_tokens=60)
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return jsonify({"response": response})


if __name__ == "__main__":
    app.run()