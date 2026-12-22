---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, y
Init == x = [i \in {} |-> 1] /\ y = 0
Next == y < 4 /\ y' = y + 1 /\ x' = IF y = 2 THEN [a |-> 1] ELSE IF y = 3 THEN [i \in {} |-> 2] ELSE [x EXCEPT !["a"] = 1]
Inv == y /= 3 \/ [x EXCEPT !["b"] = 1] = <<>>
\* With an ALIAS the text of the trace is compared: TLC cannot read this function back from <<>>
Shown == [x |-> x, y |-> y]
====
