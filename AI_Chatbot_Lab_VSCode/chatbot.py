"""Phase 1A: IBM terminal chatbot (BlenderBot / sequence-to-sequence).

Build this together with your tutor, in the order given in Lab 5.
"""

# 1. Import the two Hugging Face classes.
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM 
# 2. Set the BlenderBot model identifier.
model_name = "facebook/blenderbot-400M-distill"
# 3. Load the model and tokenizer once.

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


conversation_history = []
  # 4. Add a loop that allows multiple conversation turns and exits on "exit".
while True:
    # 5. Implement one conversation turn (history -> prompt -> tokens -> output).

    input_text = input("Type your message here: ")
    if input_text.strip().lower() == "exit":
        print("Goodbye!")
        break
    history_string = "\n".join(conversation_history[-6:])
    prompt = f"{history_string} \nUser: {input_text} \nBot: "

    encoded_input = tokenizer(
        prompt,                       
        truncation=True,
        max_length=512,
        return_tensors="pt"
        )

    outputs = model.generate(**encoded_input, max_new_tokens=60)
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print(f"Bot: {response}\n")
    conversation_history.append(f"User: {input_text}")
    conversation_history.append(f"Bot: {response}")
    conversation_history = conversation_history[-6:]

  