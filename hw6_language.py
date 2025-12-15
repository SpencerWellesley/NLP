

"""
15-110 F25 Hw6 - Language Modeling Project
Name:
AndrewID:
"""
# import hw6_language_tests as test

#import Hw6VSC as test

import Hw6TestFunctions as test
#import numpy
#import matplotlib

project = "Language" # don't edit this

### WEEK 1 ###

'''
loadBook(filename)
#1 [Check6-1]
Parameters: str
Returns: 2D list of strs
'''
def loadBook(filename):
    lstOfWords = []
    f = open(filename,"r")#opens the file in read more and stores the file object in the variable f
    for line in f: #loops through the file one line at a time
        words = line.split() #splits the line into tokens "hellow world" becomes ->:["hello", "world"]
        if words != []: #checks if the list is not empty 
            lstOfWords.append(words) # if the list is not empty, add words to the list lstOfWords 
    f.close() #close the file
    return lstOfWords




'''
getCorpusLength(corpus)
#2 [Check6-1]
Parameters: 2D list of strs
Returns: int
'''
def getCorpusLength(corpus):
    count = 0
    for lst in range(len(corpus)):
        for word in corpus[lst]:
            count += 1
    return count 


'''
buildVocabulary(corpus)
#3 [Check6-1]
Parameters: 2D list of strs
Returns: list of strs
'''
def buildVocabulary(corpus):
    uniqueList = []
    for lst in range(len(corpus)):
        for word in corpus[lst]:
            if word not in uniqueList:
                uniqueList.append(word)

    return uniqueList


'''
makeStartCorpus(corpus)
#4 [Check6-1]
Parameters: 2D list of strs
Returns: 2D list of strs
'''
def makeStartCorpus(corpus):
    firstWordList = []
    for lst in range(len(corpus)):
        firstWordList.append([corpus[lst][0]])
        #print(firstWordList)
    

    return firstWordList


'''
countUnigrams(corpus)
#5 [Check6-1]
Parameters: 2D list of strs
Returns: dict mapping strs to ints
'''
def countUnigrams(corpus):
    d = {}
    for lst in range(len(corpus)):
        for word in corpus[lst]:
            if word not in d:
                d[word] = 1
            else: #word in d:
                d[word] +=1

    #print(d)
    return d


'''
countBigrams(corpus)
#6 [Check6-1]
Parameters: 2D list of strs
Returns: dict mapping strs to (dicts mapping strs to ints)
'''
def countBigrams(corpus):
    d = {} 
    for lst in range(len(corpus)): #loop through all the sentences in the corpus
        for word in range(len(corpus[lst])-1): #loop through each sentence except for the last one, there is no word after the last one so stop at it
            word1 = corpus[lst][word] #first word
            word2 = corpus[lst][word+1] #second word

            if word1 not in d: #if the first word is not in the dictionary
                d[corpus[lst][word]] = {} # create an empty dictionary for it

            if word2 not in d[word1]: # if the second word has not been seen after word1
                d[word1][word2] = 1 #start the count of it at 1
            else: #if the sentence is in d
                d[word1][word2] += 1 #increase the count by 1
            #print(d)
            #check if your first word is in the dictionary, if not add it with an empty dictionary as its value, now check the empty dictionary and see if the word+1 is in the empty dictionary, if not add it to the value, map it to 1
            #check if the first word is in the dictionary, and then if it is in the value of the first word is in that dictionary, if it is, add +1
            #if you have a new pair with the first word, append the new word into the existing dictionary for that first word, the order you do it in matters

    return d


'''
separateWords(line)
#7 [Check6-1]
Parameters: str
Returns: list of strs
'''
import string
def separateWords(line):
    lst = []
    words = line.split() #splits the text over spaces, automatically becomes a list
    for token in words: #loop through each word
        start = 0 # needs to be an integer index so you can slice: token[start:1]
        i = 0 # index for while loop
        #print(token)
        while i < len(token):
            character = token[i]
            #print(character)

            if character in string.punctuation and character != "'":
                if start < i:
                    lst.append(token[start:i])
                    #print(token[start:i])
                lst.append(character)
                start = i + 1
            i += 1
        if start < len(token):
            lst.append(token[start:])
            #print(token[start:])
    return lst






