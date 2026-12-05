# Day 01

## Problem
Find the 3 most common SKUs in the inventory and multiply them.
Part 2: do the same for the 3 *least* common.



## My Solution:

Helpers in 'utils.py':
- txt input file to array
- count frequencies into a dict
- multiply any number of values

- **Part 1**: Count the frequency of each element. Use a heap to keep a record of the most frequent items, pop the smallest when len(heap) > 3

- **Part 2**: Practically the same but, push negated frequencies (value*-1) so the least frequent elements remain when the 'smallest' numbers are popped.

If there is a tie on the most frequent elements, the one with the smaller SKU is popped first.

## Challenges

for my helper function to `product_of(*nums)`, the params are packed in a tuple so when i tried to pass an array, it became one element. i resolved that by unpacking the list when i call `product_of(*my_list)`

Try it out: https://adventofcode.com/2026/day/1