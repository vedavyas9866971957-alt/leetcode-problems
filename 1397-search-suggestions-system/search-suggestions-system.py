class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        products.sort()
        ans = []
        left, right = 0, len(products) - 1

        for i, c in enumerate(searchWord):
            # Shrink left pointer until products[left] matches prefix[0..i]
            while left <= right and (len(products[left]) <= i or products[left][i] != c):
                left += 1
            
            # Shrink right pointer until products[right] matches prefix[0..i]
            while left <= right and (len(products[right]) <= i or products[right][i] != c):
                right -= 1

            # Take up to 3 words from the valid window
            ans.append(products[left : min(left + 3, right + 1)])

        return ans
