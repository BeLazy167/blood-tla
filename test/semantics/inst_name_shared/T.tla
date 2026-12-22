---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = 1 - x /\ y' = y
vars == <<x, y>>
Spec == Init /\ [][Next]_vars
A == INSTANCE Abs WITH x <- y, z <- y
Prop == [](~A!Can(x))
====
