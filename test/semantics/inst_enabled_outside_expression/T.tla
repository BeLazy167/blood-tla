---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A == INSTANCE Abs WITH a <- x % 2
Prop == []<>(ENABLED A!Next)
====