'''
cleanBookData(text)
#8 [Check6-1]
Parameters: str
Returns: str
'''
def cleanBookData(text):
    cleanedText = ""
    newText = text.lower()
    lines = newText.splitlines()#.spitlines() splits each line into a list
    #hello world!
    #how are you?
    # -> becomes :["hello world!", "how are you?"]

    for line in lines:
        tokens = separateWords(line)#the line becomes a list for each token -> hello world! -> ["hello", "world", "!"]
        
        backIntoSentence = []

        for token in tokens:#loop through each token  
            backIntoSentence.append(token)#add each token into the sentence building list
            #backIntoSentence = [] becomes:
            #["hello"]
            #["hello", "world"]
            #["hello", "world", "!"]

            if token == "!" or token == "." or token == "?": #once you reach ! or ? or . 
                sentence = " ".join(backIntoSentence)#turns the list of tokens into a string
                #["hello", "world","!"] becomes:
                #"hello world !"
                cleanedText += sentence + "\n"#adds the cleaned sentence to the string cleanedText
                #cleanedText grows like this:
                #"hello world !\nhow are you ?\n"
                backIntoSentence = []#resets the list to an empty list so you can collect tokens for the next sentence
        

    return cleanedText.strip() #.strip() removes extra spaces or newlines at the very beginning or end of the string


### WEEK 2 ###

'''
buildUniformProbs(unigrams)
#1 [Check6-2]
Parameters: list of strs
Returns: list of floats
'''
def buildUniformProbs(unigrams):
    lstOfProb =[]
    for unigram in unigrams: #loops through each word in the list of unigrams
        lstOfProb.append(1/len(unigrams)) #adds the uniform probability(1 / the total number of unigrams) to the list
    return lstOfProb # return the final list of equal probabilities



'''
buildUnigramProbs(unigrams, unigramCounts, totalCount)
#2 [Check6-2]
Parameters: list of strs ; dict mapping strs to ints ; int
Returns: list of floats
'''
def buildUnigramProbs(unigrams, unigramCounts, totalCount):
    lstOfFloats = []
    for index in range(len(unigrams)): #loops through every index of the unigrams list
        word = unigrams[index] #gets the word at that index
        count = unigramCounts[word] #looks how many times that word is in the book
        prob = count/ totalCount #computes the probability: # of times word is in the book / total number of words in the book
        lstOfFloats.append(prob) #adds the probability above to the list
    return lstOfFloats



'''
buildBigramProbs(unigramCounts, bigramCounts)
#3 [Check6-2]
Parameters: dict mapping strs to ints ; dict mapping strs to (dicts mapping strs to ints)
Returns: dict mapping strs to (dicts mapping strs to (lists of values))
'''
def buildBigramProbs(unigramCounts, bigramCounts): #both are dictionaries
    d = {}
    for prevWord in bigramCounts: #loops through every word that appears as the first word of a bigram
        wordList = [] #stores all the words that come after prevWord
        probabillityList = [] #stores the probabilities of each nextWord
        for nextWord in bigramCounts[prevWord]: #loops through every word that follows prevWord
            wordCount = bigramCounts[prevWord][nextWord] #the # of times the prevWord to nextWord occurs
            probability = wordCount / unigramCounts[prevWord] #computes the probability of the next word given the previous word:P(nextWord | prevWord)
            wordList.append(nextWord) #saves the nextWord itself by appending it to the list wordList
            probabillityList.append(probability) #saves its probability by appending it to the list probabilityList

            tempDict = {"words":wordList, "probs":probabillityList} #create the inner dictionary that stores the list of next words and their probabilities
            d[prevWord] = tempDict#maps the previous word to its word + probability dictionary
    return d





'''
getTopWords(count, words, probs, ignoreList)
#4 [Check6-2]
Parameters: int ; list of strs ; list of floats ; list of strs
Returns: dict mapping strs to floats
'''
def getTopWords(count, words, probs, ignoreList):
    top10Words = {}
    while len(top10Words) < count: #keep selecting words until we have count number of words in the dictionary
        topWord = None #placeholder
        topProb = -1 #placeholder

        for i in range(len(words)): #look through every word in the lsit
            word = words[i] #the current word
            prob = probs[i] #its corresponding probability

            if word not in ignoreList and word not in top10Words: 
                if prob > topProb: 
                    topProb = prob #update the new best probability 
                    topWord = word #update the new best word 

        top10Words[topWord] = topProb #after looking through all the words, add the best word found to the top10Words dictionary
    return top10Words
            




