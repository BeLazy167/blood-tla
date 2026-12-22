---- MODULE T ----
EXTENDS Integers
VARIABLE f
\* One variable whose shape takes a word of the state for each argument
Init == f = [i \in 0..11 |-> i..(i + 39)]
Next == \E i \in 0..2 : f[i] # {} /\ f' = [f EXCEPT ![i] = {}, ![i + 9] = @ \ {i + 20}]
Inv == f[0] # {} \/ f[1] # {} \/ f[9] # {}
====
