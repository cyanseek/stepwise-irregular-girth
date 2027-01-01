import Std

/-!
Distance certificate for the periodic strip on F_61.
Layer and label arithmetic is exposed explicitly. All finite checks reduce
in Lean's kernel. No precomputed endpoint masks are supplied.
-/

namespace GirthSix

set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

def labels (i : Int) : List Nat :=
  if i % 2 = 0 then [1,9,20,34,58] else [1,13,14,47,48,60]

/-- The two edge increments at a target vertex, for predecessors
    respectively one layer below and one layer above the target. -/
def weights (i : Int) : Nat × Nat :=
  if i % 2 = 0 then (57,60) else (1,4)

def back (t d : Nat) : Nat :=
  if t ≥ d then t-d else 61-d+t

theorem back_spec {d t : Nat} (hd : d < 61) (ht : t < 61) :
    back t d < 61 ∧ (back t d + d) % 61 = t := by
  unfold back
  split <;> omega

/-- Strip walks from (r,1,0), described by their final edge.
    The two adjacent layers have the same list of middle coordinates. -/
def Walk (r : Int) : Nat → Int → Nat → Nat → Prop
  | 0, i, x, t => i = r ∧ x = 1 ∧ t = 0
  | n+1, i, x, t =>
      x ∈ labels i ∧ t < 61 ∧
      ∃ y ∈ labels (i-1),
       Walk r n (i-1) y (back t ((weights i).1*x*y%61)) ∨
       Walk r n (i+1) y (back t ((weights i).2*x*y%61))

theorem labels_period (i : Int) : labels (i-1) = labels (i+1) := by
  unfold labels
  rw [show (i-1)%2 = (i+1)%2 by omega]

theorem one_label (i : Int) : 1 ∈ labels i := by
  unfold labels
  split <;> simp

theorem walk_bounds {r i : Int} {n x t : Nat} (w : Walk r n i x t) :
    (i-r).natAbs ≤ n ∧ ((n:Int)-(i-r))%2=0 := by
  induction n generalizing i x t with
  | zero => simp [Walk] at w; omega
  | succ n ih =>
    rw [Walk] at w
    obtain ⟨_,_,y,_,w | w⟩ := w <;> have := ih w <;> omega

def roll (m d : Nat) : Nat :=
  ((m <<< d) ||| ((m &&& (2^61-1)) >>> (61 - d))) &&& (2^61 - 1)

def union (f : Nat → Nat) : List Nat → Nat
  | [] => 0
  | y::ys => f y ||| union f ys

def advance (i : Int) (x : Nat) (L R : Nat → Nat) : Nat :=
  let w := weights i
  union (fun y => roll (L y) (w.1*x*y%61) ||| roll (R y) (w.2*x*y%61)) (labels (i-1))

def endpoints (r : Int) : Nat → Int → Nat → Nat
  | 0, i, x => if i = r ∧ x = 1 then 1 else 0
  | n+1, i, x => advance i x (endpoints r n (i-1)) (endpoints r n (i+1))

theorem roll_bit (m : Nat) {d t : Nat} (hd : d < 61) (ht : t < 61) :
    (roll m d).testBit t = m.testBit (back t d) := by
  simp only [roll, Nat.testBit_and, Nat.testBit_or, Nat.testBit_shiftRight,
    Nat.testBit_shiftLeft, Nat.testBit_two_pow_sub_one, back]
  by_cases h : t ≥ d
  · simp [h, ht, show ¬ (61-d+t < 61) by omega]
  · simp [h, ht, show 61-d+t < 61 by omega]

theorem union_bit (f : Nat → Nat) (t : Nat) (ys : List Nat) :
    (union f ys).testBit t = true ↔ ∃ y ∈ ys, (f y).testBit t = true := by
  induction ys with
  | nil => simp [union]
  | cons y ys ih => simp [union, Nat.testBit_or, ih]

theorem exact_walk (r i : Int) (n x t : Nat) (hx : x ∈ labels i) (ht : t < 61) :
    (endpoints r n i x).testBit t = true ↔ Walk r n i x t := by
  induction n generalizing i x t with
  | zero =>
    rw [endpoints, Walk]
    split
    · rename_i he
      cases t <;> simp [he, Nat.testBit_succ]
    · rename_i he
      simp
      grind
  | succ n ih =>
    rw [endpoints, Walk, advance, union_bit]
    simp only [hx, ht, true_and]
    apply exists_congr
    intro y
    apply and_congr_right
    intro hy
    rw [Nat.testBit_or, Bool.or_eq_true, roll_bit _ (by omega) ht, roll_bit _ (by omega) ht,
      ih _ _ _ hy (back_spec (by omega) ht).1,
      ih _ _ _ ((labels_period i) ▸ hy) (back_spec (by omega) ht).1]

def full (r h : Int) (n : Nat) : Bool :=
  (labels (r+h)).all fun x => endpoints r n (r+h) x == 2^61-1