'''
generateTextFromUnigrams(count, words, probs)
#5 [Check6-2]
Parameters: int ; list of strs ; list of floats
Returns: str
'''
from random import choices
def generateTextFromUnigrams(count, words, probs):
    randomWordSample = "" #empty string that will hold the generated words
    for i in range(count): #loops count amount of times to generate that many words
        wordSampled = choices(words, weights = probs) #randomly picks one word based on probabilities
        word = wordSampled[0] #choices(words, weights = probs) returns a list, so take the first element
        randomWordSample += word + " " #add word but also a space 
    return randomWordSample.strip() #remove the trailing space


'''
generateTextFromBigrams(count, startWords, startWordProbs, bigramProbs)
#6 [Check6-2]
Parameters: int ; list of strs ; list of floats ; dict mapping strs to (dicts mapping strs to (lists of values))
Returns: str
'''

def generateTextFromBigrams(count, startWords, startWordProbs, bigramProbs):
    countWords = ""
    for i in range(count): #repeat until the number of requested words is generated
        if len(countWords) == 0: #no words, so start a sentence
            randomWord = choices(startWords, weights=startWordProbs)[0] #pick a random start word using start word probabilities

        else:
            stripText = countWords.strip() #removing trailing space
            splitText = stripText.split() #turn the text into a list of all words
            lastWord = splitText[-1] #get the most recent added word

            if lastWord ==  "." or lastWord ==  "!" or lastWord ==  "?": #if the last word ended a sentence, start a new sentence
                randomWord = choices(startWords, weights=startWordProbs)[0] #pick another start word after punctuation

            elif lastWord in bigramProbs: #if the last word has valud bigram data, use its corrresponding bigram probability
                possibleNextWords = bigramProbs[lastWord]["words"] #a list of values that can follow the last word
                possibleProbabilities = bigramProbs[lastWord]["probs"] #their corresponding probabilities
                randomWord = choices(possibleNextWords, weights=possibleProbabilities)[0] #chose the next word based on the bigram probabilities
            
            else:
                randomWord = choices(startWords, weights=startWordProbs)[0] #if we dont know know what comes after the last word, randomly chose a start word to continue 
            
        countWords += randomWord + " " #add the word and a space

    return countWords.strip()


        





### WEEK 3 ###

ignore = [ ",", ".", "?", "'", '"', "-", "!", ":", ";", "by", "around", "over",
           "a", "on", "be", "in", "the", "is", "on", "and", "to", "of", "it",
           "as", "an", "but", "at", "if", "so", "was", "were", "for", "this",
           "that", "onto", "from", "not", "into" ]

'''
graphTop50Words(corpus)
#3 [Hw6]
Parameters: 2D list of strs
Returns: None
'''
def graphTop50Words(corpus):
    unigrams = buildVocabulary(corpus) #creates a list of non repeated words from the entire corpus(list), ex:["the", "cat", "sat"], each start word appears only once in the list, even if it showed up many times in the corpus

    unigramCounts = countUnigrams(corpus) #creates a dictionary mapping each word to how many times it appears, ex:{ "the": 12, "cat": 5, "sat": 5 }

    totalCount = getCorpusLength(corpus) #counts the total number of words including duplicates in the corpus(list)

    unigramProbs = buildUnigramProbs(unigrams, unigramCounts, totalCount) #creates a list of probabilities, one for each word in unigrams, ex:[12/22, 5/22, 5/22]

    top50Words = getTopWords(50, unigrams, unigramProbs, ignore) #finds the 50 most probable words and returns a dictionary, { "king": 0.032, "princess": 0.028, "said": 0.022, ... }

    barPlot(top50Words, "Top 50 most Frequent Words") #draws a bart chart, x-axis: words, y-axis:probabilities


    return


'''
graphTopStartWords(corpus)
#4 [Hw6]
Parameters: 2D list of strs
Returns: None
'''
#corpus example:
#[
#    ["hello", "world"],
#    ["how", "are", "you"],
#    ["the", "dog", "ran"]
#]
#startCorpus:
#[
#    ["hello"],
#    ["how"],
#    ["the"]
#]
def graphTopStartWords(corpus):
    startCorpus = makeStartCorpus(corpus) #takes only the first word of each sentence

    startWords = buildVocabulary(startCorpus) #creates a list of non repeated start words from startCorpus, each start word appears only once in the list, even if it showed up many times in the corpus

    startWordCount = countUnigrams(startCorpus) #counts how many times each start word appears

    totalNumOfStartWords = getCorpusLength(startCorpus) #counts how many total start words there are(inlcuding duplicates)

    startWordProbabilities = buildUnigramProbs(startWords, startWordCount, totalNumOfStartWords) #calculates the probability of choosing each start word (how many times it appeaded)/ (total start words)

    top50StartWords = getTopWords(50, startWords, startWordProbabilities, ignore) #picks the top 50 mosts probable start words

    barPlot(top50StartWords, "Top 50 most frequent start words")

    return


