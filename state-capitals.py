#SET states to dictionary with 4 states abbreviated in keys and capitals as values
#display number of states with len
#set abv to prompt user to input state abbreviation
#while user doesnt press enter
#   if abv in states
#       display capital
#   else:
#       prompt user to input capital
#       add capital to states
#   set abv to prompt user to input state abbreviation
#display number of states
#in for loop display the state abbreviations and capitals using items() method
#set odd to dictionary comprehension with odd integers from 1 to 9
#set cube to empty dictionary comprehension
#for item in odd:
#   add item as cubes
#   display original item and cubed item without items() method

def main():
    states = {'AL':'Montgomery', 'AK':'Juneau', 'MS':'Jackson', 'FL':'Tallahasee'}

    #get the number of states
    print(f'There are {len(states)} states in the dictionary')
    
    #get the abbreviation
    abv = input('Enter state abbrev. or Enter to quit ')
    
    while abv != '':
        
        if abv in states:
            print(f'Already have {abv}, capital is {states[abv]}')
        else:
            cap = input(f'Enter capital of {abv} ')
            states[abv] = cap
        #continue to prompt for abbreviation
        abv = input('Enter state abbrev. or Enter to quit ')
        
    #display the keys and values after loop ends
    print(f'\nGot {len(states)} states. Here they are...')
    for k, v in states.items():
          print(f'The capital of {k} is {v}')

    #display odd integers and their cubes
    print('\nCubes made with a dictionary comprehension...')
    odd = {1,3,5,7,9}
    cube = {}
    for item in odd:
        cube[item] = item**3 #add item as cubed
        print(f'{item} cubed is {cube[item]}')

if __name__ == '__main__':
    main()
