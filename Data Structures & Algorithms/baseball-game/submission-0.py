class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score_list=[]
        for index,op in enumerate(operations):
            if op not in ["+","C","D"]:
                score_list.append(int(op))
            elif(op=="+"):
                curr_len= len(score_list)
                score_list.append(score_list[curr_len-1]+score_list[curr_len-2])
            elif(op=="C"):
                score_list.pop()
            elif(op=="D"):
                curr_len= len(score_list)
                score_list.append(score_list[curr_len-1]*2)
        total= sum(score_list)
        return total

