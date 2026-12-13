from functools import cmp_to_key
import random
from . import Stream

def main():
    """
    Main driver that runs when this file is executed by Python interpreter.
    """
    run_choice = 1
    #
    run_choices = {
        1:  "Challenge 1, Data streams in Python, run the first example",
        2:  "Challenge 2, complete map() function",
        3:  "Challenge 3, complete reduce() function",
        31: "Challenge 3.1, example RAYCOX",
        4:  "Challenge 4, complete sort() function",
        41: "Challenge 4.1, len-alpha comperator",
        42: "Challenge 4.2, tuple output: ('Cox', 'Xoc', 3)",
        5:  "Challenge 5, Pipeline for product codes",
        51: "Challenge 5.1, even digit codes"
    }

    names = ['Gonzalez', 'Gill', 'Hardin', 'Richardson', 'Buckner', 'Marquez',
        'Howe', 'Ray', 'Navarro', 'Talley', 'Bernard', 'Gomez', 'Hamilton',
        'Case', 'Petty', 'Lott', 'Casey', 'Hall', 'Pena', 'Witt', 'Joyner',
        'Raymond', 'Crane', 'Hendricks', 'Vance', 'Cleveland', 'Duncan', 'Soto',
        'Brock', 'Graham', 'Nielsen', 'Rutledge', 'Strong', 'Cox']


    if run_choice == 1:
        # Challenge 1, Data streams in Python, run the first example
        result = Stream(names).source() \
            .filter(lambda n : len(n) == 4) \
            .print() \
            .count()
        #
        print(f'found {result} names with 4 letters.')

    if run_choice == 2:
        # Challenge 2, complete map() function
        # to map names to name lengths for the first 8 names
        # 
        print(f'complete.')

    if run_choice == 3:
        # Challenge 3, complete reduce() function
        # to compound all name lengths to a single result
        # 
        result = 0  # complete
        print(f'compound number of letters in names is: {result}.')

    if run_choice == 31:
        # Challenge 3.1, example RAYCOX
        # compound single string of all n-letter names
        n = 3
        result = 0  # complete
        print(f'compounded {n}-letter names: {result}.')

    if run_choice == 4:
        # Challenge 4, complete sort() function
        # 
        print(f'complete.')

    if run_choice == 41:
        # Challenge 4.1, len-alpha comperator
        # 
        print(f'complete.')

    if run_choice == 42:
        # Challenge 4.2, tuple output: ('Cox', 'Xoc', 3)
        result = 0  # complete
        print(f'\\\\\n{result} odd-length names found.')

    if run_choice == 5:
        # Challenge 5, Pipeline for product codes
        #
        # 
        print(f'complete.')

    if run_choice == 51:
        # Challenge 5.1, even digit codes
        #
        # 
        print(f'complete.')
