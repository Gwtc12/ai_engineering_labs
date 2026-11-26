from openai import OpenAI
import requests

openai_client = OpenAI()


def speech_to_text(audio_binary):
    base_url = "https://sn-watson-stt.labs.skills.network"
    recognition_path = "/speech-to-text/api/v1/recognize"
    api_url = base_url + recognition_path
    params = {"model": "en-US_Multimedia"}

    response = requests.post(
        url = api_url,
        params= params, 
        data = audio_binary)

    response.raise_for_status()
    result = response.json()
    transcription = result["results"][0]["alternatives"][0]["transcript"]
    return transcription


def openai_process_message(user_message):
    messages = [
    {"role": "system", "content": "You are a helpful personal assistant."},
    {"role": "user", "content": user_message}
]
    openai_response = openai_client.chat.completions.create(
        model="gpt-5-nano"	,
        messages=messages	,
        max_completion_tokens=1000
    )
    response_text = openai_response.choices[0].message.content
    return response_text
    


def text_to_speech(text, voice=""):

    base_url = "https://sn-watson-tts.labs.skills.network"
    synthesis_path = "/text-to-speech/api/v1/synthesize"
    api_url = base_url + synthesis_path + "?output=output_text.wav"

    headers = {
    "Accept": "audio/wav",
    "Content-Type": "application/json"
    }
     
    json_data = {
    "text": text
    }

    if voice != "" and voice != "default":
     api_url = api_url + "&voice=" + voice
    response = requests.post(api_url, headers=headers, json=json_data)
    response.raise_for_status()
    return response.content
  



