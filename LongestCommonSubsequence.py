
class CharDict:
    def __init__( self, max_val: str = 'z', min_val: str = 'a', initial_value = None ) :
        def get_index( char: str ) :
            return ord( char ) - ord( min_val )

        self.get_index = get_index

        self.data = []
        for i in range( get_index( max_val ) + 1 ) :
            self.data.append( initial_value.copy() )

    def __getitem__( self, char: str ) :
        return self.data[ self.get_index( char ) ]

    def __setitem__( self, char: str, val ) :
        self.data[ self.get_index( char ) ] = val


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        text1_char_to_indexes = CharDict( 'z', 'a', [] )

        for index, char in enumerate( text1 ) :
            text1_char_to_indexes[ char ].append( index )

        # this maps the ending index of subsequence in test1 with the length
        text1_subsequence_candidates = [ 0 ] * len( text1 )

        for char in text2:
            for text1_index in reversed( text1_char_to_indexes[ char ] ):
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

"""
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        short_text = ""
        long_text = ""
        if len(text1) > len(text2):
            short_text = text2
            long_text = text1
        else:
            short_text = text1
            long_text = text2

        dp_grid = [0] * (len(short_text) + 1)

        for row in reversed(range(len(long_text))):
            prev = 0
            for col in reversed(range(len(short_text))):
                temp = prev
                prev = dp_grid[col]
                if short_text[col] == long_text[row]:
                    dp_grid[col] = 1 + temp
                else:
                    dp_grid[col] = max(dp_grid[col], dp_grid[col + 1])
                
        return dp_grid[0]
"""
