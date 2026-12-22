---- MODULE T ----
EXTENDS Naturals
\* A record of constants that cannot be worked out. TLC never looks at it, and the search for shapes does twice.
VARIABLE x
Never == \E y \in {x} : y > 5
Next == x' = IF Never THEN [a |-> 1 \div 0, b |-> 2].b ELSE (x + 1) % 4
Init == x = 0
====
