import math

width = 100
height = 25

def draw_full_word_wave(word):
    word_len = len(word)
    
    for y in range(height):
        line = [" "] * width  # Create a list of spaces for the row
        
        # Move across the width in jumps of the word's length
        for x in range(0, width - word_len, word_len):
            # Calculate the wave height at this specific X position
            if word == 'supply':
                wave_y = int(height/2 + 8 * math.cos(0.2 * x))
            else:
                wave_y = int(height/2 - 8 * math.cos(0.2 * x))
            
            # If the current row (y) matches the wave height, place the word
            if y == wave_y:
                # Place each letter of the word into the line list
                for i in range(word_len):
                    line[x + i] = word[i]
        
        # Turn the list back into a string and print
        print("".join(line))

print('SUPPLY WAVE')
draw_full_word_wave('supply')

print('\n' + 'DEMAND WAVE')
draw_full_word_wave('demand')
