---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
vars == x
A == INSTANCE Abs WITH a <- x % 2
Spec == Init /\ [][Next]_vars /\ A!Fair
Prop == []<>(x = 3)
====
