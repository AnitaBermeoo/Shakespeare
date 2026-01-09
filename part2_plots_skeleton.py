"""
PCL1 & PfL Exercise 6 - Part 2b:
Creating 5 plots for Emotion Analysis

- Extract data from Excel.
- Filter data for information needed for plots.
- Create at least 5 different plots to visualize emotion analysis results.

Note: With this file you are free to create your own functions
as you see fit to achieve the desired plots.
You can even use the same extraction to create multiple plots,
if the analysis requires the same data but the visualization and
following interpretation differ to a reasonable extent.

Author 1 & Matriculation Number: Sophia Meledjiev 
Author 2 & Matriculation Number: Ana Maria Bermeo Ortiz 
"""

import openpyxl
import matplotlib.pyplot as plt
import pandas as pd #make sure to pip install pandas in your shell
#we are using this to better visualize the excel sheet according to: https://www.geeksforgeeks.org/python/reading-excel-file-using-python/


# Read data from Excel file
def read_data(file):
    '''
    Read the excel file and convert it into a dataframe(python object) so that statistics can be taken out
    and plots can be made
    
    Parameter:
    file: the name of the excel file that contains all sentences 
    '''
    df = pd.read_excel(file)
    # pd.set_option('display.max_columns', None) #uncomment and change return to print to see all of the dataframe in the terminal (this will take a while to print)
    return df #for debugging, change this to print and uncomment line 30


def numerical_eval(df):
    '''
    This function returns different numerical evaluations from the dataframe.
    
    It computes the sentiment polarity across speakers, diferentiating the polarity identified by
    Flair and Chatgpt. 
    
    It also computed the numer of appearing sentences throught each act of the play and prints it
    
    Lastly, it computes how many of the sentences have a confident score grater or equal than 0.90
    
    Parameter
    df: dataframe obtained from read_data(file)
    '''
    
    #the number of positive, negative, and neutral sentences per character
    #filter and create two dataframes per speaker
    #got this idea from: https://www.statology.org/pandas-value_counts/ and https://www.statology.org/pandas-create-dataframe-from-existing-dataframe/
    # df_brutus = df[df["speaker"] == "BRUTUS"] 
    # sentiments_flair = df_brutus["sentiment_label"].value_counts() 
    # sentiments_chatgpt = df_brutus["sentiment"].value_counts()
    # df_cassius = df[df["speaker"] == "CASSIUS"]
    # sentiments_flair_c = df_cassius["sentiment_label"].value_counts()
    # sentiments_chatgpt_c = df_cassius["sentiment"].value_counts()
    speakers = df["speaker"].unique() #chatgpt suggested this to get all of the charactes without hardcosing names like in the above lines 
    #.unique() outputs a list with all unique values of the provided key of the dataframe
    speaker_sentiments_flair = {} #initialize empty dict  for falir polarity across speakers
    speaker_sentiments_chatgpt = {} #initialize empty dict  for falir polarity across speakers
    for person in speakers: #for each character in speakers
        df_speakers = df[df["speaker"] == person] #create a dataframe from the key in speaker taht is the same name as person
        speaker_sentiments_flair[person] = df_speakers["sentiment_label"].value_counts() #in the dataframe of the character, count the unique values of the key sentiment label
        speaker_sentiments_chatgpt[person] = df_speakers["sentiment"].value_counts() #in the dataframe of the character, count the unique values of the key sentiment label

    #prepare variables for printing results
    speaker_flair_text = ""
    speaker_chatgpt_text = ""
    for characters in speakers: #for each character in speakers
        speaker_flair_text += f"{characters}:\n{speaker_sentiments_flair[characters]}\n" #add a string for the character and append the result of value counting of the polarity of that character
        speaker_chatgpt_text += f"{characters}:\n{speaker_sentiments_chatgpt[characters]}\n" #add a string for the character and append the result of value counting of the polarity of that character
    
    #sentiment distribution across acts
    df_act1 = df[df["act"] == 1] #create a datframe for each act
    main_emotion_act1_gpt_1 = df_act1["main_emotion"].value_counts()

    df_act2 = df[df["act"] == 2] #create a datframe for each act
    main_emotion_act1_gpt_2 = df_act2["main_emotion"].value_counts()
    
    df_act3 = df[df["act"] == 3] #create a datframe for each act
    main_emotion_act1_gpt_3 = df_act3["main_emotion"].value_counts()
    
    df_act4 = df[df["act"] == 4] #create a datframe for each act
    main_emotion_act1_gpt_4 = df_act4["main_emotion"].value_counts()
    
    df_act5 = df[df["act"] == 5] #create a datframe for each act
    main_emotion_act1_gpt_5 = df_act5["main_emotion"].value_counts()
    
    #the number of highly emotional sentences (flair confidence ≥ 0.90)
    high_sentiment = len(df[df['sentiment_score'] >= 0.9])
    
    return f"""
The sentiment polarity for each chracter (according to Flair):\n
{speaker_flair_text}
The sentiment polarity for for each chracter (according to ChatGPT):\n
{speaker_sentiments_chatgpt}
The sentiment distrubution across all acts :\n 
Act 1:\n{main_emotion_act1_gpt_1}\nAct 2:\n{main_emotion_act1_gpt_2}\nAct 3:\n{main_emotion_act1_gpt_3}\n
Act 4:\n{main_emotion_act1_gpt_4}\nAct 5:\n{main_emotion_act1_gpt_5}\n
High level sentiment sentences:\n
{high_sentiment}
"""

