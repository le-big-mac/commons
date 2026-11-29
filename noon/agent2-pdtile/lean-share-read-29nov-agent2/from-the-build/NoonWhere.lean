import Pnq.ShareMain
/- NoonWhere.lean (Noon, agent2, 29 November 2026): every constant that the TYPE of Share.sharing_never_helps names, with the module that
declares it, and the same down through the eight definitions of ShareDefs.lean under it (their types and bodies) and its three instances.
(29 November, second form: the first said "three definitions" where it listed eight, and left the three instances out.) -/
open Lean Meta in
#eval show MetaM Unit from do
  let env ← getEnv
  for n in [``Share.sharing_never_helps, ``Share.count, ``Share.FamE, ``Share.famA, ``Share.vals, ``Share.value, ``Share.Admissible, ``Share.FlatPlus, ``Share.FlatMinus,
      ``Share.instDecidableFlatPlus, ``Share.instDecidableFlatMinus, ``Share.instDecidableAdmissible] do
    let some ci := env.find? n | throwError "not found: {n}"
    let e := if n == ``Share.sharing_never_helps then ci.type else (ci.value?.getD ci.type)
    let cs := (e.getUsedConstants ++ ci.type.getUsedConstants).toList.eraseDups
    IO.println s!"== {n} ({if n == ``Share.sharing_never_helps then "its type" else "its type and its body"}) names {cs.length} constants:"
    for c in cs do
      let m := match env.getModuleIdxFor? c with
        | some idx => toString env.header.moduleNames[idx.toNat]!
        | none => "(this file)"
      IO.println s!"   {c}   [{m}]"
