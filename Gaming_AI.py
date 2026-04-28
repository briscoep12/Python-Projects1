import requests
import ollama

api_key ="e76e760b55fb4cb29e824aed20672a14"

def get_game_data(query):
    url =f"https://gamebrain.co{api_key}&q={query}"
    response = requests.get(url)
    return response.json()

#running the bot
if __name__ == "__main__":

    while True:
        user_talk = input("You: ")
        if user_talk.lower() in ["quit", "exit", "bye"]:
            break

        responses = get_game_data(user_talk)
        print("Chatbot: ")