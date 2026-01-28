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
def polygonGuessingGame():
    while True:
        found = False
        selectedPolygon = input('Select a polygon by name. Available options range from 3 to 12 sides.').lower().strip()
        guess = ''
        correctGuess = ''
        for polygon in polygons:
            if selectedPolygon in polygon['name']:
                found = True
                correctGuess = (polygon['sides'] - 2) * 180
        if not found:
            print('Polygon not found. Try again')

        while guess != correctGuess:
            try:
                guess = int(input(f'Guess the total internal degrees of a {selectedPolygon}. ').lower().strip())
                if guess != correctGuess:
                    print('Incorrect.')
            except: 
                print('Error. Try again.')

        print('Yay. You are correct')
        break

polygonGuessingGame()