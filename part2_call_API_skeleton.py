"""
PCL1 & PfL Exercise 6 - Part 2a:
Calling an API for Emotion Analysis

- Writing a prompt for Emotion Analysis.
- Calling the OpenAI API to analyze 50 sentences per speaker for emotions.
- Using a Command Line Interface (CLI) to specify input/output files.
- Store the final results in an Excel file.

Author 1 & Matriculation Number: Sophia Meledjiev
Author 2 & Matriculation Number: Ana Maria Bermeo Ortiz
"""

import json
from openai import OpenAI
from openpyxl import Workbook
import os
import sys
import random
from dotenv import load_dotenv #importing the api key from the terminal library (this hard code terminal solution was suggested from ChatGPT after the normal implentation in the Binder was not working)
load_dotenv()

# Prompt for emotion analysis
# This has to be expanded as needed to fit your specific requirements
# This is best tried with one or two sample sentences first
# Before using it for the full analysis
SYSTEM_MESSAGE = """
You are a linguist analyzing sentences for their sentiment (polarity) and emotion (anger, 
anticipation, disgust, fear, joy, sadness, surprise, trust).
Analyze the given sentence for its main emotion "main_emotion" and sentiment "sentiment".
Focus on the implied meaning of the entire sentence as much as possible, not only on single words.

Output only your analysis in form of a JSON object

# Output Format and Example Output (JSON)
{
  "main_emotion": "joy",
  "sentiment_chatgpt": "positive"
}

Reminders for the analysis:
- main_emotion should be one of: 
anger, anticipation, disgust, fear, joy, sadness, surprise, trust
- sentiment should be one of: 
positive, negative, neutral
"""


# Load high sentiment sentences from a JSON file
def get_sentences(input_json_file):
    '''
    This function opens the Json file and returns a list of dicts that have a confidence score
    equal or grated than 0.9. This List of dictionaries is assigned the variable "cleaned"
    
    parameter: Json file 
    '''
    try:
        with open(input_json_file, 'r') as file: #replace first arg with desired .JSON name file
            content = json.load(file)
    except json.JSONDecodeError: #if the file that is passed into the fuction has a JSON decode error
        print('Error: Failed to decode JSON from the file.')#print this message 
        sys.exit(1) #stop excecution
        
    cleaned = [] #new list for putting the sentences with correct confidence score
    
    for dictionary in content: #iterating over list
        if dictionary['sentiment']['score'] >= 0.9: #checking confidence score for all sentences
            cleaned.append(dictionary) #append the dictornary that complies with the condition to the list
    return cleaned #return cleaned 
        
    
# Analyze a sentence for emotions using OpenAI API
def analyze_sentence_emotions(text, speaker, client):
    '''
    This function uses an prompt and sends it to the OpenAI model to get
    
    Parameters
    text: This is the sentence inside the dicts
    speaker: this is who said the text in the play
    client: OpenAI client object, uses the API key to access the model and prompt it
    '''
    try:
        # Call OpenAI API to analyze the text
        response = client.chat.completions.create( #request a chat completition
            model="gpt-4o-mini", #type of model (this part was not modeified)
            messages=[
                {"role": "system", "content": SYSTEM_MESSAGE}, #rules and behaviour for the model, using the promp of system message
                {"role": "user", "content": f"Speaker: {speaker}. Sentence: {text}"}, #the input the model is supposed to analyze
            ],
            response_format={'type': 'json_object'}, #tells the model to return a valid Json format
            temperature=1,  # Controls randomness (0=deterministic, 2=very random)
            max_completion_tokens=2048,  # Maximum length of response
        )

        # Extract and parse the JSON response
        content = response.choices[0].message.content #extract the reponse from the model
        return json.loads(content) #parsing Json content into a python a python object
    #if the code above does not run:
    except json.JSONDecodeError as e: #if the model does not return a valid Json:
        print(f"Error: Could not parse JSON response: {e}")
        return None #return None if an incorrect Json is returned from the prompting
    except Exception as e: #catch any other error (we got a prompt error at the begining)
        print(f"Error analyzing sentence: {e}")
        return None #return None if any other Exception is catched
    

# Save data to an Excel file
def save_to_excel(data, output_excel_file):
    '''
    Take a list of dictionaries and turn it into an excel file
    
    data: List of dictionaries 
    output_excel_file: the name of your excel file (must be 'name.xlsx')
    ''' 
    wb = Workbook() #create the excel workbook
    ws = wb.active #create defual excel worksheet
    ws.title = 'Data' #name the sheet 
    
    ws.append(list(data[0].keys())) #makes the keys of a the dictionary the head of the rows 
    
    for item in data: #rows
        ws.append(item.get(k, '') for k in data[0].keys()) #append to each cell the corresponding values to the keys(now headers)
        
    wb.save(output_excel_file) #save the excel file with the name provided


