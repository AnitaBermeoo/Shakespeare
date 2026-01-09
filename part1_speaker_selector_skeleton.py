"""
PCL1 & PfL Exercise 6 - Part 1b:
Speaker Selection.

- Parses one XML play file from the NLTK Shakespeare XML corpus.
- Extracts all spoken lines.
- Stores them in all_sentences.json.

Author 1 & Matriculation Number: Sophia Meledjiev, 23-928-260
Author 2 & Matriculation Number: Ana Maria Bermeo Ortiz, 25-731-985
"""

import json

MIN_SENTENCES = 50  # required minimum number of sentences per speaker


# Load sentences from a JSON file
def load_sentences(file1: str):
    '''
    This function reads a .json file and conversts it into a python array and the closes the file.
    If the function fails to load the data due to an json.JSONDecodeError, it will 
    print the following error message: 'Error: Failed to decode JSON from the file.'
    
    Parameters: name of the play (str)
    Output: array if sucessful / 'Error: Failed to decode JSON from the file.' if unsucssesful.
    
    '''
    try:
        with open(f'sentences_{file1}.json.', 'r') as file: #replace first arg with desired .JSON name file
            data = json.load(file)
            print('File data =', data)
            return data
    except json.JSONDecodeError:
        print('Error: Failed to decode JSON from the file.')
    

# Calculate statistics about speakers, acts, and spoken lines in the play
def compute_statistics(file1: str) -> tuple[dict[str, int], list[str], dict[str, int], int]:
    '''
    This function computes the statistics about the characters in the play
    
    Statistics: 
    
    - speakers_in_play is a list with the speakers in the play
    - acts is a list with the name of the acts 
    - speaker_total is a dictionary with the speakers_name as the key and the value is the 
    total number of sentences 
    - acts_speaker_in is a dictionary with the speaker name as the key and the value is the number 
    of acts the speaker is in.
    - total_num_acts is the number of the total acts in the play
    
    Parameters: the name of the play
    Output: 
    - speakers_in_play is a list with the speakers in the play
    - acts is a list with the name of the acts 
    - speaker_total is a dictionary with the speakers_name as the key and the value is the 
    total number of sentences 
    - acts_speaker_in is a dictionary with the speaker name as the key and the value is the number 
    of acts the speaker is in.
    - total_num_acts is the number of the total acts in the play
    
    '''
    data = load_sentences(file1)
    global speakers_in_play, acts, speaker_total, acts_speaker_in, total_num_acts
    speakers_in_play = [] #list with speakers in the play #works
    acts = [] #list with the acts of the play
    speaker_total = {} #dictionary speaker_name: n | n is total number of sentences #works
    acts_speaker_in = {} #dictionary speaker_name: na | na is the number of acts the speaker is in #works
    for dictionary in data: #get into each dictioanry
        for key, value in dictionary.items():
            if 'act' in dictionary and dictionary['act'] not in acts: #maybe acts and speaker can be also sets so that we do not have to check if x is in acts/speakers list
                acts.append(dictionary['act']) #so that there are no duplicate acts
            if key != 'act' and key != 'scene' and key != 'sentence_number' and key not in speakers_in_play:
                speakers_in_play.append(key) #this is so we dont have duplicates of the speakers in the speaker list
    for speaker in speakers_in_play:
        speaker_total[speaker] = 0
        acts_speaker_in[speaker] = set() #we initize a set because the values of the acts are often repeated between speakers
    for d in data: #d is dictionary in data (final_lst)
        for k, v in d.items(): #for each k, value in dictionaries
            if k in speaker_total: #if the key in data is in the speaker total dict:
                speaker_total[k] += 1 #in speaker total and that key  add 1
    for thingies in data:
        for item, valuwi in thingies.items():
            if item in speakers_in_play:
                acts_speaker_in[item].add(thingies['act']) #adding to the key(item) the title of the act
    for name, actset in acts_speaker_in.items():
        acts_speaker_in[name] = len(actset) #replace the list ['ACT I', 'ACT II', ...] with the lenghth name: 2
    total_num_acts = len(acts) #total number of acts in the play #works
    return acts_speaker_in, acts, speaker_total, total_num_acts #Python automatically makes this a tuple because of the commas, this is why at the type hints at the top we have included tuple at the beginning 


# Find speakers that spoke in all acts
# and have at least MIN_SENTENCES spoken lines
def find_valid_speakers() -> list[str]:
    '''
    This function makes a new array with the speakers that speak in all acts 
    and speak more or equal than the MIN_SENTENCES
    
    Parameters: none
    Output: this returns a list of dictionaries with only the valid speakers 
    '''
    global valid_speakers
    valid_speakers = []
    speaker_in_all_acts = {}
        #from new dict: check if total_num_acts/value of speaker in acts_speaker_in = 1
    for kiwi, valiwi in acts_speaker_in.items():
        if valiwi/total_num_acts == 1:
            speaker_in_all_acts[kiwi] = valiwi
        else:
            continue
    #check and make new dict of speakers that the value in speaker total is >= 50
    for sp, total in speaker_total.items():
        if sp in speaker_in_all_acts.keys():
            if total >= MIN_SENTENCES:
                valid_speakers.append(sp)
            else:
                continue
    return valid_speakers #return keys of the final_dict, these are the speakers that have at least 50 sentences and speak in all acts


