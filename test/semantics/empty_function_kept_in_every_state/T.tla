---- MODULE T ----
EXTENDS Integers
VARIABLES n, f
\* TLC lets EXCEPT try the argument "a" on this function, and refuses it for <<>>
Init == n \in 0..1 /\ f = [i \in {} |-> 0]
Next == n < 262 /\ n' \in {n, n + 1, n + 2} /\ f' = [f EXCEPT !["a"] = 1]
Inv == n # 261
\* With an ALIAS the text of the trace is compared: TLC cannot read this function back from <<>>
A == [n |-> n, f |-> f]
====