theorem full_walk {r h : Int} {x t n : Nat} (hx : x ∈ labels (r+h)) (ht : t < 61)
    (hc : full r h n = true) : Walk r n (r+h) x t := by
  apply (exact_walk _ _ _ _ _ hx ht).mp
  have he := List.all_eq_true.mp hc x hx
  simp only [beq_iff_eq] at he
  rw [he, Nat.testBit_two_pow_sub_one]
  exact decide_eq_true ht

def offsets5 : List Int := [-5,-4,-3,-2,-1,0,1,2,3,4,5]

def ceiling (h : Int) : Nat :=
  if h.natAbs = 5 then 5 else
  if h.natAbs ≤ 2 then h.natAbs + 4 else h.natAbs + 2

theorem saturation_certificate :
    ([0,1] : List Int).all (fun r => offsets5.all (fun h => full r h (ceiling h))) = true := by
  decide +kernel

theorem local_walk {r h : Int} (hr : r = 0 ∨ r = 1) (hh : h.natAbs ≤ 5)
    {x t : Nat} (hx : x ∈ labels (r+h)) (ht : t < 61) :
    Walk r (ceiling h) (r+h) x t := by
  have hg := List.all_eq_true.mp saturation_certificate r (by simp [hr])
  exact full_walk hx ht (List.all_eq_true.mp hg h (by simp [offsets5]; omega))

theorem far_walk {r : Int} (hr : r = 0 ∨ r = 1) (n : Nat) (h : Int)
    (eq : h.natAbs = n+5) {x t : Nat} (hx : x ∈ labels (r+h)) (ht : t < 61) :
    Walk r (n+5) (r+h) x t := by
  induction n generalizing h x t with
  | zero =>
    have hw := local_walk hr (h := h) (by omega) hx ht
    rwa [show ceiling h = 0+5 by simp [ceiling, eq]] at hw
  | succ n ih =>
    rw [show n.succ + 5 = (n+5).succ by omega, Walk]
    refine ⟨hx, ht, 1, one_label _, ?_⟩
    by_cases hs : 0 ≤ h
    · left
      rw [show r+h-1 = r+(h-1) by omega]
      exact ih (h-1) (by omega) (one_label _) (back_spec (by omega) ht).1
    · right
      rw [show r+h+1 = r+(h+1) by omega]
      exact ih (h+1) (by omega) (one_label _) (back_spec (by omega) ht).1

/-- The exact local excess above the layer distance. -/
def defect (r h : Int) (x t : Nat) : Nat :=
  if h.natAbs ≥ 5 then 0
  else if (endpoints r h.natAbs (r+h) x).testBit t then 0
  else if (endpoints r (h.natAbs+2) (r+h) x).testBit t then 2
  else 4

def lengthAt (r h : Int) (x t : Nat) : Nat :=
  h.natAbs + defect r h x t

