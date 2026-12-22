---- MODULE Abs ----
EXTENDS Integers
VARIABLE c
Inner == INSTANCE Low WITH b <- c + 1
P == Inner!Fair
Q == [](ENABLED Inner!Act)
R == [](Inner!Can)
T == [](ENABLED (c' = 7 /\ Inner!Set))
====
