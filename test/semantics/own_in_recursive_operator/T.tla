---- MODULE T ----
\* An operator that uses itself reads a', which is a variable of its own in the ENABLED. Its value is not that of x' % 2.
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<1>>
Next == \/ x < 6 /\ x' = x + 1 /\ q' = IF Len(q) < 3 THEN Append(q, x) ELSE <<x, 1>>
        \/ x = 6 /\ x' = 0 /\ q' = <<1>>
vars == <<x, q>>
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A == INSTANCE Abs WITH a <- x % 2, b <- q
Prop == A!P
====
