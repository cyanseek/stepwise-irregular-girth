import Std

/-!
A 105-vertex graph of girth eight with unit transmission differences.
The hexadecimal integers are a distance certificate. Its recurrence,
boundary values and shortest-path interpretation are proved below.
-/

namespace Graph105

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

def vertices := List.range 105

def nbr (v : Nat) : List Nat :=
  let t := v % 15
  match v / 15 with
  | 0 => [60+t, 75+t, 90+t, 90+(t+6)%15]
  | 1 => [45+t, 60+t, 75+(t+10)%15, 90+(t+8)%15]
  | 2 => [45+t, 45+(t+3)%15, 60+(t+4)%15, 75+(t+9)%15]
  | 3 => [15+t, 30+t, 30+(t+12)%15]
  | 4 => [t, 15+t, 30+(t+11)%15]
  | 5 => [t, 15+(t+5)%15, 30+(t+6)%15]
  | _ => [t, (t+9)%15, 15+(t+7)%15]

def Adj (v w : Nat) : Prop := v < 105 ∧ w ∈ nbr v

def words : Nat → List Nat
  | 0 => [0x1a4d148a6930, 0x116926514da2, 0x1245248a4924, 0xdd75d6ddb6b, 0x15dadd6ddb69, 0x16dadbaddae9, 0x15bb5ba6db69]
  | 1 => [0x1368a2d24ca2, 0x124924924920, 0x1225a4d34992, 0xeb76db6b759, 0x16daebb5bad9, 0x16da5baddaeb, 0xedae9aedadb]
  | 2 => [0x124914922924, 0xb49a6932522, 0x132926d245a0, 0xebb6daeb369, 0xedb5d76975b, 0xdbacdaebb6d, 0x16b6db76bb6b]
  | 3 => [0x16dadbaebadb, 0xeb76db6b759, 0x16975db6d759, 0x1329a6d345a0, 0x124924922912, 0x1248948a4924, 0x134922924d24]
  | 4 => [0x16dadbaddae9, 0xdd6ed75db69, 0xeb36baedb5b, 0xa4524924922, 0x124924924920, 0x1b6ca4d16d32, 0x1249228a4922]
  | 5 => [0x15dadd6ddb69, 0x15dadd6cdb6b, 0x16d75da5d6dd, 0x124914894924, 0x1a6ca6916db2, 0x124924924920, 0x1149248a4922]
  | 6 => [0x16db4d6ed6e9, 0xddb5d35db5b, 0x16d76b6db76b, 0x1269245249a4, 0x124914524922, 0x1249149248a2, 0x1a4d948b6930]
  | _ => []

def dist (r v : Nat) : Nat :=
  let word := (words (r/15)).getD (v/15) 0
  (word >>> (3*((v%15+15-r%15)%15))) &&& 7

def parents (r v : Nat) : List Nat :=
  (nbr v).filter fun w => dist r w + 1 == dist r v

def row (r v : Nat) : Bool :=
  let d := dist r v
  let a := (parents r v).length
  ((d == 0) == (v == r)) && (d ≤ 6) &&
  ((nbr v).all fun w => d == dist r w + 1 || dist r w == d + 1) &&
  (d == 0 || a ≥ 1) && (d > 3 || a ≤ 1)

def total (r : Nat) : Nat := (vertices.map (dist r)).sum

def checkRoot (r : Nat) : Bool :=
  (vertices.all (row r)) && (total r == if r < 45 then 412 else 411)

def checkGraph (v : Nat) : Bool :=
  let l := nbr v
  decide l.Nodup && (l.length == if v < 45 then 4 else 3) &&
  l.all (fun w => w < 105 && (nbr w).contains v && (v < 45) != (w < 45))

theorem graph_cert : vertices.all checkGraph = true := by decide +kernel
theorem root_cert : vertices.all checkRoot = true := by decide +kernel

theorem graph_ok {v : Nat} (hv : v < 105) :
    (nbr v).Nodup ∧ (nbr v).length = (if v < 45 then 4 else 3) ∧
    ∀ w ∈ nbr v, w < 105 ∧ v ∈ nbr w ∧ ¬ (v < 45 ↔ w < 45) := by
  have h := List.all_eq_true.mp graph_cert v (List.mem_range.mpr hv)
  simp [checkGraph, List.all_eq_true, and_assoc] at h
  exact h

