from logging.config import ConvertingList

# command line arguements
import sys
# output file format
import json
# import search patterns
import re

from Token import *

# CPL Project Deliverable 1
# Scl Scanner



# Group Members: Jack Lusk, Zachary Gray, Nick Constantine


# take a line and convert into constituent tokens
def lineToken(sclLine):
    tokens = []
    tokenPointer = ""
    multiLineComment = False
    stringLiteral = False

    # find all valid token regex formats for comparison. This avoids having to create multiple special conditions for certain character sequences through formatting rules
    # | acts as an OR, treating the expression before and after it as a match
    # taken as string literal for re
    regex = r'("[^"]*"|\'[^\']*\')|(/\*.*?\*/)|(//.*)|(\b(import|implementations|function|main|is|variables|define|of|begin|display|set|input|if|then|else|endif|not|greater|or|equal|return)\b)|([a-zA-Z_]\w*)|(\d+(\.\d+)?)|(:|\.|:|,|/|=|>|\*|\)|\()'

    # move through the line creating an iterator list of valid token objects
    validTokenHits = re.finditer(regex, sclLine)

    for hit in validTokenHits:
        # returns the full string of just the current token
        potentialToken = hit.group(0)
        # discard whitespace
        if potentialToken.strip() == "":
            continue
        # discard scl comment indicator (.strip for whitespace)
        # removes everything to the right of comment
        if "//" in potentialToken:
            potentialToken = potentialToken.split("//")[0].strip()
        # add token to list
        tokens.append(potentialToken)

    # return tokens from the line
    return tokens


# read file in and prepare lines for token conversion
def filePrep(name):
    try:
        # attempt to get file in read mode
        sclFile = open(name, 'r')
    except:
        # Exit with command line error
        print("Could not read in file")
        exit(2)

    multiLineComment = False
    lines = []

    # check for optional multi line comment tag
    for line in sclFile:
        if 'description' in line:
            multiLineComment = True

        if multiLineComment:
            # end comment if end character is in line
            if '*/' in line:
                multiLineComment = False
            continue
        else:
            # ignore comment
            if line.startswith("/*"):
                continue

            tokenLine = lineToken(line)

            # Extra check for empty tokens
            tokenLine = [token for token in tokenLine if token.strip() != '']

            # check that the line is not empty
            if tokenLine:
                lines.append(tokenLine)

    # return tokens for all lines in the file (not categorized)
    return lines


#identifier variables
identifierList = {}
iterator = 201

# Identify the qualities of the tokens
def labelToken(token):

    # Allow the iterator to reach inside the method
    global iterator

    # check keywords first: keywords are specific letter sequences
    if token in allTokens["keywords"]:
        return { "ID": allTokens["keywords"][str(token)], "Token Type": "Keyword","Value": token}

    # now that we have checked for all keywords, we can check indentifiers, essentially variable names
    elif re.match(r'^[a-zA-Z_]\w*$', token):
        # Now we must assign the identifier token a unique ID and call that ID whenver it occurs
        # We can do this by remebering which identifiers have occured and storing them
        if token in identifierList:
            # The identifier already exists, so use the same ID
            return { "ID": identifierList[token], "Token Type": "Identifier", "Value": token}
        # New identifier. Store it in the list and give it a unique ID
        result = { "ID": iterator,"Token Type": "Identifier", "Value": token}
        identifierList[token] = iterator
        iterator += 1
        return result

        # Check for numeric literals, or numbers
    elif re.match(r'^[0-9]+(\.[0-9]+)?$', token):
        return {"ID": allTokens["NumericLiteral"]["NumericLiteral"], "Token Type": "NumericLiteral", "Value": token}

    # Strip formatting from String literals and check them
    elif token.startswith('"') or token.startswith("'"):
        bare_token = token[1:-1].replace('\\"', '"').replace("\\'", "'").replace("\\/", "/")
        return {"ID": allTokens["StringLiteral"]["StringLiteral"], "Token Type": "StringLiteral",  "Value": bare_token}

    # Check for colons
    elif token == ":":
        return {"ID": 603, "Token Type": "Declare Variable", "Value": token}

    # Check special operators with multiple functions
    elif token in [","]:
        return { "ID": 101, "Token Type": "Operator","Value": token}

    elif token in ["="]:
        return {"ID": 101, "Token Type": "Operator", "Value": token}

    # Check operators, which perform some kind of oepration
    elif token in allTokens["operators"]:
        return {"ID": allTokens["operators"][str(token)], "Token Type": "Operator", "Value": token}

    # If none of the above conditions match, treat it as an "UNKNOWN" token
    return {"ID": 999, "Token Type": "unidentified token", "Value": token}




# Main - takes scl file from command prompt, read tokens, and generate json
# runs current script directly as main program
if __name__ == '__main__':
    sysArgv = sys.argv
    tokenList = filePrep(sysArgv[1])

    # Formatting for json
    finalDict = {}
    completeTokenList = []

    for tokenLine in tokenList:
        for token in tokenLine:
            # assign the token its ID, type, and value
            labelledToken = labelToken(token)
            completedToken = Token(labelledToken["ID"], labelledToken["Token Type"], labelledToken["Value"])

            # Finally, append the token to the final list and print an output message
            completeTokenList.append(completedToken)
            print("New Token Scanned: ", completedToken.getData())

        completedToken = Token(998, 'End of Statement', 'EOS')
        completeTokenList.append(completedToken)
        print("New Token Scanned: ", completedToken.getData())

    # Add tokens to the dictionary for the output json
    counter = 0
    for Token in completeTokenList:

        tokenInfo = Token.getData()
        tokenDict = {
            "ID": tokenInfo[0],
            "Token Type": tokenInfo[1],
            "Value": tokenInfo[2]
        }
        finalDict["Token " + str(counter)] = tokenDict
        counter = counter + 1



    counter = 0
    for Token in completeTokenList:
        tokenInfo = Token.getData()
        tokenData = ["ID", tokenInfo[0], "Token Type", tokenInfo[1], "Value", tokenInfo[2]]
        list = ConvertingList(tokenData)
        tokenString =  "Token " + str(counter)

    # Write the final json file using finalDict
    json_dict = json.dumps(finalDict, indent=2)
    with open('OutputTokens.json', 'w') as g:
        g.write(json_dict)