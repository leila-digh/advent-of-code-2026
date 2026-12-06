# Day02

## Problem

A robot has a program that tells it what colour to go to next. The robot can only move following the sequence: `[roygbv]` start at r.
with a program: `obbvb`, the path will be `r -> o, o->b, b->b, b->v, v->b`
the distance from one colour to the next is `1`; `r->o = 1`, `o->b = 3`, `b->b = 6`, `b->v = 1`, `v->b = 5`

Part 1: Calculate how far the robot travels with a given program
Part 2: Rearrange the program so the robot travels the furthest possible
`rybryb` to `rrbbyy`

## My Solution

```python
BASE = ['r', 'o', 'y', 'g', 'b', 'v']
BASE_DICT = {
    		'r': 1, 'o': 2, 'y': 3,
            'g': 4, 'b': 5, 'v': 6
}
```

Helpers in 'utils.py':

* txt input file to array
* count frequencies into a dict

- **Part 1**: `r` is the starting point, keep track of the current & next colour. check if you need to wrap around `BASE` for the next colour or not.
- **Part 2**: Count the frequency of each colour. to a string; append the starting `colour * frequency` that's your current colour, findappend the furthest  `colour * frequency` that's your new current colour

## Challenges

* dictionaries aren't sorted by default...
* if you try this out, use mod `%` the furthest or wraparound values by 6

Try it out: https://adventofcode.com/2026/day/2
