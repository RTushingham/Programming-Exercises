
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        text1_char_to_indexes = []
        for i in range( ord( 'z' ) + 1 - ord( 'a' ) ) :
            text1_char_to_indexes.append( [] )

        for index, char in enumerate( text1 ) :
            text1_char_to_indexes[ ord( char ) - ord( 'a' ) ].append( index )

        # this maps the ending index of subsequence in test1 with the length
        text1_subsequence_candidates = [ 0 ] * len( text1 )

        for char in text2:
            for text1_index in reversed( text1_char_to_indexes[ ord( char ) - ord( 'a' ) ] ):
                prev_lens = text1_subsequence_candidates[ 0 : text1_index ]
                prev_lens.append( 0 )
                text1_subsequence_candidates[ text1_index ] = max( prev_lens ) + 1

        return max( text1_subsequence_candidates )


import unittest

class TestLCS(unittest.TestCase):

    def test(self):
        solution = Solution()
        
        text1 = "abcde"
        text2 = "abc"
        expected = 3
        self.assertEqual( solution.longestCommonSubsequence( text1, text2 ), expected )
        
        text1 = "abcde"
        text2 = "abfc"
        expected = 3
        self.assertEqual( solution.longestCommonSubsequence( text1, text2 ), expected )
        
        text1 = "abc"
        text2 = "abc"
        expected = 3
        self.assertEqual( solution.longestCommonSubsequence( text1, text2 ), expected )
        
        text1 = "abc"
        text2 = "def"
        expected = 0
        self.assertEqual( solution.longestCommonSubsequence( text1, text2 ), expected )
        
        text1 = "abcde"
        text2 = "ace"
        expected = 3
        self.assertEqual( solution.longestCommonSubsequence( text1, text2 ), expected )
        
        text1 = "psnw"
        text2 = "vozsh"
        expected = 1
        self.assertEqual( solution.longestCommonSubsequence( text1, text2 ), expected )
        
        text1 = "bsbininm"
        text2 = "jmjkbkjkv"
        expected = 1
        self.assertEqual( solution.longestCommonSubsequence( text1, text2 ), expected )


if __name__ == "__main__":
    unittest.main()
