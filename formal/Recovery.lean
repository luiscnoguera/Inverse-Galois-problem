import Mathlib

set_option autoImplicit false

namespace InverseGalois

-- A map onto the quotient that contains the kernel has full image.
theorem surjective_of_kernel_and_quotient
    {G E H : Type*} [Group G] [Group E] [Group H]
    (beta : G →* E) (pi : E →* H)
    (hq : Function.Surjective (pi.comp beta))
    (hk : ∀ e : E, pi e = 1 → ∃ g : G, beta g = e) :
    Function.Surjective beta := by
  intro e
  obtain ⟨g, hg⟩ := hq (pi e)
  change pi (beta g) = pi e at hg
  have hker : pi (e * (beta g)⁻¹) = 1 := by
    rw [map_mul, map_inv, hg, mul_inv_cancel]
  obtain ⟨k, hke⟩ := hk (e * (beta g)⁻¹) hker
  refine ⟨k * g, ?_⟩
  rw [map_mul, hke, mul_assoc, inv_mul_cancel, mul_one]

-- A multiplicative cocycle for conjugation twists an existing homomorphism.
theorem twist_mul {G E : Type*} [Group G] [Group E]
    (beta : G →* E) (z : G → E)
    (hz : ∀ s t : G, z (s * t) =
      z s * (beta s * z t * (beta s)⁻¹)) (s t : G) :
    z (s * t) * beta (s * t) =
      (z s * beta s) * (z t * beta t) := by
  rw [hz, map_mul]
  group

theorem twist_preserves_quotient
    {G E H : Type*} [Group G] [Group E] [Group H]
    (beta : G →* E) (pi : E →* H) (z : G → E)
    (hz : ∀ s : G, pi (z s) = 1) (s : G) :
    pi (z s * beta s) = pi (beta s) := by
  rw [map_mul, hz, one_mul]

-- If the kernel has only 1 and c, containing c suffices.
theorem surjective_of_two_element_kernel
    {G E H : Type*} [Group G] [Group E] [Group H]
    (beta : G →* E) (pi : E →* H) (c : E)
    (hq : Function.Surjective (pi.comp beta))
    (hk : ∀ e : E, pi e = 1 → e = 1 ∨ e = c)
    (hc : ∃ g : G, beta g = c) :
    Function.Surjective beta := by
  apply surjective_of_kernel_and_quotient beta pi hq
  intro e he
  rcases hk e he with h | h
  · exact ⟨1, by simp [h]⟩
  · simpa [h] using hc

-- Finite arithmetic witnesses used for the explicit polynomials.
example : (4 : Nat)^3 - 2 = 62 := by decide
example : (24 : Nat)^4 - 24 - 1 = 331751 := by decide
example : 62 % 31 = 0 ∧ 62 % (31^2) ≠ 0 := by decide
example : 331751 % 83 = 0 ∧ 331751 % (83^2) ≠ 0 := by decide
example : (9 - 1) / 2 % 4 = 0 := by decide
example : (225 - 1) / 2 % 4 = 0 := by decide

#print axioms surjective_of_kernel_and_quotient
#print axioms twist_mul
#print axioms twist_preserves_quotient
#print axioms surjective_of_two_element_kernel

end InverseGalois

namespace InverseGalois

-- Polynomial certificate for the rational parametrization of the conic.
theorem conic_parameter_identity (s u : ℚ) :
    s * (-s + 2*(s-1)*u - (s-1)*u^2)^2 -
      (s-(s-1)*u^2)^2 =
    (s-1)*(s-2*s*u+(s-1)*u^2)^2 := by
  ring

-- Numeric core of the sharp Riemann-Hurwitz parity barrier.
-- The geometric ramification inequality is a hypothesis, not formalized here.
theorem parity_fiber_bound (r d : ℤ) (hd : 0 < d)
    (h : r*d ≤ 4*d-4) : r ≤ 3 := by
  by_contra hn
  have hr : 4 ≤ r := by omega
  have hm : 4*d ≤ r*d := mul_le_mul_of_nonneg_right hr (le_of_lt hd)
  omega

-- Explicit s=2 numerator identity for the three-point map.
theorem three_point_identity (u : ℚ) :
    2*(u^2-2*u+2)^2 - (u^2-2)^2 =
      (u^2-4*u+2)^2 := by
  ring

-- Norm certificate used in the four-support Brauer-class example.
example : (0 : ℤ)^2 - 2*1^2 = -2 := by norm_num

#print axioms conic_parameter_identity
#print axioms parity_fiber_bound
#print axioms three_point_identity

end InverseGalois

namespace InverseGalois

-- Two homomorphisms with trivial intersection of kernels determine an element.
theorem joint_injective_of_trivial_common_kernel
    {E A H : Type*} [Group E] [Group A] [Group H]
    (conj : E →* A) (pi : E →* H)
    (hk : ∀ e : E, conj e = 1 → pi e = 1 → e = 1) :
    Function.Injective (fun e : E => (conj e, pi e)) := by
  intro x y h
  have ha : conj x = conj y := congrArg Prod.fst h
  have hp : pi x = pi y := congrArg Prod.snd h
  have h1 : conj (x * y⁻¹) = 1 := by rw [map_mul, map_inv, ha, mul_inv_cancel]
  have h2 : pi (x * y⁻¹) = 1 := by rw [map_mul, map_inv, hp, mul_inv_cancel]
  have he := hk (x * y⁻¹) h1 h2
  calc
    x = (x * y⁻¹) * y := by group
    _ = y := by rw [he, one_mul]

-- Scalar trace/determinant certificate for AC with A = [a,b;c,-a],
-- C = [1,1;0,1]: tr(AC)=c, det(AC)=det(A).
theorem trace_det_unipotent_product (a b c : ℚ) :
    a + (c-a) = c ∧ a*(c-a)-c*(a+b) = -a^2-b*c := by
  constructor <;> ring

-- Explicit arithmetic discriminant parameter identities (formal polynomial level).
theorem odd_sign_parameter (a w e : ℚ) (he : e^2 = 1) :
    e*(a-(a-e*w^2)) = w^2 := by
  calc
    e*(a-(a-e*w^2)) = e^2*w^2 := by ring
    _ = w^2 := by rw [he, one_mul]

example : (60 : Nat)^2 * 4 = 14400 := by decide

#print axioms joint_injective_of_trivial_common_kernel
#print axioms trace_det_unipotent_product
#print axioms odd_sign_parameter

end InverseGalois

namespace InverseGalois

-- A quotient map cannot lift an involution if all its preimages have nontrivial square.
theorem no_lift_of_involution
    {G E H : Type*} [Group G] [Group E] [Group H]
    (alpha : G →* H) (pi : E →* H) (g : G)
    (hg : g * g = 1)
    (hbad : ∀ e : E, pi e = alpha g → e * e ≠ 1) :
    ¬ ∃ beta : G →* E, pi.comp beta = alpha := by
  rintro ⟨beta, hb⟩
  have hq := congrArg (fun f : G →* H => f g) hb
  change pi (beta g) = alpha g at hq
  apply hbad (beta g) hq
  rw [← map_mul, hg, map_one]

