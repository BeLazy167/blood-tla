---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Low == INSTANCE Counter WITH n <- x, Max <- 3
High(m) == INSTANCE Counter WITH n <- y, Max <- m
Init == Low!Start /\ High(2)!Start
Next == \/ Low!Step /\ UNCHANGED y
        \/ High(2)!Step /\ UNCHANGED x
Inv == Low!Bounded /\ High(2)!Bounded
====
