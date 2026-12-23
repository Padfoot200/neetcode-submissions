class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2 != 0:
            return False
        else:
            check_stack=[]
            for i,bracket in enumerate(s):
                if bracket in ["[",'{','(']:
                    check_stack.append(bracket)
                else:
                    match bracket:
                        case ']':
                            if(len(check_stack)==0):
                                return False
                            popped_bracket= check_stack.pop()
                            if popped_bracket != '[':
                                return False
                        case '}':
                            if(len(check_stack)==0):
                                return False
                            popped_bracket= check_stack.pop()
                            if popped_bracket != '{':
                                return False
                        case ')':
                            if(len(check_stack)==0):
                                return False
                            popped_bracket= check_stack.pop()
                            if popped_bracket != '(':
                                return False
            if(len(check_stack)!=0):
                return False
            return True