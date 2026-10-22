"""Phase 1B: IBM modern causal-LM chatbot (SmolLM2 + chat templates).

We'll start this after the basic terminal chatbot works.
"""

# 1. Import the tools IBM specifies.
model_name = "HuggingFaceTB/SmolLM2-360M-Instruct"
from transformers import AutoModelForCausalLM, AutoTokenizer
# 2. Load the tokenizer and model.
model = AutoModelForCausalLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)
# 3. Manage structured system/user/assistant messages.
messages = []
messages.append({"role": "system", "content": "You are a helpful AI assistant."})
# 4. Apply the model's chat template.
while True:
    input_text = input("you: ")

    if input_text.strip().lower() == "exit":
        print("Goodbye!")
        break

    messages.append({"role": "user", "content": input_text})

    input_ids = tokenizer.apply_chat_template(
        messages,
        tokenize=True, 
        return_tensors = "pt", 
        add_generation_prompt=True
        )

    # 5. Generate, decode, and store replies in a conversation loop.
    outputs = model.generate(input_ids, max_new_tokens=60 )
    only_output_tokens = outputs[0, input_ids.shape[-1]:]
    response = tokenizer.decode(only_output_tokens, skip_special_tokens=True)
    messages.append({"role": "assistant", "content": response})
    print("Assistant: ", response)
    messages = messages[:1] + messages[1:][-6:]