# Group sentences by speaker
def group_sentences_by_speaker(sentences):
    '''
    This creates a dictionary with the data that corresponds to each speaker separated by speaker keys
    
    this is what the grouped output should look like:
    
    {
        "Speaker 1": {
            "act": 1,
            "scene": 2,
            "speaker": "Speaker_name",
            "sentence_id": n,
            "text": sentence,
            "sentiment": {
                "label": flair polarity,
                "score": n >= 0.9
            }
        },
        ....
    }
    
    Parameters:
    sentences: a list of dictionaries that is returned from the function:
    get_sentences(input_json_file)
    '''
    grouped = {} #empty dictioanry to append speakers and sentences
    for d in sentences: #loop over the dictionaries 
        speaker = str(d.get('speaker', '')).strip() #for every dictionary get the speaker key, strip it from white space
        if speaker: #if the speaker name is not empty
            if speaker not in grouped: #is the spekaer is not yet in grouped
                grouped[speaker] = [] #create a key and initiate an empty list
                grouped[speaker].append(d) #append the sentence to the newly created key
            else:
                grouped[speaker].append(d) #if the sepaker is already there, append the sentence
    return grouped #return the dictionary with speaker and sentences


# Randomly 50 sample sentences per speaker for analysis
def sample_sentences(grouped, seed=42):
    '''
    This function is meant to randomly sample 50 sentences per speaker from the play.
    
    Parameters:
    grouped: thsi is the result of group_sentences_by_speaker(sentences)
    seed (optional): it is for default 42, this is to keep the randomness reproducable
    '''
    random.seed(seed) #sets the random seed so that the outcome is the same if you run the code multiple times
    sampled = {} #create empty dict so that we can append sentences to it as they are randomized 
    
    for speaker, items in grouped.items(): #iterate over the grouped dictionary
        if len(items) <= 50: #if the speaker has 50 or fewer sentences take them all.
            sampled[speaker] = items #append the dictionaries inside grouped to the sampled dictionary for the speaker 
        else:
            sampled[speaker] = random.sample(items, 50) #if the sentences are more than 50 randomly pick 50 sentences and append them to sampled dict
    return sampled #return the random sampled sictionary


# Create a result row for Excel output
def create_result_row(item, analysis): #item = original dict and analysis is dict from API
    '''
    This function takes the sentence list of dictionaries and the resulsts from the analysis from the OpenAI 
    API and crested a flattened dictionary. At the moment the dictionaries of sentences contains a nested dictionary
    inside and the result from the sentiment analysis is appended to the output dictionary.
    
    example output (if the OpenAI analysis worked):
    {
    "act": 1,
    "scene": 2,
    "speaker": "BRUTUS",
    "sentence_id": 97,
    "text": "A soothsayer bids you beware the ides of March.",
    "sentiment_label": "NEGATIVE",
    "sentiment_score": 0.9577881097793579,
    "main_emotion": "fear",
    "sentiment": "negative",
    "error": ""
    }
    
    Parameters:
    item: list of dictionaries obtained from get_sentences(input_json_file)
    analysis: the return from the OpenAI API, with 'main_emotion' and 'sentiment'
    '''
    sent = item.get('sentiment') #get the information from the 'sentiment' key in the original dictionary
    
    row = { #build the rows into a flatenned dictuonary:
        'act': item.get('act', ''),
        'scene': item.get('scene', ''),
        'speaker': item.get('speaker', ''),
        'sentence_id': item.get('sentence_id', ''),
        'text': item.get('text', ''),
        'sentiment_label': str(sent.get('label', '')),
        'sentiment_score': sent.get('score', '')
        
    }
    
    if analysis is None: #if the analysis from the OpenAI API failed and returned None:
        row['main_emotion'] = ''
        row['sentiment'] = ''
        row['error'] = 'analysis failed :(' #this means the analysis failed 
    else: #if the result from OpenAI API worked:
        row['main_emotion'] = analysis.get('main_emotion', '')  #append the key 'main_emotion' to dict row and get the value from the key 'main_emotion' in the dictionary content (it is NOT supposed to be empty)
        row['sentiment'] = analysis.get('sentiment', '') #append the key 'sentiment' to the dictionary row
        row['error'] = '' #should be empty! 
    return row #return the flattened dictionary to parse it into the excel file
        

