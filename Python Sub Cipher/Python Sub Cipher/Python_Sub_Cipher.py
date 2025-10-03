#Andrew Stein
#3/23/2022
#The purpose of this program is to shift the message the user enters
strOutput = ""
bolloopcondition = True
thisdict = {
  "a": "b",
  "b": "c",
  "c": "d",
  "d": "e",
  "e": "f",
  "f": "g",
  "g": "h",
  "h": "i",
  "i": "j",
  "j": "k",
  "k": "l",
  "l": "m",
  "m": "n",
  "n": "o",
  "o": "p",
  "p": "q",
  "q": "r",
  "r": "s",
  "s": "t",
  "t": "u",
  "u": "v",
  "v": "w",
  "w": "x",
  "x": "y",
  "y": "z",
  "z": "a",
  " ": " "
  }
try:
    #Inputs
    strInput = str(input("Please enter a string of lowercase letters: "))
    intShiftAmount = int(input("Please enter the amount of letters you want to shift your message: "))
    #Validation and removale of first letter
    if intShiftAmount > 0:
        while strInput != "":
            chrShiftingVariable = strInput[0]
            if chrShiftingVariable != chrShiftingVariable.upper() or chrShiftingVariable == " ":
                strInput = strInput[1:]
                #Shifts the letter by what the user inputs
                for LoopCounter in range(intShiftAmount):
                    chrShiftingVariable = (thisdict[chrShiftingVariable])
                #Accumulater
                strOutput = strOutput + chrShiftingVariable
            else:
                bolloopcondition = False
                strInput = ""
        if bolloopcondition == True:
            print("Your message is " + strOutput)
        else:
            print("Please enter valid data")
    else:
        print("Please enter valid data")
except:
    print("Something went wrong; Make sure your data is valid")

#Input: String: apple   
#       Shift: 2
#Output: crrng
#
#Input: String: g fmnc wms bgblr rpylqjyrc gr zw fylb rfyrq ufyr amknsrcpq ypc dmp
#       Shift: 2
#Output: i hope you didnt translate it by hand thats what computers are for