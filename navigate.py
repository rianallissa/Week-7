fileName = input("Enter the file name: ")

try:
    file = open(fileName, "r")
    lines = file.readLines()
    file.close()
except:
    print("Could not open the file.")
    lines = []

if len(lines) == 0:
    print("No lines to display.")

else:
    while True:
        print("The file has", len(lines), "lines.")
        userInput = input("Enter a line number (0 to quit): ")

        try:
            lineNumber = int(userInput)
        except:
            print("Please enter a number.")
            continue
        if lineNumber == 0:
             print("Goodbye!")
             break
        elif 1 <= lineNumber <= len(lines):
            print("Line", lineNumber, ":", lines[lineNumber - 1])
    
        else:
            print("That line number is not valid.")
    
