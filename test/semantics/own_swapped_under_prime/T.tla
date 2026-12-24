---- MODULE T ----
\* Two variables change their names in the instance. Inside the ENABLED each is one of its own, so x' there is not the y' of the spec.
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 1
Next == x' = (x + 1) % 4 /\ y' = (y * 2) % 5
vars == <<x, y>>
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A == INSTANCE Abs WITH x <- y, y <- x
Prop == A!P
====
