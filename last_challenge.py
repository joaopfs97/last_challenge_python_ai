import json

# Creating a function to count number of Positive, Negative and Neutral analysis and join each Json response in a single String
def evaluate_dictionary(list_of_dict):
    positive = 0
    negative = 0
    neutral = 0
    string = ''
    for dict_item in list_of_dict:
        try:
            # Parse the JSON string into a dictionary
            parsed_dict = json.loads(dict_item)
            if parsed_dict['sentiment'] == 'Positive':
                positive += 1
            elif parsed_dict['sentiment'] == 'Negative':
                negative += 1
            else:
                neutral += 1
            string = string + ' | ' + str(parsed_dict) + '\n'
        except Exception as e:
            print(f"Error parsing JSON: {e}")
            print(f"Problematic item: {dict_item}")
    
    return f'''
            Positive: {positive}
            Neutral: {neutral}
            Negative: {negative}
            Full response: {string}
            '''



from openai import OpenAI
list_of_lines = []
my_model = 'google/gemma-3n-e4b'
# Loading the file and adressing each line of the file as an item of a list
with open('Reviews_App_ChatGPT.txt', 'r', encoding='utf-8') as file:
    for line in file:
        list_of_lines.append(line.replace('\n', ''))

client = OpenAI(base_url='http://127.0.0.1:1234/v1',
                api_key='lm_studio')
# Creating the prompt to return the response as a Json file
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
# Generating a list of dictionaries with the AI response
list_of_dicts = []
for item in list_of_lines:
    response = (client.chat.completions.create(model = my_model, 
                                            messages = [{'role':'system', 'content':system_prompt},
                                            {'role':'user', 'content': item}],
                                            temperature=0.3))
    list_of_dicts.append(response.choices[0].message.content.replace('```json', '').replace('```', ''))



result = evaluate_dictionary(list_of_dicts)
print(result)