theorem row_ok {r v : Nat} (hr : r < 105) (hv : v < 105) :
    (dist r v = 0 ↔ v = r) ∧ dist r v ≤ 6 ∧
    (∀ w ∈ nbr v, dist r v = dist r w + 1 ∨ dist r w = dist r v + 1) ∧
    (dist r v = 0 ∨ 1 ≤ (parents r v).length) ∧
    (3 < dist r v ∨ (parents r v).length ≤ 1) := by
  have h := List.all_eq_true.mp root_cert r (List.mem_range.mpr hr)
  have he := List.all_eq_true.mp (Bool.and_eq_true_iff.mp h).1 v (List.mem_range.mpr hv)
  simp [row, List.all_eq_true, and_assoc] at he
  exact ⟨by simpa using Bool.eq_iff_iff.mp he.1, he.2⟩

theorem total_eq {r : Nat} (hr : r < 105) :
    total r = if r < 45 then 412 else 411 := by
  have h := List.all_eq_true.mp root_cert r (List.mem_range.mpr hr)
  exact beq_iff_eq.mp (Bool.and_eq_true_iff.mp h).2

theorem Adj.symm {v w : Nat} (h : Adj v w) : Adj w v := by
  obtain ⟨hw, h', _⟩ := (graph_ok h.1).2.2 w h.2
  exact ⟨hw, h'⟩

theorem Adj.cross {v w : Nat} (h : Adj v w) : ¬ (v < 45 ↔ w < 45) :=
  ((graph_ok h.1).2.2 w h.2).2.2

theorem Adj.ne {v w : Nat} (h : Adj v w) : v ≠ w := by
  intro he
  subst w
  exact h.cross Iff.rfl

/-- A walk containing precisely n edges. -/
inductive Walk (r : Nat) : Nat → Nat → Prop where
  | nil : r < 105 → Walk r 0 r
  | snoc {n v w} : Walk r n v → Adj v w → Walk r (n+1) w

def Shortest (r v d : Nat) : Prop :=
  Walk r d v ∧ ∀ n, Walk r n v → d ≤ n

theorem zero_dist {r : Nat} (hr : r < 105) : dist r r = 0 :=
  (row_ok hr hr).1.mpr rfl

theorem via_neighbor {r v w : Nat} (hr : r < 105) (h : Adj v w) :
    dist r v = dist r w + 1 ∨ dist r w = dist r v + 1 :=
  (row_ok hr h.1).2.2.1 w h.2

theorem walk_lower {r v n : Nat} (hr : r < 105) (p : Walk r n v) : dist r v ≤ n := by
  induction p with
  | nil _ => exact Nat.le_of_eq (zero_dist hr)
  | snoc _ h ih =>
    have := via_neighbor hr h
    omega

theorem walk_exists {r v : Nat} (hr : r < 105) (hv : v < 105) :
    Walk r (dist r v) v := by
  generalize hx : dist r v = n
  induction n generalizing v with
  | zero => rw [(row_ok hr hv).1.mp hx]; exact .nil hr
  | succ n ih =>
    have hp := (row_ok hr hv).2.2.2.1
    obtain ⟨w,hw⟩ := List.length_pos_iff_exists_mem.mp
      (show 0 < (parents r v).length by omega)
    simp [parents] at hw
    have hadj : Adj w v := (show Adj v w from ⟨hv,hw.1⟩).symm
    exact .snoc (ih hadj.1 (by omega)) hadj

theorem distance_correct {r v : Nat} (hr : r < 105) (hv : v < 105) :
    Shortest r v (dist r v) :=
  ⟨walk_exists hr hv, fun _ p => walk_lower hr p⟩

