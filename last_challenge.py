list_of_lines = []
with open('Reviews_App_ChatGPT.txt', 'r', encoding='utf-8') as file:
    for line in file:
        list_of_lines.append(line.replace('\n', ''))

from openai import OpenAI

client = OpenAI(base_url='http://127.0.0.1:1234/v1',
                api_key='lm_studio')

system_prompt = '''You are a helpful assistant that is specialized in analyzing text and categorize sentiment of a given text. 
                    You will receive message where each piece of information is separated by "$".
                    The first information of the message is the id of the review, the second information is the username, 
                    and the third information is the review of the user in his own language.
                    With this in mind you need to:
                    First - you need to extract each piece of information in the given text, the review id, the username and the review text. 
                    Remember the text always start with the id, that is a numerical value, a "$", the user name, another "$", and the review text.
                    Second - You need to translate the review to english (if its in a different language), and translate it
                    to Portuguese (Brazil)
                    Third - You need to analyze the sentiment of the review, and categorize the sentiment as Positive, Neutral or Negative.
                    Fourth - You need to return a JSON with the following information: id, username, review in english, review in portuguese, sentiment.
                    Here is an example of a message that you'll receive and your response:
                    The message: "27042703$Ibrahim Ghani$Middling experience. The web version feels nicer. This app feels... Obese."
                    Your response:
                        {
                            "id": "27042703",
                            "username": "Ibrahim Ghani",
                            "review_en": "Middling experience. The web version feels nicer. This app feels... Obese.",
                            "review_pt": "Experiencia media. A versão web é melhor. Este app parece... obeso.",
                            "sentiment": "Negative"
                        }
                    Your answer should contain only the JSON file defined at step 4.
                    '''

list_of_dicts = []
for item in list_of_lines:
    response = (client.chat.completions.create(model = 'google/gemma-3-1b', 
                                            messages = [{'role':'system', 'content':system_prompt},
                                            {'role':'user', 'content': item}],
                                            temperature=0.3))
    list_of_dicts.append(response.choices[0].message.content.replace('```json', '').replace('```', ''))

for item in list_of_dicts:
    print(item)