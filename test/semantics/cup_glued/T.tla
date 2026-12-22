---- MODULE T ----
VARIABLE x
S == {1}
Tt == {2}
Init == x = 0
Next == UNCHANGED x
Inv == S\cupTt = {1, 2}
====
