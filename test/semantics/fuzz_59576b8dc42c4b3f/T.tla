------------------------------- MODULE T -------------------------------

EXTENDS Integers, Sequences, FiniteSets, TLC

VARIABLE
  (*
    @type: { field0: <<Set(Bool)>> };
  *)
  var0

VARIABLE
  (*
    @type: Int;
  *)
  step

(*
  @type: (() => Bool);
*)
Act1 == var0' = [field0 |-> <<{ TRUE, FALSE }>>]

(*
  @type: (() => Bool);
*)
Init ==
  var0
      \in DOMAIN (LET (*
        @type: (() => ({ field0: <<Set(Bool)>> } -> Int));
      *)
      LocalOp2 ==
        [
          terminalArg3 \in { [field0 |-> <<{TRUE}>>], [field0 |-> <<{FALSE}>>] } |->
            1
        ]
      IN
      [
        terminalArg4 \in { [field0 |-> <<{TRUE}>>], [field0 |-> <<{FALSE}>>] } |->
          1
      ])
    /\ step = 0

(*
  @type: (() => Bool);
*)
Next ==
  ((step < 5
        /\ (IF \A q5 \in { ((CHOOSE bound6 \in { TRUE, FALSE }: bound6) => FALSE),
          FALSE }:
          FALSE
        THEN var0' = [field0 |-> <<{ TRUE, FALSE }>>]
        ELSE var0' = [field0 |-> <<{ TRUE, FALSE }>>])
        /\ step' = step + 1))
    \/ UNCHANGED (<<var0, step>>)

(*
  @type: (() => Bool);
*)
Inv == step < <<<<1>>, <<2>>, <<3>>>>[step][1]

(*
  @type: (() => Bool);
*)
Fairness == TRUE

(*
  @type: (() => Bool);
*)
Spec == Init /\ []([Next]_(<<var0, step>>)) /\ Fairness

(*
  @type: (() => Bool);
*)
Prop == TRUE

(*
  @type: (() => Bool);
*)
Liveness == Fairness => Prop

================================================================================
