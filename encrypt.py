import random

def encode(data):
    """This is the encryption algorithm. It does the following to text :
    1) Replaces all spaces with ± (241) and all line breaks with ≈ (247)
    2) Change each character's number by subtracting a randomised number between 2 and 8( The Key)
    3) Reverse the text
    4) Disguise the key by converting it into a,b,c... and append it onto the text
    5) Add a random amount of letters/numbers/symbols between 2 and 8 at the end and call this the SealNumber
    6) Disguise SealNumber by converting to a,b,c... and add to the beginning of the text    
    """
    if not data:
        raise SyntaxError # ensures that user does not enter 0 text
    dataList=[]
    key = random.randint(2,8) # key chosen
    for i in data:      
        """
        This For statement converts data to a list since it is easier to manipulate. At the same time it
        changes the character number of each character and replaces the spaces and line breaks, effectively
        doing steps 1 and 2 at once
        """

        if i == " ":
            dataList.append("±") 
        elif i == "\n":
            dataList.append("≈")
        else :
            dataList.append(chr(ord(i)-key))
            
    # Now dataList contains partially encrypted text. Text is now reversed:
    
    dataList = dataList[::-1]
    
    match key: #Key is disguised and entered
        case 2:
            dataList.append("a")
        case 3:
            dataList.append("b")
        case 4:
            dataList.append("c")
        case 5:
            dataList.append("d")
        case 6:
            dataList.append("e")
        case 7:
            dataList.append("f")
        case 8:
            dataList.append("g")
    
    sealNum = random.randint(2,8) #Seal Number now chosen and a list of random characters created 40
    randomCharacters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
                 "u", "v", "w", "x", "y", "z","1","2","3","4","5","6","7","8","9","0","!","(",")","^"]
    
    for i in range(0,sealNum):
        dataList.append(randomCharacters[random.randint(0,39)]) #Random amount of Characters are added
        
    match sealNum: #SealNum is disguised and entered
        case 2:
            dataList.insert(0,"a")
        case 3:
            dataList.insert(0,"b")
        case 4:
            dataList.insert(0,"c")
        case 5:
            dataList.insert(0,"d")
        case 6:
            dataList.insert(0,"e")
        case 7:
            dataList.insert(0,"f")
        case 8:
            dataList.insert(0,"g")
            
    """print(dataList)  #these 2 lines were used to debug code
    print(f"Key : {key} Seal Number : {sealNum}")"""
        
    code=""
    for i in dataList: # Data converted back to string and submitted back
        code += i
    return code
        
def decode(code):
    """This is the decryption algorithm. It is designed to decrypt code which has undergone the following changes :
    1) Replaces all spaces with ± (241) and all line breaks with ≈ (247)
    2) Change each character's number by subtracting a randomised number between 2 and 8( The Key)
    3) Reverse the text
    4) Disguise the key by converting it into a,b,c... and append it onto the text
    5) Add a random amount of letters/numbers/symbols between 2 and 8 at the end and call this the SealNumber
    6) Disguise SealNumber by converting to a,b,c... and add to the beginning of the text    
    """
    if not code:
        raise SyntaxError # ensures that data us 
     
    codeList=[]
    for i in code:
        codeList.append(i)  #Converts code to a list
    
    match codeList[0]: #fetches the sealNum from the code
        case "a":
            seal = 2
        case "b":
            seal = 3
        case "c":
            seal = 4
        case "d":
            seal = 5
        case "e":
            seal = 6
        case "f":
            seal = 7
        case "g":
            seal = 8   
    
            
    codeList.pop(0)    #Removes the sealNum's disguise
    
    #This try except loop was added during testing
    try:
        for i in range(0,seal): #Removes the extra characters at the end
            codeList.pop()
    except UnboundLocalError:
        return "Error, invalid Input"
        
    #print(f"codeList[-1] : {codeList[-1]}")    #This was used to debug code
    
    match codeList[-1]: #fetched the key from the code
        case "a":
            key = 2
        case "b":
            key = 3
        case "c":
            key = 4
        case "d":
            key = 5
        case "e":
            key = 6
        case "f":
            key = 7
        case "g":
            key = 8 
    
    codeList.pop() #Removes the key's disguise
    
    codeList=codeList[::-1] #reverses the code
    
    data=""
   
    for i in codeList:    #Code is converted to string
        if i == "±":      #Simultaneously decrypted fully
            data += " "
        elif i == "≈":
            data += "\n"
        else:
            data += chr(ord(i)+key)
    
    return data
            
data = encode("SAFE")

# print(data)


