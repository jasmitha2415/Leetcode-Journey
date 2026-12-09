class Solution(object):
    def frequencySort(self, s):
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        sorted_keys=sorted(freq,key=freq.get,reverse=True)
        result=""
        for ch in sorted_keys:
            result += ch*freq[ch]
        return result
