---- MODULE Leaf ----
EXTENDS Integers
CONSTANT k
VARIABLE u
Lv == (u + k) % 4
Ls == u' = Lv
Le == ENABLED Ls
Lo(a) == a % 3
====