# Print statistics about the play
def print_statistics(): #no type hints because we are only printing in this function, and the type value of print is None
    '''
    This function prints the Statiscts computed throught the other functions
    
    Parameters: None
    Output: 
    -----Play Statistics-----
    Number of acts: n
    Number of speakers: n
    Top speakers by line count:
    Speaker1: n  sentences.
    Speaker2: n sentences.
    Speaker3: n sentences.

    Speakers who speak in all acts and have at least 50 lines:
    Speaker1: n.
    Speaker2: n.
    Speaker3: n.
    '''
    print("-----Play Statistics-----")
    print(f"Number of acts: {total_num_acts}")
    print(f"Number of speakers: {len(speakers_in_play)}")
    print(f"Top speakers by line count:")
    top_speakers = {k: v for k, v in sorted(speaker_total.items(), key=lambda item: item[1], reverse=True)} #sort the dict highest sentence count in descending order taken from: https://stackoverflow.com/questions/613183/how-do-i-sort-a-dictionary-by-value
    for speaker, count in top_speakers.items():
        print(f"{speaker}:{count} sentences.")
    print("\nSpeakers who speak in all acts and have at least "
          f"{MIN_SENTENCES} lines:")
    for person in valid_speakers:
        for key,value in speaker_total.items():
            if key in person:
                print(f"{person}: {value}.")


# Interactively ask user for speaker selection until valid input is given
# Decide on two speakers that you would like to analyse
def ask_for_speakers() -> list:
    '''
    This function asks for interactive input from the user to select a character that 
    has more or equal than MIN_SENTENCES and speaks in all acts
    
    If the user gives a speaker that is not in the selected_speakers list this will promt 
    a ValueError and will remind the user of the conditions needed to make a spekaer elegible and 
    remind them of the list of speakers they can choose.
    
    Parameters: None
    Output: list with the two selected speakers -> selected_speakers = [Speaker1, Speaker2] 
    '''
    global selected_speakers
    selected_speakers = []
    person1 = input(f"Please let us know a first speaker you want to work with: ").upper()
    if person1 not in valid_speakers:
        raise ValueError(f"This is not a valid speaker, please choose a speaker with 50 lines or more that appears in all acts. Refer to: {valid_speakers}.")
    else:
        selected_speakers.append(person1)

    person2 = input(f"Please let us know a second speaker you want to work with: ").upper()
    if person2 not in valid_speakers:
        raise ValueError(f"This is not a valid speaker, please choose a speaker with 50 lines or more that appears in all acts. Refer to: {valid_speakers}.")
    else:
        selected_speakers.append(person2)
    return selected_speakers


# Filter sentences to include only those spoken by the selected speakers
def filter_sentences() -> list[dict]:
    '''
    This is a function filters the original data from the .json file
    and returns a new list of dictionaries containing only the selected speakers lines
    
    Parameters: None
    Output: [
        {'SPEAKER1': Sentence1},
        {'SPEAKER1': Sentence2},
        ....
        {'SPEAKER2': Sentence1},
        {'SPEAKER2': Sentence2}
        .....
    ]
    '''
    final_list = []
    data = load_sentences('othello') #original JSON output [{}]
    for speaker in selected_speakers:
        for item in data: #iterate over list to get dictionaries
            for speaker_key, corresp_lines in item.items(): #iterate over keys and value of each dict
                dummy_dict = {} #dict to append 'speaker' : sentence
                if speaker == speaker_key:
                    dummy_dict[speaker] = corresp_lines
                    final_list.append(dummy_dict)
    return final_list #[{dict}{dict2}]


# Save data as JSON to the given path
def save_json(final_list: list[dict], play_name: str) -> str:
    '''
    This function saves the final_list to a .json file
    
    Parameters: final_list (result of filter_sentences()) and the name of the play
    Output: selected_speakers_{play_name}.json
    '''
    output_filename = f'selected_speakers_{play_name}.json'
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(final_list, f, ensure_ascii=False, indent=2)
    return output_filename


#Run through the speaker selection process
def main() -> None:
    '''
    This function runs all the above functions in order
  
    Parameters: None
    Output: selected_speakers_{play_name}.json that contains a list of dictionaries in 
    the following format:
    [
        {'SPEAKER1': Sentence1},
        {'SPEAKER1': Sentence2},
        ....
        {'SPEAKER2': Sentence1},
        {'SPEAKER2': Sentence2}
        .....
    ]
    '''
    load_sentences('othello')
    compute_statistics('othello')
    find_valid_speakers()
    print_statistics()
    ask_for_speakers()
    filter_sentences()
    save_json(filter_sentences(), 'othello')


if __name__ == "__main__":
    # Enter your selected play to parse
    play_name = "othello"  # Placeholder for selected play

    print(f"Loading sentences from all_sentences_{play_name}.json ...")

    main()


    print("Speaker selection complete!")
    print(f"Selected speakers saved to selected_speakers_{play_name}.json.")