'''
graphTopNextWords(corpus, word)
#5 [Hw6]
Parameters: 2D list of strs ; str
Returns: None
'''
def graphTopNextWords(corpus, word):
    unigramCounts = countUnigrams(corpus)

    bigramCounts = countBigrams(corpus)

    bigramProbabilities = buildBigramProbs(unigramCounts, bigramCounts)

    if word not in bigramProbabilities:
        return 
    
    possibleNextWords = bigramProbabilities[word]["words"]
    nextProbability = bigramProbabilities[word]["probs"]

    top10NextWords = getTopWords(10, possibleNextWords, nextProbability, ignore)

    title = f"Top 10 Words after the word: '{word}'"
    barPlot(top10NextWords, title)
    return


'''
setupChartData(corpus1, corpus2, topWordCount)
#6 [Hw6]
Parameters: 2D list of strs ; 2D list of strs ; int
Returns: dict mapping strs to (lists of values)
'''
def setupChartData(corpus1, corpus2, topWordCount):
    unigram1 = buildVocabulary(corpus1) #creates a list of distinct (non-repeated) words in corpus1
    count1 = countUnigrams(corpus1) #creates a dictionary mapping each word to how many times it appears in corpus1
    total1 = getCorpusLength(corpus1) #counts the total number of words in corpus1
    probability1 = buildUnigramProbs(unigram1, count1, total1) #computes the probability of each word in unigram1 appearing in corpus1
    top1 = getTopWords(topWordCount, unigram1, probability1, ignore) #finds the top N most frequent meaningful words in corpus1, ignoring words in the ignore list: “the”, “and”, commas, etc

    unigram2 = buildVocabulary(corpus2) #creates a list of distinct (non-repeated) words in corpus2
    count2 = countUnigrams(corpus2) #creates a dictionary mapping each word to how many times it appears in corpus2
    total2 = getCorpusLength(corpus2) #counts the total number of words in corpus2
    probability2 = buildUnigramProbs(unigram2, count2, total2) #computes the probability of each word in unigram1 appearing in corpus2
    top2 = getTopWords(topWordCount, unigram2, probability2, ignore) ##finds the top N most frequent meaningful words in corpus2, ignoring words in the ignore list: “the”, “and”, commas, etc

    combinedTopWordsList = [] #empty list for collecting all top words from both books
    for word in top1:
        combinedTopWordsList.append(word) #adds every top word from corpus1 into the combined list
    for word in top2:
        if word not in combinedTopWordsList:
            combinedTopWordsList.append(word) #adds top words from corpus2 only if not already added
    
    corpus1Probabilities = [] #two empty lists to store probabilities for each top word
    corpus2Probabilities = []

    for word in combinedTopWordsList: #iterates through every word we want to analyze
        if word in unigram1: #if corpus1 contains the word
            index1 = unigram1.index(word)  #find its index in the unigram list
            corpus1Probabilities.append(probability1[index1]) # use that index to get its probability from probability1, append that probability to corpus1Probabilities
        else:
            corpus1Probabilities.append(0) #if corpus1 does not contain the word its probability is 0


        if word in unigram2: #icorpus2 contains the word
            index2 = unigram2.index(word) #find its index in unigram2
            corpus2Probabilities.append(probability2[index2]) #append the matching probability from probability2
        else:
            corpus2Probabilities.append(0) #if corpus2 does not contain the word its probability is 0

#This dictionary contains:a list of all top words from both books, the probability of each word in corpus1, the probability of each word in corpus2
    return {
        "topWords": combinedTopWordsList,
        "corpus1Probs": corpus1Probabilities, 
        "corpus2Probs": corpus2Probabilities
    }


