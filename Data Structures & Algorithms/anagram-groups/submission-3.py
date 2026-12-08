class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        #all_anas = {}

        #for word in strs:
        #    temp = ''.join(sorted(word))

        #    if temp not in all_anas:
                #Add sorted word as a key with an empty list
        #        all_anas[temp] = []
            #Add current word to the list
        #    all_anas[temp].append(word)

        #ret_lst = []

        #for k,v in all_anas.items():
        #    ret_lst.append(v)
        
        #return ret_lst */


        # Create a frequency array for each word with the count of letters to the ord('a') position
        # Convert to tuple and use as a key to the dictionary
        # Use values in the dictionary 


        all_ans = {}

        for word in strs:
            freq_arr = [0]*26 

            for letter in word:
                freq_arr[ord(letter) - ord('a')] = freq_arr[ord(letter) - ord('a')] + 1
            
            if tuple(freq_arr) not in all_ans:
                #Add this tuple to the dict
                all_ans[tuple(freq_arr)] = []
            all_ans[tuple(freq_arr)].append(word)
        
        ret = []
        for key, value in all_ans.items():
            ret.append(value)
        return ret

    












        all_anas = {}

        for word in strs:
            #Create a freq array for the word
            freq_arr = [0]*26

            for char in word:
                freq_arr[ord(char)-ord('a')] = freq_arr[ord(char)-ord('a')] + 1
            
            freq_arr = tuple(freq_arr)

            if freq_arr not in all_anas:
                #If not in hashmap create an empty list with freq_arr as key
                all_anas[freq_arr] = []

            #Add current word to the list
            all_anas[freq_arr].append(word)

        ret_lst = []
        for k,v in all_anas.items():
            ret_lst.append(v)
        
        return ret_lst
        

        