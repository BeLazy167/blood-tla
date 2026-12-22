---- MODULE T ----
VARIABLES x, y
Init == x = 0 /\ y = 0
Pair(a,b) == <<a,b>>
Next == UNCHANGED Pair(x,y)
Inv == x = y
====
