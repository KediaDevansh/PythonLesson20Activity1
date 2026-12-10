n=10
guess = input("Double loop at n = 10 checks n x n pairs. How Many?")
input("Formula: one calculation done. Press Enter To run")
steps = 1
print("Steps: ",steps," -> 0(1) - constant time steps never change")

input("Loop: One step per item. Press enter to run.")
steps = 0
for i in range(n):
    steps+=1
print("Steps: ",steps," -> 0(n) linear time steps increase with n")

input("Double Loop: Checks every pair .Press Enter to run")
steps = 0
for i in range(n):
    for j in range(n):
        steps+=1
print("Steps: ",steps," Your Guess: ",guess," -> 0(n^2) quadratic time")