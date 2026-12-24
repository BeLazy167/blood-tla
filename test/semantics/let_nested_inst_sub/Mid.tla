---- MODULE Mid ----
EXTENDS Naturals
VARIABLE u
Op(b) ==
    LET Inner == INSTANCE Leaf WITH v <- <<u[1] + b, b * 2>>
    IN Inner!Read(3)
====