'''
graphTopWordsSideBySide(corpus1, name1, corpus2, name2, numWords, title)
#6 [Hw6]
Parameters: 2D list of strs ; str ; 2D list of strs ; str ; int ; str
Returns: None
'''
def graphTopWordsSideBySide(corpus1, name1, corpus2, name2, numWords, title):
    data = setupChartData(corpus1, corpus2, numWords) # calls setUpChartData to find all the top words in each corpus and combine them and find their probabilities and store them(in a dictionary) in data 
    topNumWords = data["topWords"] 
    corpus1Probabilities = data["corpus1Probs"] #get the list of probabilities of every word in corpus1
    corpus2Probabilities = data["corpus2Probs"] #get the list of probabilities of every word in corpus2
    sideBySideBarPlots(topNumWords, corpus1Probabilities, corpus2Probabilities, name1, name2, title)
    return


'''
graphTopWordsInScatterplot(corpus1, corpus2, numWords, title)
#6 [Hw6]
Parameters: 2D list of strs ; 2D list of strs ; int ; str
Returns: None
'''
def graphTopWordsInScatterplot(corpus1, corpus2, numWords, title):
    data = setupChartData(corpus1, corpus2, numWords) # calls setUpChartData to find all the top words in each corpus and combine them and find their probabilities and store them(in a dictionary) in data 

    topNumWords = data["topWords"]
    corpus1Probabilities = data["corpus1Probs"] #get the list of probabilities of every word in corpus1
    corpus2Probabilities = data["corpus2Probs"] #get the list of probabilities of every word in corpus2

    scatterPlot(corpus1Probabilities, corpus2Probabilities, topNumWords, title)
    return


### WEEK 3 PROVIDED CODE ###

"""
Expects a dictionary of words as keys with probabilities as values, and a title
Plots the words on the x axis, probabilities as the y axis and puts a title on top.
"""
def barPlot(dict, title):
    import matplotlib.pyplot as plt

    names = []
    values = []
    for k in dict:
        names.append(k)
        values.append(dict[k])

    plt.bar(names, values)

    plt.xticks(rotation='vertical')
    plt.title(title)

    plt.show()

"""
Expects 3 lists - one of x values, and two of values such that the index of a name
corresponds to a value at the same index in both lists. Category1 and Category2
are the labels for the different colors in the graph. For example, you may use
it to graph two categories of probabilities side by side to look at the differences.
"""
def sideBySideBarPlots(xValues, values1, values2, category1, category2, title):
    import matplotlib.pyplot as plt

    w = 0.35  # the width of the bars

    plt.bar(xValues, values1, width=-w, align='edge', label=category1)
    plt.bar(xValues, values2, width= w, align='edge', label=category2)

    plt.xticks(rotation="vertical")
    plt.legend()
    plt.title(title)

    plt.show()

"""
Expects two lists of probabilities and a list of labels (words) all the same length
and plots the probabilities of x and y, labels each point, and puts a title on top.
Note that this limits the graph to go from 0x0 to 0.02 x 0.02.
"""
def scatterPlot(xs, ys, labels, title):
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots()

    plt.scatter(xs, ys)

    # make labels for the points
    for i in range(len(labels)):
        plt.annotate(labels[i], # this is the text
                    (xs[i], ys[i]), # this is the point to label
                    textcoords="offset points", # how to position the text
                    xytext=(0, 10), # distance from text to points (x,y)
                    ha='center') # horizontal alignment can be left, right or center

    plt.title(title)
    plt.xlim(0, 0.02)
    plt.ylim(0, 0.02)

    # a bit of advanced code to draw a y=x line
    ax.plot([0, 1], [0, 1], color='black', transform=ax.transAxes)

    plt.show()


### RUN CODE ###

# This code runs the test cases to check your work

if __name__ == "__main__":
    #import Hw6TestFunctions as test
    
    print("\n" + "#"*15 + " WEEK 1 TESTS " +  "#" * 16 + "\n")
    test.week1Tests()
    
    print("\n" + "#"*15 + " WEEK 1 OUTPUT " + "#" * 15 + "\n")
    test.runWeek1()
    
    

    ## Uncomment these for Week 2 ##

    print("\n" + "#"*15 + " WEEK 2 TESTS " +  "#" * 16 + "\n")
    test.week2Tests()
    print("\n" + "#"*15 + " WEEK 2 OUTPUT " + "#" * 15 + "\n")
    test.runWeek2()


    ## Uncomment these for Week 3 ##

    print("\n" + "#"*15 + " WEEK 3 OUTPUT " + "#" * 15 + "\n")
    test.runWeek3()



