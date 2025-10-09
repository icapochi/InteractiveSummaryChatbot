from flask import Flask, send_file
from pymongo import MongoClient
import lmstudio as lms
from dotenv import load_dotenv
from os import getenv


uri = 'mongodb://localhost:27017/'

#OpenRouter API Details


lms.configure_default_client(getenv("openRouterAPILink"))


cli = MongoClient(uri)

app = Flask(__name__)

model = lms.llm("qwen/qwen3-4b-2507")
chat = lms.Chat()

chat.add_user_message("Hello little ai. Where are you from")

# result = model.respond("What is the meaning of life?")
try:
    # print(cli['local']['ai_chat_v0'].find({"registry.occupation": "burger"}))
    cursor = cli.local.ai_chat_v0.find({"age" : 30})
    pers = cursor.next()
    # for a in cursor:
    #     print(a['firstName'])
    #     person = Person(a)
        
    #     print(person.firstName)
    
    chat.add_system_prompt("This is an environment for learning." \
    "All things must be returned concisely by the assistant to the user." \
    f"Respond incorporating the user's name, {pers['firstName']}" \
    f"Her favorite activities include: {pers['hobbies']}")
    # response = model.respond(chat)

    # print(response)

    # cli.close()

except Exception as e:
    raise Exception("[][][] ", e)

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route('/')
def home():
    return send_file('./templates/index.html')

@app.route('/connect/<port>')
def connect_port(port):
    response = model.respond(chat)
    print(response)
    return f"AI response for port: {port} - {response}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
