---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A(n) == INSTANCE Abs WITH a <- x % n, N <- n
Prop == \A n \in {2, 4} : A(n)!S /\ A(n)!E
====
