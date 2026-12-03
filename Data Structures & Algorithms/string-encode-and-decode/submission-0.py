import string
import random
class Solution:
    def __init__(self):
        self.group={}

    def encode(self, strs: List[str]) -> str:
        code=string.ascii_letters+string.digits
        passkey=''.join(random.choices(code,k=7))
        while passkey in self.group:
            passkey=''.join(random.choices(code,k=7))
        self.group[passkey]=strs
        return passkey
    def decode(self, s: str) -> List[str]:
        if s in self.group:
            return self.group[s]