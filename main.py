# input is matrix? array of arrays of strings , A is your location, T is target, W is wall
# need to see how many targets we can hit - output will be int 
# need counter variable to keep track of what we hit
# will need to traverse the matrix to calculate the amount of hits -> nested loop?
# can only go up down left right , will hit T, W, or exit room ' ' ?
# looks like can do multiple throws in the room, but it stops once u hit a stop point
# need to loop through matrix from point A and see how many stop points u can hit
# so not looping through the whole matrix, can go from location point A to up down L and R
# maybe helper function to find index of A
# then use indices to go 4 movements 
# add to counter when stop
# return counter

def hittable_targets(room):
    hit_count = 0

    a_location = find_a_index(room)
    

def find_a_index(room):
    for row_index, row in enumerate(room):
        for c_index, column in enumerate(row):
            if column == 'A':
                return (row_index, c_index)



room1 = [
    [' ', 'T', 'W', ' ', 'T'],
    ['T', ' ', ' ', ' ', ' '],
    [' ', 'A', ' ', 'T', 'T'],
    [' ', ' ', ' ', ' ', ' '],
    ['W', 'W', 'W', ' ', ' '],
    [' ', 'T', ' ', ' ', ' '],
]
# assert hittable_targets(room1) == 2

room2 = [
    [' ', 'T', ' ', ' '],
    ['T', 'A', 'T', ' '],
    [' ', 'T', ' ', ' '],
]
# assert hittable_targets(room2) == 4

room3 = [
    ['T', ' ', 'T'],
    [' ', 'A', ' '],
    ['T', ' ', 'T'],
    [' ', ' ', ' '],
]
# assert hittable_targets(room3) == 0

room4 = [
    ['T', 'A', ' ', 'W', ' ', 'T'],
]
# assert hittable_targets(room4) == 1

room5 = [
    ['A'],
]
# assert hittable_targets(room5) == 0

# print("All tests passed!")
# print("If time remains, discuss time & space complexity")

print(find_a_index(room1))