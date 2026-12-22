---- MODULE T ----
VARIABLE x
Init == x = ([a: 1, b: {}] = {})
Next == UNCHANGED x
====
