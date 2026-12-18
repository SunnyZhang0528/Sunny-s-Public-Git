#胜利判定函数
def has_player_won(secret_word, letters_guessed):
    for i in range(len(secret_word)):
        if not secret_word[i] in letters_guessed:
            return False
    return True

#猜词进度函数
def get_word_progress(secret_word, letters_guessed):
    lst=list(secret_word)
    for i in range(len(lst)):
        if not lst[i] in letters_guessed:
            lst[i]='*'
    return "".join(lst)

#剩余字母函数
def get_available_letters(letters_guessed):
    all_lst=list(string.ascii_lowercase)
    for i in range(len(letters_guessed)):
        all_lst.remove(letters_guessed[i])
    return "".join(all_lst)

#加载词库
fh=open('words.txt','r')
text=fh.read()
wordlist=text.split()
fh.close()

#主程序

#生成密词
import random
import string
secret_word=random.choice(wordlist)
letters_guessed=[]
chances_left=10

#统计只出现一次的字母个数
from collections import Counter
count=Counter(secret_word)
one_time_letters=sum(1 for i in count.values() if i==1)

#开局引导
print("欢迎来到猜词游戏！")
print(f"本次目标单词长度为{len(secret_word)}，共有10次猜测机会，输入小写字母进行猜测")
print("游戏规则：猜对不消耗次数，并会告知字母所在位置，猜错辅音消耗一次机会，猜错元音消耗两次机会")
print("游戏结束时，将会根据单词难度和猜测次数给出得分")
print("开始游戏：")

#游戏主体
def round_start(secret_word, letters_guessed,chances_left):
    print("---------------------")
    print(f"目标词语{get_word_progress(secret_word, letters_guessed)},还有{chances_left}次猜测机会")
    print(f"剩余可猜测字母：{get_available_letters(letters_guessed)}")
    print("请进行猜测：")
    guess=input()
    if guess=="quit":
        exit()
    if not guess.isalpha() and len(guess)!=1:
        print("无效输入！")
        return secret_word, letters_guessed,chances_left
    else:
        guess=guess.lower()
        if guess in letters_guessed:
            print("重复猜测！")
            return secret_word, letters_guessed,chances_left
        else:
            letters_guessed.append(guess)
            if guess not in list(secret_word):
                if guess in list(['a','e','i','o','u']):
                    if chances_left==1:
                        return secret_word, letters_guessed,0
                    else:
                        chances_left-=2
                        print(f"元音猜测错误，剩余{chances_left}次机会")
                        return secret_word, letters_guessed,chances_left
                else:
                    chances_left-=1
                    print(f"辅音猜测错误，剩余{chances_left}次机会")
                    return secret_word, letters_guessed,chances_left
            else:
                print(f"猜测成功！")
                return secret_word, letters_guessed,chances_left

while chances_left>0 and not has_player_won(secret_word, letters_guessed):
    secret_word, letters_guessed,chances_left=round_start(secret_word, letters_guessed,chances_left)
print("---------------------")
if has_player_won(secret_word, letters_guessed):
    print(f"游戏结束，你获胜了！你的分数是{chances_left+4*one_time_letters+3*len(secret_word)}")
else:
    print("游戏结束，你失败了！")
print(f"答案是{secret_word}")
    
