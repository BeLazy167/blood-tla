---- MODULE T ----
VARIABLE x
Init == x = [<<>> EXCEPT !["a"] = 5]
Next == UNCHANGED x
====
