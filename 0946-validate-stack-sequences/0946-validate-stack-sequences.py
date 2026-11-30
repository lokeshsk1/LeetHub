class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        

        st = []

        for i in pushed:

            st.append(i)

            while st and st[-1] == popped[0]:
                st.pop()
                popped.pop(0)
        
        print(st)
        return not st
            
            