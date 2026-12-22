---- MODULE calls ----
\* Recursive operators: walked once for the same arguments and the same variables, and again when one of them differs.
EXTENDS Naturals
VARIABLES tree, root, other, sum, same
RECURSIVE Top(_), Sum(_)
Top(n) == IF tree[n] = 0 THEN n ELSE Top(tree[n])
Sum(S) == IF S = {} THEN 0 ELSE LET x == CHOOSE x \in S : TRUE IN x + Sum(S \ {x})
F[n \in 0..4] == IF n = 0 THEN 0 ELSE 1 + (F[n - 1] % 2)
Init == tree = [n \in 1..4 |-> 0] /\ root = 1 /\ other = 1 /\ sum = 0 /\ same = <<1, 1>>
Next == /\ \/ \E a, b \in 1..4 : Top(a) # Top(b) /\ tree' = [tree EXCEPT ![Top(a)] = Top(b)] /\ root' = Top(b)
           \/ tree' = [n \in 1..4 |-> 0] /\ root' = Top(root)
        /\ other' = 1 + (F[root] % 2)
        /\ sum' = Sum({root, Top(1)})
        /\ same' = <<Top(1), Top(root)>>
====
