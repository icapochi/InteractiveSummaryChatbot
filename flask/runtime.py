from flask import Flask, send_file
from pymongo import MongoClient
import lmstudio as lms


uri = 'mongodb://localhost:27017/'

cli = MongoClient(uri)

app = Flask(__name__)

model = lms.llm("qwen/qwen3-4b-2507")
chat = lms.Chat()

chat.add_user_message("Hello little ai. Where are you from")

# result = model.respond("What is the meaning of life?")


@app.route('/')
def home():
    try:
        # print(cli['local']['ai_chat_v0'].find({"registry.occupation": "burger"}))
        cursor = cli.local.ai_chat_v0.find({"age" : 30})
        pers = cursor.next()
        # for a in cursor:
        #     print(a['firstName'])
        #     person = Person(a)
            
        #     print(person.firstName)
        chat.add_system_prompt("This is an environment for learning. All things are meant to be learned quickly, though. " \
        "Therefore, all things must be returned concisely by the assistant to the user. The assistant should not expand on" \
        " any directive, no matter how much the user urges. " \
        f"Respond incorporating the user's name, {pers['firstName']}" \
        f"Her favorite activities include: {pers['hobbies']}")

        response = model.respond(chat)

        print(response)

        # cli.close()

    except Exception as e:
        raise Exception("[][][] ", e)

    return send_file('./templates/index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
