
Bracket_Dict = {
    '(':')',
    '{':'}',
    '[':']'
}
import os
def isBalanced(text):
        
    empty_st = []

    for k in text:
        if k in Bracket_Dict:
            empty_st.append(k)
        else:
            if empty_st and k == Bracket_Dict.get(empty_st.pop()):
                continue
            return False
    if len(empty_st) == 0:
        return True

def isDir(path):
    print(os.stat(path))
    return False
    

if __name__ == "__main__":
    balance = "()("
    print("The ",balance)
    print(isBalanced(balance))