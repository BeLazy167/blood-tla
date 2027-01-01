---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = IF x = 5 THEN 4 \div (-2) ELSE (x + 1) % 5
====
