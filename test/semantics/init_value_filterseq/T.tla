---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
S == {<<0>>, <<1>>}
O(p) == {<<p>>, <<p + 1>>}
SS == {{<<0>>, <<1>>}, {<<0>>}}
K == <<0>>
Init == x \in {i \in {SubSeq(<<1, 2>>, 1, 1), <<3>>} : TRUE}
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
