
# Token class and list

class Token:
    def __init__(self, insertID, insertTokenType, insertValue):
        self.ID = insertID
        self.tokenType = insertTokenType
        self.value = insertValue

    def getData(self):
        return [self.ID, self.tokenType, self.value]

allTokens = {
    
# Token type ID details:
# Tokens 0-100 are keywords
# Tokens in 101-200 range are operators
# Tokens in 201-300 are identifiers
# Numeric Literals are 401
# String Literals are 501
# Seperator , is 601 and seperator . is 602
# Variable decleration colons are 603
# Unidentifiable tokens are 999
# End of line token is 998
    
    "keywords":{
        'import': 0,
        'main': 1,
        'implementations': 2,
        'function': 3,
        'return': 4,
        'type': 5,
        'is': 6,
        'variables': 7,
        'define': 8,
        'of': 9,
        'begin': 10,
        'display': 11,
        'set': 12,
        'exit': 13,
        'endfun': 14,
        'symbol': 15,
        'end': 16,
        'input': 17,
        'integer': 18,
        'double': 19,
        'float': 20,
        'char': 21,
        'num': 22,
        'boolean': 23,
        'structures': 24,
        'pointer': 25,
        'head': 26,
        'last': 27,
        'NULL': 28,
        'ChNode': 29,
        'using': 30,
        'reverse': 31,
        'array': 32,
        'continue': 33,
        'if': 34,
        'then': 35,
        'else': 36,
        'for': 37,
        'to': 38,
        'do': 39,
        'endfor': 40,
        'while': 41,
        'endwhile': 42,
        'call': 43,
        'constants': 44,
        'void': 45

    },

    "seperators": {
        ',': 601,
        '.': 602,
    },

    "operators": {
        '=': 101,
        '(': 102,
        ')': 103,
        '.': 104,
        'mod': 105 ,
        '+': 106,
        '-': 107,
        '*': 108,
        '/': 109,
        '^': 110,
        '>': 111,
        '<': 112,
    },

    "NumericLiteral":{
        'NumericLiteral': 401
    },

    "StringLiteral":{
        'StringLiteral': 501
    },

   
}