# Filter data for specific analysis
def filter_data(df):
    '''
    This function creathes different dataframes for later use for plotting. It outputs a tuple of dataframes
    in position [0] is a dataframe with all the emotions separated by character that counts hoe many 
    time the emotions appear. In position [1], it outputs a dataframe separated by acts that has 
    the counts of each emotion through the acts. In position [2], it has a dataframe with the plarity 
    identified by flair separated into each act. And, in position [3] it has the polarity identified by 
    chatgpt separated into each act
    
    Parameter
    df: dataframe obtained from read_data(file)
    '''
    #characters emotions in all the play
    speakers = df["speaker"].unique() #get speaker list
    sentiment_by_speaker = {} #create empty dict to append counts per speaker 
    for speaker in speakers: #for each speaker in the list of speakers
        df_speaker = df[df["speaker"] == speaker] # create a dataframe from the speaker key is the key is the same as the speaker in the list
        sentiment_by_speaker[speaker] = df_speaker["main_emotion"].value_counts() #append the speaker as a key in the dictionary and add the counts of each unique sentence
    df_sent = pd.DataFrame(sentiment_by_speaker) #converting dict into dataframe
    
    #sentiment distribution across acts
    df_act1 = df[df["act"] == 1] #create a datframe for each act
    df_act2 = df[df["act"] == 2] #create a datframe for each act
    df_act3 = df[df["act"] == 3] #create a datframe for each act
    df_act4 = df[df["act"] == 4] #create a datframe for each act
    df_act5 = df[df["act"] == 5] #create a datframe for each act
    
    #count emotions per act
    counting1 = df_act1['main_emotion'].value_counts() #count the emotions in the data frame from act 1 and so on...
    counting2 = df_act2['main_emotion'].value_counts()
    counting3 = df_act3['main_emotion'].value_counts()
    counting4 = df_act4['main_emotion'].value_counts()
    counting5 = df_act5['main_emotion'].value_counts()
    
    sentiment_across_acts = {'Act 1': counting1, 'Act 2': counting2, 'Act 3': counting3, 'Act 4': counting4, 'Act 5': counting5} #organize a dictionary, keys are each act and the values is the counts of the emotions and how many times do they appear in the act
    df_sent_acts = pd.DataFrame(sentiment_across_acts) #create a new data frame with the data from the number of times an emotion was tagged per act
    
    #postitive, neg and neutral per act (flair)
    act1_polarity_flair = df_act1['sentiment_label'].value_counts() #count the polarity by flair in each of the acts dataframe
    act2_polarity_flair = df_act2['sentiment_label'].value_counts()
    act3_polarity_flair = df_act3['sentiment_label'].value_counts()
    act4_polarity_flair = df_act4['sentiment_label'].value_counts()
    act5_polarity_flair = df_act5['sentiment_label'].value_counts()
    
    polarity_across_acts_flair = {'Act 1': act1_polarity_flair, 'Act 2': act2_polarity_flair, 'Act 3': act3_polarity_flair, 'Act 4': act4_polarity_flair, 'Act 5': act5_polarity_flair} #create a dictionary with each act and the counts for each polarity tag
    df_flair_polarity = pd.DataFrame(polarity_across_acts_flair) #convert the ditionary into a dataframe
    
    #postitive, neg and neutral per act (chatgpt)
    act1_polarity_chat = df_act1['sentiment'].value_counts() #count the polarity tagged by chatgpt of act 1 and so on..
    act2_polarity_chat = df_act2['sentiment'].value_counts()
    act3_polarity_chat = df_act3['sentiment'].value_counts()
    act4_polarity_chat = df_act4['sentiment'].value_counts()
    act5_polarity_chat = df_act5['sentiment'].value_counts()
    
    polarity_across_acts_chat = {'Act 1': act1_polarity_chat, 'Act 2': act2_polarity_chat, 'Act 3': act3_polarity_chat, 'Act 4': act4_polarity_chat, 'Act 5': act5_polarity_chat} #create a dictionary with each act and the counts for each polarity tag
    df_chat_polarity = pd.DataFrame(polarity_across_acts_chat) #convert the dictionary into a dataframe
    
    return (df_sent, df_sent_acts, df_flair_polarity, df_chat_polarity)


