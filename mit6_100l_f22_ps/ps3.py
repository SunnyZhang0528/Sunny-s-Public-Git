def text_to_list(target):
    f=open(target,'r')
    contest=f.read()
    f.close()
    cleaned_chars = [] 
    for ch in contest: 
        if ch.isalnum() or ch in (' 'or'/n'): 
            cleaned_chars.append(ch) 
    string=''.join(cleaned_chars)
    return string.split(' 'or'\n')

def get_frequencies(words: list)->dict:
    frequencies={}
    for word in words:
        word=word.lower()
        try:
            frequencies[word]+=1
        except:
            frequencies[word]=1
    return frequencies

def get_letter_frequencies(word: str)->dict:
    l=list(word)
    return get_frequencies(l)

class compare(object):
    def __init__(self,count1=0,count2=0):
        self.count1=count1
        self.count2=count2
    def delta(self):
        return abs(self.count1-self.count2)
    def sigma(self):
        return self.count1+self.count2
    def __lt__(self,other):
        if self.sigma()<other.sigma:
            return True
        return False

def verge(dic1: dict,dic2: dict) ->dict:
    result={}
    for i in dic1.keys():
        result[i]=compare(count1=dic1[i])
    for i in dic2.keys():
        try:
            result[i].count2=dic2[i]
        except:
            result[i]=compare(count2=dic2[i])
    return result

def calculate_similarity_score(dic1: dict,dic2: dict)->float:
    result=verge(dic1,dic2)
    totSigma,totDelta=0,0
    for i in result.keys():
        totSigma+=result[i].sigma()
        totDelta+=result[i].delta()
    return round(1-totDelta/totSigma,2)

def get_most_frequent_words(dic1: dict,dic2: dict)->list:
    result=verge(dic1,dic2)
    if len(result)==0:
        return ['empty!']
    maxNum=0
    for i in result.values():
        maxNum=max(maxNum,i.sigma())
    ans=[]
    for i in result.keys():
        if result[i].sigma()==maxNum:
            ans.append(i)
    return sorted(ans)





words1=text_to_list(r'C:\study\git\mit6_100l_f22_ps\test1.txt')
words2=text_to_list(r'C:\study\git\mit6_100l_f22_ps\test2.txt')
print(calculate_similarity_score(get_frequencies(words1),get_frequencies(words2)))
print(get_most_frequent_words(get_frequencies(words1),get_frequencies(words2)))