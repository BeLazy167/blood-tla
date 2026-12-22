---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
S == {<<0>>, <<1>>}
O(p) == {<<p>>, <<p + 1>>}
SS == {{<<0>>, <<1>>}, {<<0>>}}
K == <<0>>
Init == x \in {IF i = 0 THEN <<i>> ELSE <<1>> : i \in 0..1}
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
