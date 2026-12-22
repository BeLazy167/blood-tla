---- MODULE T ----
\* Sets of new strings, where the order in a set is that of the making of its members.
EXTENDS Naturals, TLC
VARIABLES x, y
Late == {ToString(s) : s \in SUBSET {1}}
F == [s \in SUBSET {1} |-> {ToString(<<s>>)} \cup Late]
Init == x = "{1}" /\ y = CHOOSE t \in Late : TRUE
Next == x' = (CHOOSE t \in F[{1}] : t # x) /\ y' = CHOOSE t \in {"z", ToString(<<x>>)} : TRUE
Inv == TRUE
====