theorem unique_entry {r v x y : Nat} (hr : r < 105) (h1 : Adj v x) (h2 : Adj v y)
    (l : dist r v ≤ 3) (dx : dist r x + 1 = dist r v) (dy : dist r y + 1 = dist r v) :
    x = y := by
  have size := (row_ok hr h1.1).2.2.2.2.resolve_left (by omega)
  have hx : x ∈ parents r v := by simp [parents,h1.2,dx]
  have hy : y ∈ parents r v := by simp [parents,h2.2,dy]
  cases h : parents r v with
  | nil => simp [h] at hx
  | cons a l =>
    cases l with
    | nil => simp [h] at hx hy; exact hx.trans hy.symm
    | cons => simp [h] at size

/-- A simple cycle, including the repeated starting vertex at index n. -/
def Cycle (n : Nat) (p : Nat → Nat) : Prop :=
  3 ≤ n ∧ p n = p 0 ∧ (∀ i, i < n → Adj (p i) (p (i+1))) ∧
    (∀ i j, i < j → j < n → p i ≠ p j)

theorem cycle_lower {n : Nat} {p : Nat → Nat} (c : Cycle n p) : 8 ≤ n := by
  obtain ⟨n3,ring,edges,sep⟩ := c
  have hr := (edges 0 (by omega)).1
  have dz := zero_dist hr
  have par (i : Nat) (hi : i ≤ n) : dist (p 0) (p i) % 2 = i % 2 := by
    induction i with
    | zero => simp [dz]
    | succ i ih =>
      have step := via_neighbor hr (edges i (by omega))
      have := ih (by omega)
      omega
  have even := par n (by omega)
  rw [ring, dz] at even
  by_cases big : 8 ≤ n
  · exact big
  have n4 : 4 ≤ n := by omega
  have e01 : Adj (p 0) (p 1) := edges 0 (by omega)
  have e12 : Adj (p 1) (p 2) := edges 1 (by omega)
  have e23 : Adj (p 2) (p 3) := edges 2 (by omega)
  have d1 := via_neighbor hr e01
  have d2 := via_neighbor hr e12
  have d3 := via_neighbor hr e23
  have neq02 := sep 0 2 (by omega) (by omega)
  have pos2 := mt (row_ok hr e23.1).1.mp (Ne.symm neq02)
  have neq13 := sep 1 3 (by omega) (by omega)
  by_cases four : n = 4
  · subst n
    have e30 : Adj (p 3) (p 0) := ring ▸ edges 3 (by omega)
    have last := via_neighbor hr e30
    exact False.elim (neq13 (unique_entry hr e12.symm e23 (by omega) (by omega) (by omega)))
  have six : n = 6 := by omega
  subst n
  have e34 : Adj (p 3) (p 4) := edges 3 (by omega)
  have e45 : Adj (p 4) (p 5) := edges 4 (by omega)
  have e50 : Adj (p 5) (p 0) := ring ▸ edges 5 (by omega)
  have d4 := via_neighbor hr e34
  have d5 := via_neighbor hr e45
  have last := via_neighbor hr e50
  have neq04 := sep 0 4 (by omega) (by omega)
  have pos4 := mt (row_ok hr e45.1).1.mp (Ne.symm neq04)
  by_cases lo : dist (p 0) (p 3) = 1
  · exact False.elim (neq13 (unique_entry hr e12.symm e23 (by omega) (by omega) (by omega)))
  have neq24 := sep 2 4 (by omega) (by omega)
  exact False.elim (neq24 (unique_entry hr e23.symm e34 (by omega) (by omega) (by omega)))

def witness (i : Nat) : Nat := [0,60,15,98,2,77,22,90,0].getD i 0

theorem cycle_eight : Cycle 8 witness := by
  refine ⟨by decide, by decide, ?_, ?_⟩
  · have h : (List.range 8).all (fun i =>
        decide (witness i < 105 ∧ witness (i+1) ∈ nbr (witness i))) = true := by decide +kernel
    intro i hi
    unfold Adj
    exact of_decide_eq_true (List.all_eq_true.mp h i (List.mem_range.mpr hi))
  · have h : (List.range 8).all (fun j =>
        (List.range j).all fun i => witness i != witness j) = true := by decide +kernel
    intro i j ij j8
    exact bne_iff_ne.mp (List.all_eq_true.mp
      (List.all_eq_true.mp h j (List.mem_range.mpr j8)) i (List.mem_range.mpr ij))