theorem shortest_strip {r h : Int} (hr : r = 0 ∨ r = 1)
    {x t : Nat} (hx : x ∈ labels (r+h)) (ht : t < 61) :
    Walk r (lengthAt r h x t) (r+h) x t ∧
    (∀ n, Walk r n (r+h) x t → lengthAt r h x t ≤ n) ∧
    lengthAt r h x t ≤ max h.natAbs 6 := by
  have lo := fun n (w : Walk r n (r+h) x t) => walk_bounds w
  unfold lengthAt defect
  split
  · rename_i hh
    have hw := far_walk hr (h.natAbs-5) h (by omega) hx ht
    rw [show h.natAbs - 5 + 5 = h.natAbs by omega] at hw
    exact ⟨hw, fun n w => by have := lo n w; omega, by omega⟩
  · rename_i hh
    have hw := local_walk hr (h:=h) (by omega) hx ht
    have he := fun n => exact_walk r (r+h) n x t hx ht
    split
    · rename_i hp
      exact ⟨(he _).mp hp, fun n w => by have := lo n w; omega, by omega⟩
    · rename_i hp
      have hmin : ∀ n, Walk r n (r+h) x t → h.natAbs+2 ≤ n := by
        intro n hw'
        have := lo n hw'
        by_cases hn : n = h.natAbs
        · subst n
          exact False.elim (hp ((he _).mpr hw'))
        · omega
      split
      · rename_i hq
        exact ⟨(he _).mp hq, hmin, by omega⟩
      · rename_i hq
        have hb : h.natAbs ≤ 2 := by
          by_cases hb : h.natAbs ≤ 2
          · exact hb
          · rw [show ceiling h = h.natAbs + 2 by simp [ceiling, hb, show h.natAbs ≠ 5 by omega]] at hw
            exact False.elim (hq ((he _).mpr hw))
        rw [show ceiling h = h.natAbs+4 by simp [ceiling,hb,show h.natAbs ≠ 5 by omega]] at hw
        refine ⟨hw, ?_, by omega⟩
        intro n hw'
        have := lo n hw'
        have := hmin n hw'
        by_cases hn : n = h.natAbs + 2
        · subst n
          exact False.elim (hq ((he _).mpr hw'))
        · omega

/-- Walks to the selected representative, allowing all other lifts.
    The functions X and T may be arbitrary off the selected layer,
    i.e. even more competitors are allowed than in a fixed twisted quotient. -/
def Projected (k : Nat) (r h : Int) (X T : Int → Nat) (n : Nat) : Prop :=
  ∃ m : Int, Walk r n (r+h+2*m*k) (X m) (T m)

theorem shortest_quotient {k : Nat} (hk : 5 ≤ k)
    {r h : Int} (hr : r = 0 ∨ r = 1) (hh : h.natAbs ≤ k)
    (X T : Int → Nat) (hx : X 0 ∈ labels (r+h)) (ht : T 0 < 61) :
    Projected k r h X T (lengthAt r h (X 0) (T 0)) ∧
    ∀ n, Projected k r h X T n → lengthAt r h (X 0) (T 0) ≤ n := by
  obtain ⟨wp,lo,hi⟩ := shortest_strip hr hx ht
  refine ⟨⟨0, by simpa using wp⟩, ?_⟩
  rintro n ⟨m,w⟩
  by_cases zm : m = 0
  · subst m
    apply lo
    simpa using w
  have hb := walk_bounds w
  by_cases hm : 0 < m
  · have : 2*(k:Int) ≤ 2*m*k :=
      Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    by_cases h5 : h.natAbs ≥ 5
    · simp [lengthAt, defect, h5]
      omega
    · omega
  · have : 2*m*k ≤ -(2: Int)*k :=
      Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    by_cases h5 : h.natAbs ≥ 5
    · simp [lengthAt, defect, h5]
      omega
    · omega

def charge (r h : Int) : Nat :=
  ((labels (r+h)).map fun x =>
    ((List.range 61).map fun t => lengthAt r h x t).sum).sum

def offsets : Nat → List Int
  | 0 => []
  | n+1 => (-(n:Int)) :: ((n:Int)+1) :: offsets n

def transmission (k : Nat) (r : Int) : Nat :=
  ((offsets k).map (charge r)).sum

theorem five_even : transmission 5 0 = 13350 := by decide +kernel
theorem five_odd : transmission 5 1 = 13349 := by decide +kernel


theorem mem_offsets {k : Nat} {h : Int} :
    h ∈ offsets k ↔ -(k:Int) < h ∧ h ≤ k := by
  induction k with
  | zero => simp [offsets]
  | succ k ih =>
    simp only [offsets, List.mem_cons, ih]
    omega

theorem unique_offsets (k : Nat) : (offsets k).Nodup := by
  induction k with
  | zero => exact .nil
  | succ k ih =>
    simp only [offsets, List.nodup_cons, List.mem_cons, mem_offsets, ih, and_true]
    omega

theorem tail_charge (r h : Int) (hh : 5 ≤ h.natAbs) :
    charge r h = (if (r+h)%2=0 then 305 else 366) * h.natAbs := by
  simp only [charge, lengthAt, defect, ite_eq_left hh, Nat.add_zero, List.map_const',
    List.sum_replicate_nat, List.length_range, labels]
  split <;> simp <;> omega

theorem next (k : Nat) (hk : 5 ≤ k) (r : Int) :
    transmission (k+1) r = transmission k r +
      (if (r-k)%2=0 then 305 else 366)*k +
      (if (r+k+1)%2=0 then 305 else 366)*(k+1) := by
  have ha : (-(k:Int)).natAbs = k := by omega
  have hb : ((k:Int)+1).natAbs = k+1 := by omega
  simp only [transmission, offsets, List.map_cons, List.sum_cons,
    tail_charge r (-(k:Int)) (by omega), tail_charge r (k+1) (by omega), ha, hb]
  rw [← Int.sub_eq_add_neg, ← Int.add_assoc]
  omega

theorem all_transmissions (k : Nat) (hk : 5 ≤ k) :
    transmission k 0 = 671*(k*k/2) + 4932 + 366*(k%2) ∧
    transmission k 1 = 671*(k*k/2) + 4992 + 305*(k%2) := by
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases h : k = 4
    · subst k
      exact ⟨five_even, five_odd⟩
    have k5 : k ≥ 5 := by omega
    obtain ⟨e,o⟩ := ih k5
    rw [next k k5, next k k5, e, o, show (k+1)*(k+1) = k*k + 2*k + 1 by grind]
    have parity : k*k%2 = k%2 := by
      rw [Nat.mul_mod]
      have : k%2 = 0 ∨ k%2 = 1 := by omega
      rcases this with he | he <;> simp [he]
    split <;> split <;> split <;> split <;> omega

theorem stepwise_iff (k : Nat) (hk : 5 ≤ k) :
    (transmission k 0 = transmission k 1 + 1 ∨ transmission k 1 = transmission k 0 + 1)
      ↔ k%2 = 1 := by
  obtain ⟨e,o⟩ := all_transmissions k hk
  omega

#print axioms GirthSix.exact_walk
#print axioms GirthSix.saturation_certificate
#print axioms GirthSix.shortest_strip
#print axioms GirthSix.shortest_quotient
#print axioms GirthSix.all_transmissions
#print axioms GirthSix.stepwise_iff

end GirthSix
