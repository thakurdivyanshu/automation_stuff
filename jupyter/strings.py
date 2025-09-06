class Solution:
    def findWords(self):
        dict={'row1':'qwertyuio',
               'row2':'asdfghjkl',
               'row3':'zxcvbnm'   
            }
        ans=[]
        print(1)
        words=['Alaska']
        for word in words:
            for k,v in dict.items():
                flag=True
                for letters in word:
                    if letters not in v:
                        flag=False
                        break
                if flag==True:
                    ans.append(word)
                    break
        print(ans)
def main():
    s=Solution()
    s.findWords()