/-- The 12 shifts in graph105.py, in the same order. -/
def shifts : List (Nat × Nat × Nat) :=
  [(0,1,0), (0,2,0), (0,3,0), (0,3,6),
   (1,0,0), (1,1,0), (1,2,10), (1,3,8),
   (2,0,0), (2,0,3), (2,1,4), (2,2,9)]

def pairs : List (Nat × Nat) :=
  shifts.flatMap fun (i,j,d) =>
    (List.range 15).map fun t => (15*i+t, 45+15*j+(t+d)%15)

theorem edge_certificate :
    pairs.length = 180 ∧ pairs.Nodup ∧
    (pairs.all fun p => p.1 < 45 && (nbr p.1).contains p.2) = true ∧
    ((List.range 45).all fun v => (nbr v).all fun w => pairs.contains (v,w)) = true := by
  decide +kernel

theorem pair_iff {v w : Nat} : (v,w) ∈ pairs ↔ v < 45 ∧ Adj v w := by
  obtain ⟨_,_,forward,backward⟩ := edge_certificate
  constructor
  · intro h
    have h' := List.all_eq_true.mp forward (v,w) h
    simp at h'
    exact ⟨h'.1,by omega,h'.2⟩
  · rintro ⟨hv,h⟩
    exact List.contains_iff_mem.mp (List.all_eq_true.mp
      (List.all_eq_true.mp backward v (List.mem_range.mpr hv)) w h.2)

theorem undirected_edges {v w : Nat} :
    Adj v w ↔ (v,w) ∈ pairs ∨ (w,v) ∈ pairs := by
  rw [pair_iff,pair_iff]
  constructor
  · intro h
    by_cases hv : v < 45
    · exact .inl ⟨hv,h⟩
    · exact .inr ⟨by have := h.cross; omega,h.symm⟩
  · rintro (⟨_,h⟩ | ⟨_,h⟩)
    · exact h
    · exact h.symm

theorem transmission_correct {r : Nat} (hr : r < 105) (f : Nat → Nat)
    (hf : ∀ v, v < 105 → Shortest r v (f v)) :
    (vertices.map f).sum = total r := by
  have eq : vertices.map f = vertices.map (dist r) := by
    apply List.map_congr_left
    intro v hv
    have vl := List.mem_range.mp hv
    exact Nat.le_antisymm ((hf v vl).2 _ (walk_exists hr vl)) (walk_lower hr (hf v vl).1)
  rw [eq]
  rfl

theorem stepwise {v w : Nat} (h : Adj v w) :
    total v = total w + 1 ∨ total w = total v + 1 := by
  have := h.cross
  rw [total_eq h.1,total_eq h.symm.1]
  split <;> split <;> omega

/-- The finite graph meets the benchmark constraints with 105 vertices. -/
theorem witness_105 :
    vertices.length = 105 ∧ 105 < 399 ∧
    pairs.length = 180 ∧ pairs.Nodup ∧
    (∀ v w, Adj v w ↔ (v,w) ∈ pairs ∨ (w,v) ∈ pairs) ∧
    (∀ v w, Adj v w → v ≠ w ∧ Adj w v) ∧
    (∀ r v, r < 105 → v < 105 → Shortest r v (dist r v) ∧ dist r v ≤ 6) ∧
    dist 0 1 = 6 ∧
    (∀ k p, Cycle k p → 8 ≤ k) ∧ Cycle 8 witness ∧
    (∀ r, r < 105 → total r = if r < 45 then 412 else 411) ∧
    (∀ v w, Adj v w → total v = total w + 1 ∨ total w = total v + 1) := by
  exact ⟨by decide, by decide, edge_certificate.1, edge_certificate.2.1,
    fun _ _ => undirected_edges, fun _ _ h => ⟨h.ne,h.symm⟩,
    fun _ _ hr hv => ⟨distance_correct hr hv,(row_ok hr hv).2.1⟩,
    by decide +kernel, fun _ _ h => cycle_lower h, cycle_eight, fun _ hr => total_eq hr,
    fun _ _ h => stepwise h⟩

#print axioms Graph105.distance_correct
#print axioms Graph105.transmission_correct
#print axioms Graph105.cycle_lower
#print axioms Graph105.witness_105

end Graph105