-- Homogeneous form of the cyclic cubic parameter map w ↦ (w-1)/w.
def cubicMobius (v : ℚ × ℚ) : ℚ × ℚ := (v.1-v.2,v.1)

theorem cubicMobius_three (a b : ℚ) :
    cubicMobius (cubicMobius (cubicMobius (a,b))) = (-a,-b) := by
  apply Prod.ext <;> simp [cubicMobius] <;> ring

-- Numerical certificate for the point and its double on the four-point curve.
theorem elliptic_four_point_witness :
    (-4 : ℚ)^2 = (-4)*(-4+2)*(-4+6) ∧
    (3*(-4 : ℚ)^2+16*(-4)+12)/(2*(-4)) = 1/2 ∧
    (1/2 : ℚ)^2-8-2*(-4) = 1/4 ∧
    (1/2 : ℚ)*(-4-1/4)-(-4) = 15/8 ∧
    (9 : ℚ)*(1/4)+24 = 105/4 := by
  norm_num

theorem elliptic_short_coordinate (x : ℚ) :
    (9*x+24)^3-756*(9*x+24)+4320 = 729*x*(x+2)*(x+6) := by
  ring

#print axioms no_lift_of_involution
#print axioms cubicMobius_three
#print axioms elliptic_four_point_witness
#print axioms elliptic_short_coordinate

end InverseGalois

namespace InverseGalois

-- Exact arithmetic of the LaMacchia elliptic twist, not the rank theorem.
theorem lamacchia_twist_value :
    (27 : ℤ) + 9258408 - 8719702096 = -8710443661 := by norm_num

theorem lamacchia_doubling_x :
    (8701185199 / 2 : ℚ)^2 -
      (-80644841274551688) - 2 * (-235181978847) =
        76033205113850707129 / 4 := by norm_num

theorem lamacchia_short_x :
    9 * (76033205113850707129 / 4 : ℚ) +
      3 * (-80644841274551688) =
        683331107929361743905 / 4 := by norm_num

-- Distinct finite-field square tests for the two residues.
example : (29 : ZMod 89)^44 = -1 := by decide
example : (45 : ZMod 89)^44 = 1 := by decide
example : (39 : ZMod 41)^20 = 1 := by decide
example : (17 : ZMod 41)^20 = -1 := by decide
set_option maxRecDepth 10000 in
theorem spin_euler_certificate : (1652 : ZMod 2699)^1349 = -1 := by
  have h2 : (1652 : ZMod 2699)^2 = 415 := by decide
  have h4 : (1652 : ZMod 2699)^4 = 2188 := by
    rw [show (4 : ℕ) = 2*2 by decide, pow_mul, h2]
    decide
  have h8 : (1652 : ZMod 2699)^8 = 2017 := by
    rw [show (8 : ℕ) = 4*2 by decide, pow_mul, h4]
    decide
  have h16 : (1652 : ZMod 2699)^16 = 896 := by
    rw [show (16 : ℕ) = 8*2 by decide, pow_mul, h8]
    decide
  have h32 : (1652 : ZMod 2699)^32 = 1213 := by
    rw [show (32 : ℕ) = 16*2 by decide, pow_mul, h16]
    decide
  have h64 : (1652 : ZMod 2699)^64 = 414 := by
    rw [show (64 : ℕ) = 32*2 by decide, pow_mul, h32]
    decide
  have h128 : (1652 : ZMod 2699)^128 = 1359 := by
    rw [show (128 : ℕ) = 64*2 by decide, pow_mul, h64]
    decide
  have h256 : (1652 : ZMod 2699)^256 = 765 := by
    rw [show (256 : ℕ) = 128*2 by decide, pow_mul, h128]
    decide
  have h512 : (1652 : ZMod 2699)^512 = 2241 := by
    rw [show (512 : ℕ) = 256*2 by decide, pow_mul, h256]
    decide
  have h1024 : (1652 : ZMod 2699)^1024 = 1941 := by
    rw [show (1024 : ℕ) = 512*2 by decide, pow_mul, h512]
    decide
  calc
    (1652 : ZMod 2699)^1349 =
      (1652 : ZMod 2699)^1024 * (1652 : ZMod 2699)^256 *
      (1652 : ZMod 2699)^64 * (1652 : ZMod 2699)^4 * 1652 := by
        rw [show (1349 : ℕ) = 1024+256+64+4+1 by decide]
        simp only [pow_add, pow_one]
    _ = -1 := by rw [h1024, h256, h64, h4]; decide

#print axioms spin_euler_certificate
example : (168 : Nat)*4=672 ∧ 336*8=2688 := by decide

#print axioms lamacchia_twist_value
#print axioms lamacchia_doubling_x
#print axioms lamacchia_short_x

end InverseGalois

namespace InverseGalois