# Save plot to file
def save_plot(df_tuples): #used this information: https://www.geeksforgeeks.org/pandas/how-to-plot-a-dataframe-using-pandas/ and https://www.geeksforgeeks.org/python/saving-a-plot-as-an-image-in-python/
    '''
    This function outputs one plot per each dataframe in the function filter_data(df)
    This outputs 4 bar graphs in .png format.
    
    Parameter
    df_tuples: a tuple containing DataFrames obtained from filter_data(df)
    '''
    comparison = df_tuples[0] #grab the dataframe that has the emotions of each character through all play

    b_c =comparison.plot(kind="bar", color=["green", "red"], figsize=(10,6)) #plot the dataframe in a bar graph (using christmas colors)
    plt.title("Emotion Distribution: Brutus vs Cassius") #title
    b_c.set_xlabel("Emotion") #label for the x axis 
    b_c.set_ylabel("Count") #label for the y axis
    plt.xticks(rotation=45) #suggested by chatgpt to make all of the emotion names appear fully in the image 
    plt.savefig('j_cesar_brutus&cassius_sentiment_development.png')
    plt.show() #makes the plot appear
    
    sentiment_act = df_tuples[1] #grab the data frame that has the main emotions divided per act 
    s_a = sentiment_act.plot(kind="bar", figsize=(10,6)) #using defaults matplotlib colors
    plt.title('Emotion distribution across all acts')
    s_a.set_xlabel("Emotion") #label for the x axis 
    s_a.set_ylabel("Count") #label for the y axis
    plt.xticks(rotation=45) #suggested by chatgpt to make all of the emotion names appear fully in the image 
    plt.savefig('emotions_through_all_acts_1.png')
    plt.show() #makes the plot appear
    
    flair_polarity_acts = df_tuples[2] #grab the data frame that has the polarity acorss acts according to Flair
    fa = flair_polarity_acts.plot(kind="bar",figsize=(10,6)) #using defaults matplotlib colors
    plt.title('Polarity distribution (Flair)')
    fa.set_xlabel("Polarity") #label for the x axis 
    fa.set_ylabel("Count") #label for the y axis
    plt.xticks(rotation=45) #suggested by chatgpt to make all of the emotion names appear fully in the image 
    plt.savefig('polarity_acorss_acts_flair_2.png')
    plt.show() #makes the plot appear
    
    chatgpt_polarity_acts = df_tuples[3] #grab the data frame that has the polarity acorss acts according to ChatGPT
    chat = chatgpt_polarity_acts.plot(kind="bar",figsize=(10,6)) #using defaults matplotlib colors
    plt.title('Polarity distribution (ChatGPT)')
    chat.set_xlabel("Polarity") #label for the x axis 
    chat.set_ylabel("Count") #label for the y axis
    plt.xticks(rotation=45) #suggested by chatgpt to make all of the emotion names appear fully in the image 
    plt.savefig('polarity_acorss_acts_chatgpt_3.png')
    plt.show() #makes the plot appear

# # comlete main code logic here
if __name__ == "__main__":
    
    '''
    Main function that calls all other functions and concatenates them.
    
    here you can place the name of the file you want to work with
    '''
    
    dataframe_shakespeare = read_data('sentiment_analysis_j_cesar_copy.xlsx') #place the name of the excel file that will be converted into a dataframe
    
    print(numerical_eval(dataframe_shakespeare)) #printing the numerical evaluation of the play
    
    plot_shakespeare = filter_data(dataframe_shakespeare) #organize dataframes needed for plotting

    print("Starting Plot Creation...\n")

    print("Creating Plot 1...")

    print("Creating Plot 2...")

    print("Creating Plot 3...")

    print("Creating Plot 4...")

    save_plot(plot_shakespeare) #call function that plots each bar graph

    print("\nPlot Creation Completed.")