# Print analysis result to console
def print_analysis_result(row):
    '''
    This fucntion prints the reuslts of the create_result_row(item, analysis) into the console.
    
    row: flattened dictionary, result of: create_result_row(item, analysis)
    '''
    print(
        f"Speaker: {row['speaker']}   |   "
        f"Emotion: {row['main_emotion']}   |   "
        f"Sentiment: {row['sentiment']}\n"
        f"Sentence: {row['text']}\n"
    )


# Process a single play file for emotion analysis
def process_play_emotions(input_json_file, output_excel_file):
    '''
    This process the play emotions, grouped them by speaker and samples randomly 50sentences per speaker.
    Then, this sends each sentences to the OpenAI API for emotion and polarity analysis. After this, 
    it builds the results from this analysis and the original data of these sentences, prints the reusult 
    and creates an excel file from this final dataframe
    
    Parameters:
    input_json_file: place the name of the Jsonfile that has the information of the speakers and meta data from the play
    output_excel_file: Place the name of the output file in the cormat: 'name.xlsx'
    '''
    
    #path to key
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) #had to hardcode the key into powershell with this command: setx OPENAI_API_KEY "text api key", then close everything and make two more imports

    #load cleaned sentences
    sentences = get_sentences(input_json_file) #get the sentences from the Json play file
    
    #group by speaker
    grouped = group_sentences_by_speaker(sentences) #group the data by speaker 
    
    #sample per speaker
    sampled = sample_sentences(grouped) #take 50 random sentences per speaker 
    
    results = [] #create an empty list to append the semtiment row results
    
    ##This is a function to sample randomly 50 sentences, it is commented out, to sample random sentences uncomment and comment next for loop
    # for speaker, items in sampled.items(): #iterate over the sampleddictionary
    #     for item in items: #for each speaker's sample sentences
    #         analysis = analyze_sentence_emotions(item['text'], speaker, client) #analize the sentence with OpenAI API
    #         res = create_result_row(item, analysis) #create the dictionary into flattened rows and assign the variable res
    #         print_analysis_result(res) #print the flatenned dictionary
    #         results.append(res) #apend res to result 
    # save_to_excel(results, output_excel_file) #save flattened list of dictionaries to an excel file
    
    for speaker, items in grouped.items(): #iterate over the sampleddictionary
        for item in items: #for each speaker's sample sentences
            analysis = analyze_sentence_emotions(item['text'], speaker, client) #analize the sentence with OpenAI API
            res = create_result_row(item, analysis) #create the dictionary into flattened rows and assign the variable res
            print_analysis_result(res) #print the flatenned dictionary
            results.append(res) #apend res to result 
    save_to_excel(results, output_excel_file) #save flattened list of dictionaries to an excel file
    


# Setup CLI and validate arguments
def system_setup():
    '''
    This is for not hardcoding file names :)
    
    Inside python, sys.argv becomes 
    sys.argv == [
    "part2_call_API.py",  # index 0
    "name_of_jason_file.json",          # index 1 
    "name_of_excel_file.xlsx"        # index 2
    ]
    
    '''
    # Check if correct number of arguments provided
    if len(sys.argv) != 3: #only 3 because we hardcoded the max sentences (only 50)
        print("Error: Missing required arguments\n")
        print(
            "Usage: python part2_call_API.py <input_json_file> "
            "<output_excel_file>"
        )
        print("Example:")
        print(
            "  python part2_call_API.py "
            "sample_data/updated/updated_selected_speakers_hamlet.json "
            "emotion_analysis_hamlet.xlsx 20"
        )
        sys.exit(1)

    # continue your logic here
    input_json_file = sys.argv[1] #Takes first argument after script name, assigns it to a variable (This is the input JSON filename)
    output_excel_file = sys.argv[2] #Takes second argument after script name, assigns it to a variable (This is the output Excel filename)
    return input_json_file, output_excel_file #returns them as a tuple
        

if __name__ == "__main__":
    print("Starting Emotion Analysis...\n")

    input_json_file, output_excel_file = system_setup()
    process_play_emotions(input_json_file, output_excel_file)

    print("\nEmotion Analysis Completed.")

#bash call: python part2_call_API_skeleton.py '.\updated_selected_speakers_j_caesar (2).json' sentiment_analysis_j_cesar.xlsx
#bash call (for getting sample output): python part2_call_API_skeleton.py '.\updated_selected_speakers_j_caesar (2).json' sentiment_analysis_j_cesar_sampled.xlsx