-- Abstract core: an injective normalized cohomology invariant detects
-- annihilation under a pullback acting as multiplication by m.
theorem annihilate_via_injective_invariant
    {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (i : A →+ B) (f : A →+ A) (hi : Function.Injective i)
    (m : ℕ) (a : A) (ha : m • a = 0)
    (hf : i (f a) = m • i a) : f a = 0 := by
  apply hi
  rw [hf, ← map_nsmul, ha, map_zero]

-- Exact osculation identity: numerator form avoids denominators.
theorem lamacchia_osculation (b : ℚ) :
    (-40365985742515107*b^2+86659846520832*b+75912108097351077196)^2
    - (8710443661 : ℚ)^2*(-8710443661)*
       (27*b^4+9258408*b^2-8719702096) =
    21664961630208*(b-1)^3*
      (76033206054578622517*b+227776690277795746695) := by
  ring

theorem lamacchia_new_parameter :
    76033206054578622517 *
      (-227776690277795746695 / 76033206054578622517 : ℚ) +
      227776690277795746695 = 0 := by norm_num

#print axioms annihilate_via_injective_invariant
#print axioms lamacchia_osculation
#print axioms lamacchia_new_parameter

end InverseGalois

namespace InverseGalois

-- Finite induction only. The arithmetical fusion hypothesis is NOT proved.
theorem finite_witness_accumulation
    {W C : Type*} (good : W → C → Prop) (w0 : W)
    (step : ∀ w : W, ∀ c : C, ∃ v : W,
       good v c ∧ ∀ d : C, good w d → good v d)
    (cs : List C) :
    ∃ w : W, ∀ c ∈ cs, good w c := by
  induction cs with
  | nil => exact ⟨w0, by simp⟩
  | cons c cs ih =>
    obtain ⟨w, hw⟩ := ih
    obtain ⟨v, hc, hv⟩ := step w c
    refine ⟨v, ?_⟩
    intro d hd
    rcases List.mem_cons.mp hd with h | h
    · subst d
      exact hc
    · exact hv d (hw d h)

#print axioms finite_witness_accumulation

end InverseGalois

namespace InverseGalois

-- Multiplication-map identity for a semidirect supplement with conjugation action.
theorem conjugation_supplement_mul {G : Type*} [Group G]
    (n1 n2 h1 h2 : G) :
    (n1*h1)*(n2*h2) = (n1*(h1*n2*h1⁻¹))*(h1*h2) := by
  group

-- Exact algebraic identity of the auxiliary cubic polynomial's branch divisor.
theorem cubic_twist_branch_identity (h : ℚ) :
    81 - 27*(3-h) + 9*(3-h)^2 = 9*(h^2-3*h+9) := by
  ring

-- The integral specialization parameter and its normalized cubic quotient.
theorem cubic_parameter_seven :
    (3/2 : ℚ) + (81/16384)*(6376/27+1112/3) = 9/2 ∧
    (3 : ℚ) - 9/(9/2) = 1 := by
  norm_num

example : (504 : Nat)*3=1512 := by decide
example : Nat.lcm (Nat.lcm 7 9) 2 = 126 := by decide

#print axioms conjugation_supplement_mul
#print axioms cubic_twist_branch_identity
#print axioms cubic_parameter_seven

end InverseGalois

namespace InverseGalois

-- Exact rational parameter identity for the positive split conic.
theorem biquadratic_parameter_identity (s : ℚ) :
    2*(s^2-2*s+2)^2-(-s^2+4*s-2)^2=(s^2-2)^2 := by
  ring

theorem biquadratic_three_points :
    (2 : ℤ)*1^2-1^2=1 ∧
    (2 : ℤ)*5^2-7^2=1 ∧
    (2 : ℤ)*29^2-41^2=1 := by norm_num

-- Only the finite residue obstruction, not the Q_3 lifting argument.
theorem biquadratic_mod_three :
    ∀ u v w : ZMod 3, 3*u^2-25*v^2=w^2 → v=0 ∧ w=0 := by
  decide

example : (360 : Nat)*4=1440 ∧ 360^2*4=518400 ∧ 360^3*4=186624000 := by decide
example : Nat.lcm (Nat.lcm 3 4) 5=60 := by decide

#print axioms biquadratic_parameter_identity
#print axioms biquadratic_three_points
#print axioms biquadratic_mod_three

end InverseGalois

namespace InverseGalois

theorem compatible_three_conics :
    (41 : ℤ)*9^2-5*241*1^2=46^2 ∧
    (41 : ℤ)*89^2-5*401*4^2=541^2 ∧
    (241 : ℤ)*233^2-5*401*12^2=3577^2 := by norm_num

theorem compatible_norm_witness :
    (93 : ℤ)^2-41*8^2=25*241 := by norm_num

theorem compatible_relabel :
    (3 : ℚ)*(2/3)^2-75*(1/15)^2=1 := by norm_num

-- Finite residues only; the primitive Q_p descent is written in ROUND-11.
example : ∀ u v w : ZMod 3, 3*u^2-55*v^2=w^2 → v=0 ∧ w=0 := by decide
example : ∀ u v w : ZMod 5, 3*u^2-165*v^2=w^2 → u=0 ∧ w=0 := by decide
example : ∀ u v w : ZMod 3, 11*u^2-15*v^2=w^2 → u=0 ∧ w=0 := by decide
example : ∀ u v w : ZMod 3, 11*u^2-165*v^2=w^2 → u=0 ∧ w=0 := by decide
example : ∀ u v w : ZMod 5, 33*u^2-15*v^2=w^2 → u=0 ∧ w=0 := by decide
example : ∀ u v w : ZMod 3, 33*u^2-55*v^2=w^2 → v=0 ∧ w=0 := by decide

example : (360 : Nat)^3*8=373248000 ∧ 2*360^3*8=746496000 := by decide

#print axioms compatible_three_conics
#print axioms compatible_norm_witness
#print axioms compatible_relabel

end InverseGalois

namespace InverseGalois

-- Algebraic core of Sah's lemma: invert a nonzero central scalar minus one.
-- This is not a formalization of Galois cohomology or Poitou-Tate duality.
theorem invertible_scalar_coboundary
    {F V : Type*} [Field F] [AddCommGroup V] [Module F V]
    (s : F) (hs : s ≠ 0) (A : V →ₗ[F] V) (x y : V)
    (h : s • x = A y - y) :
    x = A (s⁻¹ • y) - s⁻¹ • y := by
  rw [map_smul, ← smul_sub, ← h, smul_smul, inv_mul_cancel₀ hs, one_smul]

#print axioms invertible_scalar_coboundary

end InverseGalois

namespace InverseGalois

-- Arithmetic only; not a formalization of cohomology or local Galois theory.
theorem binary_repair_parameters :
    (3125 : ℚ) - (16/3)^2 = 27869/9 := by norm_num

example : (27869 : ℕ) = 29*31^2 := by decide
example : (937 : ℕ) % 8 = 1 := by decide
example : (60 : ℕ)*2*16 = 1920 := by decide

#print axioms binary_repair_parameters

end InverseGalois

namespace InverseGalois

-- Exact polynomial identity of Malle's second parameter family.
theorem second_family_discriminant_factor (a t : ℚ) :
    4*(t^2+(8*a^4-688*a^3+16524*a^2-157464*a+531441)*t+
      4*a^4*(2*a^2-44*a+243)^2) =
    (2*t+8*a^4-688*a^3+16524*a^2-157464*a+531441)^2+
      (2*a-27)^4*(8*a-81)^3 := by ring

theorem cyclic_induction_mod_seven :
    ∀ u w : ZMod 7, 6*u^2=w^2 → u=0 ∧ w=0 := by decide

example : (2 : ℤ)*1299078 = 11*486^2 := by decide
example : (19 : ℕ)*151=2869 ∧ 120*125=15000 := by decide

#print axioms second_family_discriminant_factor
#print axioms cyclic_induction_mod_seven

end InverseGalois

namespace InverseGalois

-- These check only numerical algebra, not the Galois or cohomology arguments.
theorem second_conic_example :
    (3 : ℚ)*2^2 - 2*22*(1/2)^2 = 1 := by norm_num

theorem conic_mod_five :
    ∀ u w : ZMod 5, 3*u^2=w^2 → u=0 ∧ w=0 := by decide

theorem relative_constant_discriminant (t : ℚ) :
    t^2+(8*(81/8)^4-688*(81/8)^3+16524*(81/8)^2-
      157464*(81/8)+531441)*t+
      4*(81/8)^4*(2*(81/8)^2-44*(81/8)+243)^2 =
    (t+531441/1024)^2 := by ring

example : (13613 : ℕ)^2 = 185313769 := by decide
example : (729 : ℕ)^2*12=6377292 := by decide

#print axioms second_conic_example
#print axioms conic_mod_five
#print axioms relative_constant_discriminant

end InverseGalois

namespace InverseGalois

-- Finite tame-relation obstruction for an odd-exponent generator of C8.
theorem cyclic_eight_tame_obstruction :
    ∀ a : ZMod 8, (a=1 ∨ a=3 ∨ a=5 ∨ a=7) → 5*a ≠ a := by
  decide

theorem real_quartic_norm (s : ℚ) (hs : s^2 = 5) :
    (5+s)*(5-s)/4 = 5 := by
  nlinarith [hs]

theorem congruence_tower_order :
    (120 : ℕ)*5^9=234375000 ∧ 120*5^12=29296875000 := by
  norm_num

#print axioms cyclic_eight_tame_obstruction
#print axioms real_quartic_norm
#print axioms congruence_tower_order

end InverseGalois

namespace InverseGalois

-- Algebraic certificate for the relative norm (not a Galois-field proof).
theorem norm_positive_polynomial (r : ℚ) :
    (2+r/8)^2-229/64-(1+r)/2=(r^2-5)/64 := by ring

theorem norm_negative_polynomial (r : ℚ) :
    r^2-2*((1+r)/2)^2-(2-r)=(r^2-5)/2 := by ring

theorem binary_relation_cleared (s r : ℚ) :
    (16+s+r)^2*(719-45*s+285*r-19*s*r)*(2+s+5*r)
      -64*(719+45*s+285*r+19*s*r)*(2+s-5*r)
    =(-209*r^3-133*r^2*s-2224*r^2-19*r*s^2-676*r*s-5744*r
       -45*s^2-811*s-3139)*(s^2-229)
     +(-95*r^2*s+1425*r^2-168*r*s+1904*r+6091*s+88547)*(r^2-5) := by
  ring

theorem relation_group_orders :
    (4 : ℕ)*2^5=128 ∧ 60*2^5=1920 ∧ 120*4^4=30720 := by norm_num

#print axioms norm_positive_polynomial
#print axioms norm_negative_polynomial
#print axioms binary_relation_cleared
#print axioms relation_group_orders

end InverseGalois

namespace InverseGalois

-- Finite algebraic detector for H^4(C2^2,Z) after the external Kunneth theorem.
theorem quadratic_three_lines
    {F : Type*} [Field F] (a b c : F)
    (h1 : a = 0) (h2 : c = 0) (h3 : a+b+c=0) : a=0 ∧ b=0 ∧ c=0 := by
  subst a
  subst c
  simp_all

theorem a5_exact_norm_ratio :
    ((334 : ℚ)/(-334))^5 = -1 := by norm_num

theorem a5_reciprocity_signs :
    (13613 : ℕ)%8=5 ∧
    (13613 : ℕ)%4=1 ∧
    ((-1 : ℤ)*(-1))=1 := by norm_num

example : (60 : ℕ)*2^5=1920 := by decide

#print axioms quadratic_three_lines
#print axioms a5_exact_norm_ratio
#print axioms a5_reciprocity_signs

end InverseGalois

namespace InverseGalois

-- Elementary kernel-intersection step in the pullback theorem.
theorem paired_map_injective
    {E G D : Type*} [Group E] [Group G] [Group D]
    (f : E →* G) (g : E →* D)
    (h : ∀ e : E, f e = 1 → g e = 1 → e = 1) :
    Function.Injective (fun e => (f e, g e)) := by
  intro a b hab
  have hf : f a = f b := congrArg Prod.fst hab
  have hg : g a = g b := congrArg Prod.snd hab
  have hk : a * b⁻¹ = 1 := h _
    (by rw [map_mul, map_inv, hf, mul_inv_cancel])
    (by rw [map_mul, map_inv, hg, mul_inv_cancel])
  calc
    a = (a * b⁻¹) * b := by simp [mul_assoc]
    _ = b := by rw [hk, one_mul]

theorem coprime_tower_orders :
    (1920 : ℕ)*5^9=3750000000 ∧
    1920*5^12=468750000000 := by norm_num

example : (3 : ℕ)*1024=3072 ∧ 1024=16*64 := by decide

#print axioms paired_map_injective
#print axioms coprime_tower_orders

end InverseGalois

namespace InverseGalois

-- Arithmetic checks for the local capacity obstruction, not a
-- formalization of Shapiro or local class field theory.
theorem a5_tame_capacity :
    (13613 : ℕ)-1 = 4*3403 ∧ (13613-1)%8=4 := by norm_num

theorem s5_tame_capacity :
    (38569 : ℕ)-1 = 8*4821 ∧ (38569-1)%16=8 := by norm_num

theorem signed_coset_model_sizes :
    (60 : ℕ)*2^5=1920 ∧ 60*4^5=61440 ∧
    15*2^5=480 ∧ 15*4^5=15360 := by norm_num

theorem odd_coordinate_tame_obstruction :
    ∀ a : ZMod 8, (a=1 ∨ a=3 ∨ a=5 ∨ a=7) → (13613 : ZMod 8)*a ≠ a := by
  decide

#print axioms a5_tame_capacity
#print axioms s5_tame_capacity
#print axioms signed_coset_model_sizes
#print axioms odd_coordinate_tame_obstruction

end InverseGalois

namespace InverseGalois

-- Finite arithmetic checks only; the local-global theorem uses classical
-- Tate duality and is not formalized by these lemmas.
set_option maxRecDepth 20000 in
set_option maxHeartbeats 2000000 in
theorem depth_model_residues :
    (19 : ZMod 37)^12 = 10 ∧
    (37 : ZMod 19)^6 = 1 ∧
    (19 : ZMod 487)^162 = 1 ∧
    (487 : ZMod 19)^6 = 1 := by decide

theorem dyadic_norm_mod_four :
    ∀ a b : ZMod 4, a^2+b^2 ≠ 3 := by decide

theorem odd_depth_prime_divisibility :
    (4129 : ℕ)-1=3*1376 ∧
    (631 : ℕ)-1=9*70 ∧
    (16633 : ℕ)-1=27*616 ∧
    (35317 : ℕ)-1=81*436 := by decide

#print axioms depth_model_residues
#print axioms dyadic_norm_mod_four
#print axioms odd_depth_prime_divisibility

end InverseGalois

namespace InverseGalois

-- These certify only the parity and sign arithmetic of the local spin computation.
theorem spin_depth_parities :
    (19 : ℤ)-25 = -6 ∧ (14 : ℤ)-15 = -1 ∧
    (-6 : ℤ) % 2 = 0 ∧ (-1 : ℤ) % 2 = 1 := by norm_num

theorem spin_norm_sign_products :
    (-1 : ℤ)*1 = -1 ∧ (-1 : ℤ)*(-1) = 1 := by norm_num

#print axioms spin_depth_parities
#print axioms spin_norm_sign_products

end InverseGalois

namespace InverseGalois

-- Arithmetic of the class-two model; not a proof of its arithmetic realization.
theorem class_two_cover_size :
    (60 : ℕ)*4^5=61440 ∧ 60*4^5*2^10=62914560 := by norm_num

theorem class_two_split_tame :
    (3433 : ℕ)%4=1 ∧ (3433-1)%8=0 := by norm_num

theorem wedge_independent_pair :
    (1 : ZMod 2)*1-0*0 ≠ 0 := by decide

#print axioms class_two_cover_size
#print axioms class_two_split_tame
#print axioms wedge_independent_pair

end InverseGalois

namespace InverseGalois

-- Arithmetic only, not a formalization of the Brauer-Manin recovery theorem.
theorem higher_class_two_cover_sizes :
    (60 : ℕ)*4^5*2^10=62914560 ∧
    60*8^5*4^10=2061584302080 := by norm_num

theorem swap_image_on_two_torsion :
    ∀ a b : ZMod 4, (a = 0 ∨ a = 2) → (b = 0 ∨ b = 2) →
      b-a = a-b := by decide

#print axioms higher_class_two_cover_sizes
#print axioms swap_image_on_two_torsion

end InverseGalois

namespace InverseGalois

-- Finite checks only. The weighted Hall-Petrescu proof is in ROUND-25.md.
theorem weighted_exponent_examples :
    (2 : ℕ)^3 = 8 ∧ 2^2 = 4 ∧ 2^1 = 2 ∧
    2^6 = 64 ∧ 2^10 = 1024 := by norm_num

theorem nondecomposable_quotient_order :
    (4 : ℕ)^4 * 2^6 = 16384 ∧ 4^4 * 2^5 = 8192 := by norm_num

#print axioms weighted_exponent_examples
#print axioms nondecomposable_quotient_order

end InverseGalois

namespace InverseGalois

-- Arithmetic checks only: no formalization of the depth or class-field theorems.
theorem multiprime_model_arithmetic :
    (12433 : ℕ) - 1 = 16 * 777 ∧
    (19751 : ℕ) - 1 = 125 * 158 ∧
    (10267 : ℕ) - 1 = 3 * 3422 ∧
    (60 : ℕ) * 2 * 5 = 600 := by norm_num

theorem weighted_depth_bound_example :
    (2 : ℕ) + 2 - 1 = 3 ∧ (5 : ℕ)^2 = 25 := by norm_num

#print axioms multiprime_model_arithmetic
#print axioms weighted_depth_bound_example

end InverseGalois

namespace InverseGalois

-- Arithmetic only. The M23 regular realization and specialization argument are external.
theorem m23_private_prime_arithmetic :
    (17 : ℕ)^2 % 41 = 2 ∧ (1+17)%41=18 ∧
    (1+41-17)%41=25 := by norm_num

theorem m23_wreath_order :
    (2 : ℕ)*10200960^2=208119169843200 := by norm_num

#print axioms m23_private_prime_arithmetic
#print axioms m23_wreath_order

end InverseGalois

namespace InverseGalois

-- Finite arithmetic, not formalization of the published regular covers.
theorem sporadic_quadratic_parameters :
    (32 : ℕ)^2 % 73 = 2 ∧ (21 : ℕ)^2 % 73 = 3 ∧
    (4+7*21)%73=5 ∧ ((4 : ZMod 73)-7*21)=3 := by decide

theorem simultaneous_sporadic_order :
    (4 : ℕ)*443520^2*44352000^2=1547792812926723686400000000 := by norm_num

#print axioms sporadic_quadratic_parameters
#print axioms simultaneous_sporadic_order

end InverseGalois

namespace InverseGalois

-- Exact identity for the hidden norm in the Malle family.
theorem malle_hidden_norm (a t : ℤ) :
    let C := 8*a^4-688*a^3+16524*a^2-157464*a+531441
    let H := 2*a^2*(2*a^2-44*a+243)
    t^2+C*t+H^2=(t-H)^2+t*(2*a-27)^4 := by
  dsimp
  ring

theorem outer_obstruction_mod41 :
    (3 : ℕ)^20 % 41 = 40 ∧
    2^20 % 41 = 1 ∧ 5^20 % 41 = 1 := by norm_num

theorem s3_sign_discriminant :
    (31752 : ℕ)=2*126^2 := by norm_num

#print axioms malle_hidden_norm
#print axioms outer_obstruction_mod41
#print axioms s3_sign_discriminant

end InverseGalois

namespace InverseGalois

-- Arithmetic checks for the Sylow interpolation example, not a formalization of global duality.
theorem a6_sylow_witness_primes :
    (3 : ℕ)^11 % 23 = 1 ∧ (41 : ℕ)^11 % 23 = 1 ∧
    (23 : ℕ) % 4 = 3 ∧ (41 : ℕ) % 8 = 1 ∧
    (3 : ℕ)^20 % 41 = 40 := by norm_num

theorem a6_maximal_index_arithmetic :
    (1440 : ℕ) = 10*144 ∧ 1440 = 36*40 ∧ 1440 = 45*32 := by norm_num

#print axioms a6_sylow_witness_primes
#print axioms a6_maximal_index_arithmetic

end InverseGalois

namespace InverseGalois

-- Exact integer check of the rational conic point used in Round31.
theorem cubic_witness_conic :
    (821 : ℤ)^2 - 205*4^2 = 819^2 := by norm_num

theorem cubic_witness_counts :
    (6 : ℕ)*360=2160 ∧ 90*80=7200 := by norm_num

#print axioms cubic_witness_conic
#print axioms cubic_witness_counts

end InverseGalois

namespace InverseGalois

-- Exact polynomial identity of the rational Hurwitz branch-position map.
theorem hurwitz_branch_identity (s : ℤ) :
    -32*s^5-(s-1)^4*(5*s^2+4*s+1)=-(s+1)^4*(5*s^2-4*s+1) := by ring

theorem hurwitz_genus_arithmetic :
    (-2 : ℤ)*6+(6-2)+(6-3)+(6-3) = -2 := by norm_num

#print axioms hurwitz_branch_identity
#print axioms hurwitz_genus_arithmetic

end InverseGalois

namespace InverseGalois

-- Arithmetic of the explicit rank-positive quotient; not a proof of rank or degeneration.
theorem hurwitz_explicit_quotient_arithmetic :
    (45181 : ℕ)*157=7093417 ∧ 376957=7^4*157 ∧
    3*331776=4*248832 ∧ 376957-331776=45181 := by norm_num

theorem hurwitz_torsion_bound_arithmetic : Nat.gcd 16 12 = 4 := by decide

#print axioms hurwitz_explicit_quotient_arithmetic
#print axioms hurwitz_torsion_bound_arithmetic

end InverseGalois

namespace InverseGalois

-- Exact arithmetic of the two conics and point-count bound, not a full rank proof.
theorem original_biquadratic_descent_point :
    (103077 : ℤ)^2 + 39*224183^2 = 4996875*628^2 ∧
    39*(273481^2-224183^2) = (7422987-4996875)*628^2 := by norm_num

theorem original_biquadratic_torsion_bound : Nat.gcd 8 20 = 4 := by decide

#print axioms original_biquadratic_descent_point
#print axioms original_biquadratic_torsion_bound

end InverseGalois

namespace InverseGalois

-- Abstract core of the two-step Hochschild--Serre filtration argument.
-- The geometric cohomology hypotheses are proved mathematically in ROUND-39.md.
theorem two_step_normalized_annihilation
    {M B : Type*} [AddCommGroup M] [AddCommGroup B]
    (f : M →+ M) (ev : M →+ B) (s : B →+ M)
    (F₁ : AddSubgroup M)
    (hsec : ∀ b : B, ev (s b) = b)
    (hfix : ∀ b : B, f (s b) = s b)
    (hev : ∀ x : M, ev (f x) = ev x)
    (h₁ : ∀ x : M, ev x = 0 → f x ∈ F₁)
    (h₂ : ∀ x : M, x ∈ F₁ → ev x = 0 → f x = 0)
    (x : M) : f (f x) = s (ev x) := by
  have hz : ev (x - s (ev x)) = 0 := by
    rw [map_sub, hsec, sub_self]
  have hm : f (x - s (ev x)) ∈ F₁ := h₁ _ hz
  have hz' : ev (f (x - s (ev x))) = 0 := by
    rw [hev, hz]
  have hh := h₂ _ hm hz'
  have hh' : f (f x) - s (ev x) = 0 := by
    simpa only [map_sub, hfix] using hh
  exact sub_eq_zero.mp hh'

-- Algebraic part of recovering both coordinates from diagonal and anti-diagonal.
theorem doubled_pair_from_diagonal_anti
    {A : Type*} [AddCommGroup A] (H : AddSubgroup (A × A))
    (hd : ∀ x : A, (x,x) ∈ H)
    (ha : ∀ x : A, (x,-x) ∈ H)
    (a b : A) : (a+a,b+b) ∈ H := by
  have h := H.add_mem (hd (a+b)) (ha (a-b))
  change (a+b+(a-b), a+b+ -(a-b)) ∈ H at h
  have h₁ : a+b+(a-b)=a+a := by abel
  have h₂ : a+b+ -(a-b)=b+b := by abel
  rw [h₁,h₂] at h
  exact h

def dyadicForm (a b c d e f : Bool) : Bool :=
  ((a && d) != (b && f)) != (c && e)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
theorem dyadic_no_isotropic_plane :
    ∀ a b c d e f : Bool,
      (a,b,c) ≠ (false,false,false) →
      (d,e,f) ≠ (false,false,false) →
      (a,b,c) ≠ (d,e,f) →
      dyadicForm a b c a b c = true ∨
      dyadicForm a b c d e f = true ∨
      dyadicForm d e f d e f = true := by decide

theorem ramified_quartic_norm :
    (65 : ℤ)^2 - 16*65 = 65*7^2 ∧
    (7/4 : ℚ)^2 + 1 = 65/16 := by norm_num

theorem quadratic_rank_gain_point_identity :
    (2041 : ℚ)*(49/32800)^2 =
      (65/2624)*(1/4)*(1/4+62208/128125) ∧
    (2041 : ℚ)*(734540625/8)^2 =
      (14990625/4)*(14990625/4-4996875)*(14990625/4-7422987) := by norm_num

#print axioms two_step_normalized_annihilation
#print axioms doubled_pair_from_diagonal_anti
#print axioms dyadic_no_isotropic_plane
#print axioms ramified_quartic_norm
#print axioms quadratic_rank_gain_point_identity

end InverseGalois

namespace InverseGalois

-- Finite coordinate recovery, applied to the congruence layers.
theorem pi_full_of_private_coordinates
    {ι G : Type*} [Fintype ι] [DecidableEq ι] [Group G]
    (H : Subgroup (ι → G))
    (h : ∀ (i : ι) (a : G), (fun j => if j = i then a else 1) ∈ H) :
    H = ⊤ := by
  classical
  apply top_unique
  intro x hx
  have aux : ∀ s : Finset ι, (fun j => if j ∈ s then x j else 1) ∈ H := by
    intro s
    induction s using Finset.induction_on with
    | empty =>
      simpa using (H.one_mem : (1 : ι → G) ∈ H)
    | @insert i s his ih =>
      have hm := H.mul_mem (h i (x i)) ih
      have heq : (fun j => if j ∈ insert i s then x j else 1) =
          (fun j => if j = i then x i else 1) *
          (fun j => if j ∈ s then x j else 1) := by
        funext j
        by_cases hji : j = i
        · subst j
          simp [his, Pi.mul_apply]
        · simp [hji, Pi.mul_apply]
      rw [heq]
      exact hm
  simpa using aux Finset.univ

-- Numerator identity for the Fricke conic parametrization.
theorem fricke_norm_identity (c d u : ℚ) :
    (c*(1+d*u^2))^2-d*(2*c*u)^2=c^2*(1-d*u^2)^2 := by ring

-- Three conjugates of E12 span the trace-zero space after inverting 2.
theorem trace_zero_span_coefficients (a b c : ℤ) :
    (-a-c)*(-1)+(a-c)=2*a ∧
    (-a-c)+(a-c)+(2*b+2*c)=2*b ∧
    (-a-c)*(-1)+(a-c)*(-1)=2*c ∧
    (-a-c)+(a-c)*(-1)=-(2*a) := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem modular_nonsquare_certificates :
    (7 : ℕ)^11 % 23 = 22 ∧ 7^36 % 73 = 72 ∧
    2^168 % 337 = 1 ∧ 3^168 % 337 = 1 ∧
    7^168 % 337 = 1 ∧ 5^168 % 337 = 336 := by norm_num

theorem modular_twist_squareclasses :
    (-23 : ℤ)*(-46)=2*23^2 ∧
    73*146=2*73^2 ∧ 337*19=6403 ∧
    12^2-19=125 := by norm_num

theorem modular_frobenius_discriminants :
    (7 : ℕ)^11 % 23=22 ∧
    33^36 % 73=72 ∧ 97^168 % 337=336 := by norm_num

#print axioms pi_full_of_private_coordinates
#print axioms fricke_norm_identity
#print axioms trace_zero_span_coefficients
#print axioms modular_nonsquare_certificates
#print axioms modular_twist_squareclasses
#print axioms modular_frobenius_discriminants

end InverseGalois

namespace InverseGalois

-- The trivial-coefficient cup of the two coordinate characters
-- cannot be a coboundary: a coboundary is symmetric on an abelian group.
theorem additive_coboundary_symmetric
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (b : A → M) (x y : A) :
    b x + b y - b (x+y) = b y + b x - b (y+x) := by
  rw [add_comm (b x) (b y), add_comm x y]

theorem cross_cup_not_coboundary
    {F : Type*} [Field F] :
    ¬ ∃ b : F × F → F, ∀ x y : F × F,
      x.1 * y.2 = b x + b y - b (x+y) := by
  rintro ⟨b, h⟩
  have hc := (h (1,0) (0,1)).trans
    ((additive_coboundary_symmetric b (1,0) (0,1)).trans
    (h (0,1) (1,0)).symm)
  have h10 : (1 : F) = 0 := by simpa using hc
  exact one_ne_zero h10

theorem mixed_legendre_arithmetic :
    (4 : ℤ)^2 - 4*7 = -12 ∧
    (0 : ℤ)^2 - 4*7 = -28 ∧
    (31 : ℕ) % 5 = 1 ∧
    (40 : ℕ) % 5 = 0 ∧
    (40 : ℕ) % 25 ≠ 0 ∧
    (7200 : ℕ)*5^9 = 14062500000 := by norm_num

theorem two_coordinate_character_det
    {F : Type*} [Field F] (a b c : F) (ha : a ≠ 0) (hc : c ≠ 0) :
    a*c - 0*b ≠ 0 := by
  simpa using mul_ne_zero ha hc

#print axioms additive_coboundary_symmetric
#print axioms cross_cup_not_coboundary
#print axioms mixed_legendre_arithmetic
#print axioms two_coordinate_character_det

end InverseGalois

namespace InverseGalois

-- Abstract restriction-corestriction core, including p-primary exponent rings
-- when the index is represented by a unit. No Galois cohomology is axiomatized here.
theorem zero_of_unit_transfer
    {R M N : Type*} [CommRing R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] (res : M →+ N) (cor : N →+ M)
    (d : R) (hd : IsUnit d)
    (h : ∀ x : M, cor (res x) = d • x)
    (x : M) (hx : res x = 0) : x = 0 := by
  have hs : d • x = 0 := by
    rw [← h x, hx, map_zero]
  obtain ⟨u, rfl⟩ := hd
  calc
    x = (1 : R) • x := (one_smul R x).symm
    _ = ((↑(u⁻¹) : R) * (↑u : R)) • x := by simp
    _ = (↑(u⁻¹) : R) • ((↑u : R) • x) := mul_smul _ _ _
    _ = 0 := by rw [hs, smul_zero]

-- Norm-one powers preserve the prescribed quadratic Fricke descent.
theorem fricke_power_descent
    {F : Type*} [CommRing F] (b z w : F)
    (h : z*w=1) (n : ℕ) :
    (b*z^n)*(b*w^n)=b^2 := by
  calc
    (b*z^n)*(b*w^n)=b^2*(z*w)^n := by rw [mul_pow]; ring
    _=b^2 := by simp [h]

-- A geometric cusp generator of order dividing p is killed by p-fold base change.
theorem cusp_power_annihilation
    {G : Type*} [Group G] (g : G) (p n : ℕ)
    (h : g^p=1) : g^(p*n)=1 := by
  rw [pow_mul, h, one_pow]

theorem fricke_cm_values :
    (64 : ℕ)^2=2^12 ∧ 27^2=3^6 ∧ 7^2=7^2 ∧
    (64+16)^3=64*8000 ∧
    (27+27)*(27+3)^3=27*54000 ∧
    (7^2+13*7+49)*(7^2+5*7+1)^3=7*16581375 := by norm_num

theorem explicit_mixed_repair_numeric :
    (243 : ℕ)>2*121 ∧ 30%5=0 ∧ 60%5=0 ∧
    30%25≠0 ∧ 60%25≠0 ∧
    (7 : ℕ)%5=2 ∧ 31%5=1 ∧ 61%5=1 ∧
    (7200 : ℕ)*5^9=14062500000 := by norm_num

#print axioms zero_of_unit_transfer
#print axioms fricke_power_descent
#print axioms cusp_power_annihilation
#print axioms fricke_cm_values
#print axioms explicit_mixed_repair_numeric

end InverseGalois

namespace InverseGalois

-- Polynomial core of the associative projective Cartan coordinate law.
-- The actual law divides the displayed numerators by unit denominators.
theorem projective_cartan_associativity_numerators
    {R : Type*} [CommRing R] (d x y z : R) :
    x+y+z*(1+d*x*y)=y+z+x*(1+d*y*z) ∧
    1+d*x*y+d*(x+y)*z=1+d*y*z+d*x*(y+z) := by
  constructor <;> ring

theorem projective_cartan_nonabelian_kernel_checks :
    (1+5*5+5^4 : ℕ)%125=26 ∧
    (1-25 : ℤ)%125=101 ∧
    (5^3 : ℕ)%125=0 ∧
    (26 : ℕ) ≠ 101 := by norm_num

theorem nonabelian_mixed_extension_order :
    (7200 : ℕ)*5^21=3433227539062500000 := by norm_num

theorem fixed_parameter_pole_check :
    (64*31^5 : ℕ)%31^5=0 ∧
    (64*31^5 : ℕ)%31^6≠0 ∧
    (64*31^5+16 : ℕ)%31=16 := by norm_num

#print axioms projective_cartan_associativity_numerators
#print axioms projective_cartan_nonabelian_kernel_checks
#print axioms nonabelian_mixed_extension_order
#print axioms fixed_parameter_pole_check

end InverseGalois

namespace InverseGalois

-- Ramification over the elliptic j-value 1728 in X0(2).
theorem x02_j_branch_identity (t : ℚ) :
    (t+16)^3-1728*t=(t-8)^2*(t+64) := by ring

-- The normalized cusp coordinate for the Tate period.
theorem x02_tate_normalization (w : ℚ) :
    (4096*w+16)^3=4096*(1+256*w)^3 := by ring

-- Numerator identity for the quadratic-conjugate power map.
theorem quadratic_pair_power_numerator
    {R : Type*} [CommRing R] (a x y : R) :
    (a*(x-y))^2-a^2*(x+y)^2= -4*a^2*x*y := by ring

theorem mathieu_anchor_order :
    (2688 : ℕ)=2^7*3*7 ∧ 2688%5≠0 ∧ 2688%11≠0 ∧ 2688%23≠0 := by norm_num

theorem mixed_soluble_kernel_arithmetic :
    (2 : ℕ)^3%7=1 ∧ 2%7≠1 ∧
    (7200 : ℕ)*5^9*21=295312500000 ∧
    (10200960 : ℕ)*5*11*23=12904214400 := by norm_num

theorem fermat_prime_torsion_orders :
    (5 : ℕ)-1=2^2 ∧ 17-1=2^4 ∧ 257-1=2^8 ∧ 65537-1=2^16 := by norm_num

#print axioms x02_j_branch_identity
#print axioms x02_tate_normalization
#print axioms quadratic_pair_power_numerator
#print axioms mathieu_anchor_order
#print axioms mixed_soluble_kernel_arithmetic
#print axioms fermat_prime_torsion_orders

end InverseGalois

namespace InverseGalois

-- Numerical parity core of the alternating-vector cyclic detector.
theorem even_cycle_weight_parity (m : ℕ) :
    (2*m)%4=2 ↔ m%2=1 := by omega

-- Two adjacent entries in a binary alternating cycle have opposite values.
theorem binary_adjacent_sum :
    ∀ a b : Bool, a ≠ b → (if a then 1 else 0 : ℕ) +
      (if b then 1 else 0 : ℕ) = 1 := by decide

-- Passing to a direct summand preserves a vanishing ambient obstruction.
theorem zero_of_split_additive_injection
    {M N : Type*} [AddCommGroup M] [AddCommGroup N]
    (i : M →+ N) (r : N →+ M) (h : ∀ x : M, r (i x) = x)
    (x : M) (hx : i x = 0) : x = 0 := by
  rw [← h x, hx, map_zero]

theorem alternating_polynomial_degrees :
    (25 : ℕ) = 5^2 ∧ (25-1)%6=0 ∧
    (625 : ℕ)=5^4 ∧ (625-1)%12=0 ∧
    (3*5 : ℕ)%7≠0 := by norm_num

#print axioms even_cycle_weight_parity
#print axioms binary_adjacent_sum
#print axioms zero_of_split_additive_injection
#print axioms alternating_polynomial_degrees

end InverseGalois

namespace InverseGalois

theorem inverse_additivity_ring_identity
    {R : Type*} [CommRing R] (b c : R) :
    b*(1+b)*(1+c)-b-(1+b)*(b*c-1)=b^2+b+1 := by ring

theorem round46_group_orders :
    (60 : ℕ)*168*5616=56609280 ∧
    2*16^2*16*(16^2-1)=2088960 := by norm_num

#print axioms inverse_additivity_ring_identity
#print axioms round46_group_orders

end InverseGalois

namespace InverseGalois

-- Exact twisted Mestre derivative-square certificate, cleared denominators.
theorem round47_twisted_mestre (x : ℚ) :
    (-6724*x^3+16236*x)*(x^5-6*x^3+8*x) -
      (5*x^4-18*x^2+8)*(-1681*x^4+8118*x^2-8712) =
      (-41*x^4+174*x^2-264)^2 := by ring

theorem round47_orders :
    (60 : ℕ)*360=21600 ∧ 120*720=86400 ∧
    131072=2^17 := by norm_num

#print axioms round47_twisted_mestre
#print axioms round47_orders

end InverseGalois

namespace InverseGalois

-- Exact simplification of the S3 quotient map in Koenig section 5.4.
theorem round48_anharmonic_numerator (y : ℚ) :
    528125*y^6-1584375*y^5-2087394*y^4+6815413*y^3-
      2087394*y^2-1584375*y+528125 =
    528125*(y^2-y+1)^3-5256144*y^2*(y-1)^2 := by ring

-- Trace-zero cubic: two differences recover the quadratic coefficient.
theorem round48_cubic_difference (u v w : ℚ) :
    (u-v)^2-(u-v)*(u-w)+(u-w)^2+
      3*(u*v+u*w+v*w)=(u+v+w)^2 := by ring

theorem round48_special_parameter :
    (4/751689 : ℚ) -
       (4*5256144/396985753125)*(-23/27) =
        6674108/132328584375 := by norm_num

theorem round48_order_certificate :
    (20160 : ℕ)*6=120960 ∧
    7+14=21 ∧ 1+5+15=21 := by norm_num

#print axioms round48_anharmonic_numerator
#print axioms round48_cubic_difference
#print axioms round48_special_parameter
#print axioms round48_order_certificate

end InverseGalois

namespace InverseGalois

theorem round49_local_capacity :
    (3701 : ℕ) % 25 = 1 ∧ 3701 % 125 ≠ 1 := by norm_num

theorem round49_outer_norm :
    (1/2 : ℚ)^2 - 69*(1/2)^2 = -17 := by norm_num

theorem round49_outer_square :
    (-3 : ℤ) * (-23) = 69 := by norm_num

#print axioms round49_local_capacity
#print axioms round49_outer_norm
#print axioms round49_outer_square

end InverseGalois

namespace InverseGalois

-- Algebraic core of the centralizer orbit certificate.
theorem round50_centralizer_orbit_injective
    {G : Type*} [Group G] (a b : G)
    (h : ∀ g : G, g * a = a * g → g * b = b * g → g = 1)
    (u v : G) (hu : u * a = a * u) (hv : v * a = a * v)
    (heq : u * b * u⁻¹ = v * b * v⁻¹) : u = v := by
  have hv' : v⁻¹ * a = a * v⁻¹ := by
    calc
      v⁻¹ * a = v⁻¹ * (a * v) * v⁻¹ := by group
      _ = v⁻¹ * (v * a) * v⁻¹ := by rw [← hv]
      _ = a * v⁻¹ := by group
  have ha : (v⁻¹ * u) * a = a * (v⁻¹ * u) := by
    calc
      (v⁻¹ * u) * a = v⁻¹ * (u * a) := by group
      _ = v⁻¹ * (a * u) := by rw [hu]
      _ = (v⁻¹ * a) * u := by group
      _ = (a * v⁻¹) * u := by rw [hv']
      _ = a * (v⁻¹ * u) := by group
  have hb : (v⁻¹ * u) * b = b * (v⁻¹ * u) := by
    calc
      (v⁻¹ * u) * b = v⁻¹ * (u * b * u⁻¹) * u := by group
      _ = v⁻¹ * (v * b * v⁻¹) * u := by rw [heq]
      _ = b * (v⁻¹ * u) := by group
  have hh := h (v⁻¹ * u) ha hb
  calc
    u = v * (v⁻¹ * u) := by group
    _ = v := by rw [hh, mul_one]

theorem round50_rigidity_arithmetic :
    (241920 : ℕ) = 360*672 ∧
    241920=7560*32 ∧
    1008-672=336 ∧ 336<672 ∧
    32*4=128 ∧ 1024=16*64 := by norm_num

theorem round50_outer_genus :
    (12 : ℚ)*(-2+(1-1/2)+(1-1/2)+(1-1/6)) = -2 := by norm_num

#print axioms round50_centralizer_orbit_injective
#print axioms round50_rigidity_arithmetic
#print axioms round50_outer_genus

end InverseGalois
