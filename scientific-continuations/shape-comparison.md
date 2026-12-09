# A separate scientific comparison: prescribed versus autonomous deformation

Editorial summary of KN01's explicit comparison of existing GT04 and GT02 formulae. [Collection](README.md)

The public [GT04-08 scientific text](https://github.com/YBrighter/ai-native-science/blob/9697bb2dbbf73d94b32d9546d91a97e7ce54b08d/research-resources/research-trajectories/sources/gt04-08.zh.md) establishes an externally prescribed potential-flow inertial response in its regular nonrelativistic model. At a reference point, for equal mass-normalized material state and symmetric deformation matrices A, the relevant quadratic moment is I=|Ax|². The public [GT02-19 text](https://github.com/YBrighter/ai-native-science/blob/9697bb2dbbf73d94b32d9546d91a97e7ce54b08d/research-resources/research-trajectories/sources/gt02-19.zh.md) instead introduces an actual quantum coordinate and its fixed conserved momentum P, with positive input J. The internal Hamiltonian is H(P)=H_m+(P+D)²/(2J); its P=0 ground state is not the bare material ground state. Let X=J+I, B=1+vvᵀ/J, a=v/X, v=Ax. Under the source's regularity and isolated positive ground-state assumptions, its inverse band inertia is

$$C=\langle X^{-1}\rangle_0+\inf_\eta\int \mu(\nabla\eta+a)^TB(\nabla\eta+a)\,dx.$$

In two dimensions choose v_+=(x,y) and v_−=(x,−y). Both are potential flows and I=x²+y² pointwise. For the same reference bare material state they give the same external moment. But the normalized autonomous connection has

$$\operatorname{curl}(v_+/X)=0,\qquad\operatorname{curl}(v_-/X)=\frac{4xy}{(J+x^2+y^2)^2}.$$

The first has potential ½log(X/J); the second is not globally a gradient. Under the specified joint-state conditions, one has no phase-gradient gap and the other has a strictly positive gap relative to its own harmonic-mean inverse inertia. The joint ground states may differ, so no ordering of absolute effective inertias follows. The example concretizes GT02-19's existing affine classification; it does not introduce a new physics theorem or a generated gravitational degree of freedom. [Symbolic check](evidence/kn01/KN01_replay.py) · [Output](evidence/kn01/KN01_checks.json).

The [recorded research trajectory](https://github.com/YBrighter/ai-native-science/blob/9697bb2dbbf73d94b32d9546d91a97e7ce54b08d/research-resources/research-trajectories/02-external-response-to-quantum-shape.md) describes the actual transition from an externally specified response problem to an autonomous quantum deformation problem. This note clarifies a scientific relationship between the models, not a proof that one caused the other or that the different models can simply be merged.
