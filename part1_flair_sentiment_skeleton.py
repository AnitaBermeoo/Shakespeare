"""
PCL1 & PfL Exercise 6 - Part 1c:
Sentiment Analysis using Flair.

- Reads selected_speakers.json.
- Uses Flair's pre-trained sentiment model to analyze each sentence.
- Stores the results in selected_speakers.json by adding a "sentiment"
  field to each sentence.
- The sentiment field contains:
    - label (str): "POSITIVE" or "NEGATIVE"
    - score (float): confidence score between 0 and 1

Author 1 & Matriculation Number: Sophia Meledjiev
Author 2 & Matriculation Number: Ana Maria Bermeo Ortiz
"""

#We had to run the flair module with Python 3.11 due to issues with the Torch module and python 3.13

import json
from flair.models import TextClassifier
from flair.data import Sentence

MIN_SENTENCES = 50  # required minimum sentiment rich sentences per speaker


def load_sentences(file1):
    '''
    This function loads the file selected_speakers_Play_name.json and stores it in a python array
    with the following format:
    [
        {'SPEAKER1': Sentence1},
        {'SPEAKER1': Sentence2},
        ....
        {'SPEAKER2': Sentence1},
        {'SPEAKER2': Sentence2}
        .....
    ]
    
    If the function fails to load the data due to an json.JSONDecodeError, it will 
    print the following error message: 'Error: Failed to decode JSON from the file.
    
    Parameters: the name of the play
    '''
    global data
    try:
        with open(f'selected_speakers_{file1}.json.', 'r') as file: #replace first arg with desired .JSON name file
            data = json.load(file)
            print('File data =', data)
            return data
    except json.JSONDecodeError:
        print('Error: Failed to decode JSON from the file.')
    

def save_json(file1) -> str:
    '''
    This saves the result of has_enough_sentences() into a .json file
    
    Parameters: the name of the play
    Output: selected_speakers_{play_name}.json
    '''
    output_filename = f'selected_speakers_{play_name}.json'
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(has_enough_sentences(), f, ensure_ascii=False, indent=2)
    return output_filename


def analyze_sentiments(sentences: list[dict]) -> list[dict]:
    """
    Analyze sentiments of the given sentences using Flair.

    Args:
        sentences (list of dict): List of sentence dictionaries.

    Returns:
        list of dict: List of sentences with added sentiment data.
    """
    global sentiment_sentences
    # Load Flair's pre-trained sentiment classifier
    print("Loading Flair sentiment model...")
    classifier = TextClassifier.load("sentiment")

    sentiment_sentences = []
    #Fix sentences list so that there is a key 'text' in each dictionary
    sentences_copy = [] #initiate an empty list
    for d in sentences: #iterate through dictionaries in sentences
        dummy_dict = {} #create an empty dictioanry
        for k,v in d.items(): #for each key, valye in each dictionary
            dummy_dict['speaker'] = k #create the key speaker and append the k of the old dict
            dummy_dict['text'] = v #create a key 'text' and append the value of the old dict
        sentences_copy.append(dummy_dict) #append the dummy dict with the keys 'speaker' and 'text' to the new list

    # Analyze each sentence
    for sentence_dict in sentences_copy:
        text = sentence_dict["text"]

        # Create a Flair sentence object and predict sentiment
        flair_sentence = Sentence(text)
        classifier.predict(flair_sentence)

        # Get the sentiment label (POSITIVE or NEGATIVE) and confidence score
        sentiment_label = flair_sentence.labels[0]

        sentence_dict["sentiment"] = {
            "label": sentiment_label.value,
            "score": sentiment_label.score,
        }
        sentiment_sentences.append(sentence_dict)

    return sentiment_sentences


# Check if there are enough high-confidence sentences, you need 50 per speaker
def has_enough_sentences() -> tuple[list, list]: #high confidence score >=0.9
    '''
    This function checks that the confidence score of each sentence is the acceptable amount
    and that there are at least 50 sentences with the acceptable amount of confidence score.
    
    Parameters: None
    Output: one list with two lists inside, one for each character that we filtered out in the speaker_selector and 
    sentence_extractor. The length of each list is 50 dictionaries (50 sentences).
    
    Example of output: [
  [
    {
      "speaker": "SPEAKER1",
      "text": "'Tis better as it is.",
      "sentiment": {
        "label": "POSITIVE",
        "score": 0.9957243204116821
      }
    },
    ]
    .....
    [
    {
      "speaker": "SPEAKER2",
      "text": "'Sblood, but you will not hear me: If ever I did dream of such a matter, Abhor me.",
      "sentiment": {
        "label": "NEGATIVE",
        "score": 0.9989585876464844
      }
    },
        ]
    ]
    '''
    char1 = []
    char2 = []
    for item in sentiment_sentences:
        score_num = item['sentiment']['score']
        if score_num >= 0.9:
            if item.get("speaker") == "OTHELLO": #Placeholder for one of the speakers
                char1.append(item)
            else:
                char2.append(item) # we can use just "else" since we filtered the characters and only have two now
    return char1[0:51], char2[0:51] # returns first 50 sentences where the score is >= 0.9


def main(play_name) -> None:
    '''
    This function runs all the above functions in order
  
    Parameters: the name of the play (str)
    Output: the length of the sentences and the JSON file containing 
    the list of dictionaries with the senteces
    '''
    load_sentences('othello')
    analyze_sentiments(data)
    has_enough_sentences()
    save_json('othello')
    

if __name__ == "__main__":
    play_name = "othello" # Replace with the actual play name
    
    print(f"Starting sentiment analysis for {play_name}...")
    print(f"Minimum required sentences: {MIN_SENTENCES}\n")
    
    main(play_name)
    
    print("Sentiment analysis complete!")
    print(f"selected_speakers_{play_name}.json has been updated with sentiment data.")