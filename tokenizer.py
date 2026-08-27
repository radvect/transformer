class CharacterTokenizer:
    def __init__(self, text):
        self.text = text
        self.unique_symb = sorted(set(text))
        self.coding_structure = dict()
        self.decoding_structure = dict()
        for i in range(len(self.unique_symb)):
            self.coding_structure[self.unique_symb[i]] = i  
            self.decoding_structure[i] = self.unique_symb[i]
            

    def encode(self, text):
        encoded_text = []
        for i in range(len(text)):
            encoded_text.append(self.coding_structure[text[i]])
            
        return encoded_text
        

    def decode(self, ids):
        decoded_text = ""
        for i in ids: 
            decoded_text+=self.decoding_structure[i]
        return decoded_text
text = "hello world"

tokenizer = CharacterTokenizer(text)

ids = tokenizer.encode("hello")
print(ids)

decoded = tokenizer.decode(ids)
print(decoded)