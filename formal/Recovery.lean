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
