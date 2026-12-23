'''
def accept_issues():
    """Issues description"""
    description = []
    for i in range(5):
        issue = input(f'Enter the issue{i+1}:')
        description.append(issue)
    return description
#print(accept_issues())
descriptions=accept_issues()
print(descriptions)

def count_words(descriptions):
    """Count words"""
    Stop_words = {'is','a','an','the','and','to'}
    Frequency = {}
    for description in descriptions:
        #ignore the cases(upper/lower)
        description = description.lower()

    #replace the punctuations with spaces
        for symbol in ".,!?,;-":
            description = description.replace(symbol,"")
        words = description.split()
        for word in words:
            if word not in Stop_words:
                Frequency[word]=Frequency.get(word,0)+1
    return Frequency
Frequency=count_words(descriptions)


def display_results(Frequency):
    """Display the top 3 frequently occuring words"""
    Sorted_words=sorted(Frequency.items(),key=lambda x:(-x[1],x[0]))
    print("\n Top 3 frequently occuring words")
    for word,count in Sorted_words[:3]:
        print(word,":",count)
    print("\n Total Unique meaningful words:",len(Frequency))
    #return Sorted_words
print(display_results(Frequency))
    
'''

def accept_issues():
    issues = []

    for i in range(5):
        issue = input("Enter issue: ")
        issues.append(issue)

    return issues


def count_words(issues):
    stop_words = ['is', 'a', 'an', 'the', 'and', 'to']
    frequency = {}

    for issue in issues:
        issue = issue.lower()

        for symbol in ".,!?;":
            issue = issue.replace(symbol, "")

        words = issue.split()

        for word in words:
            if word not in stop_words:
                if word in frequency:
                    frequency[word] += 1
                else:
                    frequency[word] = 1

    return frequency


def display_results(frequency):
    sorted_words = sorted(
        frequency.items(),
        key=lambda x: (-x[1], x[0])
    )

    print("\nTop 3 words:")

    for word, count in sorted_words[:3]:
        print(word, ":", count)

    print("Unique words:", len(frequency))


issues = accept_issues()
frequency = count_words(issues)
display_results(frequency)



