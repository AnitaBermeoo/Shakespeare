"""
PCL1 & PfL Exercise 6 - Part 1a:
Sentence Extraction from a Shakespeare XML file.

- Parses one XML play file from the NLTK Shakespeare XML corpus.
- Extracts all spoken lines.
- Stores them in all_sentences.json.

Author 1 & Matriculation Number: Sophia Meledjiev
Author 2 & Matriculation Number: Ana Maria Bermeo Ortiz
"""


import json
import xml.etree.ElementTree as ET
import nltk
nltk.download('shakespeare')
from nltk.corpus import shakespeare
from nltk.tokenize import sent_tokenize
nltk.download('punkt_tab')
from pprint import pprint #If you need to see the outcome use the commented code: pprint(res)


# Parse the XML file
def parse_xml(play_name: str) -> list[dict]:
  '''This Is a function to divide the xml into acts, scenes(in each act)
  and the speakers of each act as well as their lines

  Parameters: name of the play (str)
  Output: a list of dictionaries follwoing this structure
  [
    {
      'act': 'ACT I',
      'scene': 'SCENE I',
      'speaker_name': '['line1', 'line2', 'line3']'
    },
    {'act': 'ACT I',
      'scene': 'SCENE I',
      'other_speaker_name': '['line1', 'line2', 'line3']'}

      ....
  ]
  '''
  filename = f"{play_name}.xml"
  tree = shakespeare.xml(filename)
  #tree = shakespeare.xml(filename)
  res = []
  #store all ACT nodes
  act = tree.findall(".//ACT")
  for a in act:
    scene = a.findall(".//SCENE")
    for s in scene:
      for speech in s.findall(".//SPEECH"):
        speaker = speech.findtext("SPEAKER")
        lines = []
        for l in speech.findall("LINE"):
          lines.append(l.text)
        for line in lines:
          if line == None: 
            lines.remove(line) #deleting all None values from lines
        speaker_dict = {} #initiate empty dict so that you append a dict for every speaker that has: Act, scene, speaker and their lines
        speaker_dict['act'] = a.findtext("TITLE")
        speaker_dict['scene'] = s.findtext("TITLE")
        speaker_dict[speaker] = lines
        res.append(speaker_dict)
  #pprint(res) #this is for seeing the output in a nice way
  return res #comment this line if using pprint(res)


# Extract sentences from the XML tree
def extract_sentences(filename: str) -> list[dict]:
  '''This takes the result of parse_xml(filename) and tokenizes 
  the sentences using NLTK sent.tokenizer:
  Parameters: name of the play (str)
  Output: a list of dictionaries following thsi structure:
  [
  {
    "act": "ACT I",
    "scene": "SCENE I.",
    "SPEAKER_NAME": "Sentence1",
    "sentence_number": 1
  },
  {
    "act": "ACT I",
    "scene": "SCENE I.  Venice. A street.",
    "SPEAKER_NAME": "Sentence 2",
    "sentence_number": 2
  }, ...
  
  '''
  filename = f"{play_name}"
  sent_counter = 0 #initialize counter variable to count the sentence number
  original_lst = parse_xml(filename)
  final_lst = []
  for d in original_lst: #d means dictionary in the original list (res)
    for k, v in d.items(): #iterate over the keys and values
      if isinstance(v, list):
        new_str = " ".join(v) #we are replacing 'speaker': ['line1', 'line2'] to 'speaker': 'line1 line2'
        sentences = sent_tokenize(new_str) #This will tokenize the sentences in new_str. Output: list[str]
        for sentence in sentences: 
          sent_counter += 1
          new_dict = {'act': d['act'], 'scene': d['scene']} #creating new dict to avoid indexing errors 
          new_dict[k] = sentence
          new_dict['sentence_number'] = sent_counter
          final_lst.append(new_dict)
        else:
          continue
  #pprint(final_lst)
  return final_lst


# Save content to a JSON file
def save_json(final_lst: list, play_name: str) -> str:
  '''This is a function to save the final_lst into a .json file
  
  Parameters: final_lst (result of extract_sentences(play_name))
  Output: 'sentences_{play_name}.json' file
  '''
  output_filename = f'sentences_{play_name}.json'
  with open(output_filename, "w", encoding="utf-8") as f:
    json.dump(final_lst, f, ensure_ascii=False, indent=2)
  return output_filename


def main(play_name: str) -> None:
  '''
  This function runs all the above functions in order
  
  Parameters: the name of the play (str)
  Output: the length of the sentences and the JSON file containing 
  the list of dictionaries with the senteces
  '''
  root = parse_xml(play_name) #parse xml return res
  final_lst = extract_sentences(root)  #output: final_lst
  output_file = save_json(final_lst, play_name) #output
  print(f"Extracted {len(final_lst)} sentences.") #How many sentences
  print(f"Sentences saved to {output_file}")


if __name__ == "__main__":
    # Select a play to parse
    play_name = "othello"  # Placeholder for selected play

    print(f"Extracting sentences from {play_name}...")
    main(play_name)

    # Your extraction logic goes here

    print("Extraction complete!")
    print(f"Sentences saved to all_sentences_{play_name}.json.")
