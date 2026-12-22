---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == (x' = 1 - x /\ y' = y) \/ (y' = 1 - y /\ x' = x)
vars == <<x, y>>
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A == INSTANCE Abs WITH a <- y, b <- x
Prop == A!Spec
====
