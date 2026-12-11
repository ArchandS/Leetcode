class Solution(object):
    def uniqueMorseRepresentations(self, words):
        morse = [
            ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..",
            ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.",
            "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
        ]
        seen = set()

        for word in words:
            code = "".join(morse[ord(ch) - ord("a")] for ch in word)
            seen.add(code)

        return len(seen)
        
        