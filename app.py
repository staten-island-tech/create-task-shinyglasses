polygons = [
    {"name": "triangle", "sides": 3},
    {"name": "quadrilateral", "sides": 4},
    {"name": "pentagon", "sides": 5},
    {"name": "hexagon", "sides": 6},
    {"name": "heptagon", "sides": 7},
    {"name": "octagon", "sides": 8},
    {"name": "nonagon", "sides": 9},
    {"name": "decagon", "sides": 10},
    {"name": "hendecagon", "sides": 11},
    {"name": "dodecagon", "sides": 12}
]

def askQuestions(totalChances):
    while True:
        found = False
        selectedPolygon = input('Select a polygon by name. Available options range from 3 to 12 sides.').lower().strip()
        guess = ''
        correctGuess = None

        for polygon in polygons:
            if selectedPolygon == polygon['name']:
                found = True
                correctGuess = (polygon['sides'] - 2) * 180
        if not found:
            print('Polygon not found. Try again')
        chances = 0
        if found:
            while guess != correctGuess:
                chances += 1
                outOfChances = False
                if totalChances < chances:
                    print("You have run out of chances")
                    outOfChances = True
                    break
                try:
                    guess = int(input(f'Guess the total internal degrees of a {selectedPolygon}. ').lower().strip())
                    if guess != correctGuess:
                        print('Incorrect.')
                except: 
                    print('Error. Try again.')
            if outOfChances:
                break
            if guess == correctGuess:
                print('Yay. You are correct')
                break

def game():
    validChances = False
    while not validChances:
        chances = input('How many chances do you want?').strip()
        if chances.isdigit():
            intChances = int(chances)
            validChances = True

    askQuestions(intChances)

game()