---- MODULE T ----
EXTENDS Integers
VARIABLE x
vars == x
A == INSTANCE Abs WITH a <- x
Init == A!Init
Next == A!Next
Spec == Init /\ [][Next]_vars /\ A!Fair
Prop == []<>(x = 1)
====
