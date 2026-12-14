---
layout: post
title: "Lecture 04.90: Recent Advances (2022–2026) — Metrics Between Shapes"
lang: en
lang-ref: lecture-04-90
chapter: 4
lecture: 90
order: 90
lesson_type: optional
categories: [chapter04]
tags: [optional, recent-advances, metric, gromov-hausdorff, bottleneck, interleaving]
description: "Optional notes: metric spaces meet GH, bottleneck, interleaving, and latent geometry. Not a theory translation."
---

Suppose two structural biologists hand you 3D atomic coordinates for two proteins—one recorded in Tokyo, the other in Boston, rotated arbitrarily in space and with a different number of atoms. You want to answer a deceptively simple question: *how far apart are these two shapes?* Ordinary Euclidean distance only compares two points living in the same coordinate frame. To compare **entire metric spaces** without cheating via arbitrary coordinates, mathematicians lifted the metric axioms one floor up—inventing **Hausdorff**, **Gromov–Hausdorff**, and **interleaving** distances.

**Optional notes.** The three metric axioms, completeness, and metric equivalence stay as in Chapter 04. We watch them measure *distances between spaces*, not only between points, across 2022–2026 research. The theory track is in Vietnamese; this English page holds recent-advance notes only.

---

## Key ideas: Lifting Metric Geometry from Points to Entire Spaces

Chapter 04 teaches that a metric $$d(x,y)$$ frees geometry from Cartesian coordinates. Modern shape analysis applies that exact idea at the *space* level across three main parts:

1. **Hausdorff Distance $$d_H$$ (Same Ambient Space):** Given two subsets $$A, B$$ inside one metric space $$Z$$, $$d_H(A,B)$$ is the smallest radius $$r$$ such that every point of $$A$$ lies within $$r$$ of $$B$$ *and* every point of $$B$$ lies within $$r$$ of $$A$$. It is coordinate-dependent on how $$A$$ and $$B$$ sit inside $$Z$$.
2. **Gromov–Hausdorff Distance $$d_{GH}$$ (Intrinsic Shape Comparison):** What if $$X$$ and $$Y$$ do not share an ambient space (or have different rotations/embeddings)? Gromov–Hausdorff takes the infimum of $$d_H(\varphi(X), \psi(Y))$$ over *all* isometric embeddings into any common metric space $$Z$$—equivalently, half the minimum **distortion** of any correspondence $$R \subseteq X \times Y$$! Thus $$d_{GH}(X, Y) = 0$$ iff compact spaces $$X$$ and $$Y$$ are **isometric**.
3. **Interleaving Distance $$d_I$$ (Metrics on Algebraic Invariants):** When shapes are summarized by persistence modules or Reeb graphs, the interleaving distance measures the smallest scale shift $$\varepsilon$$ needed to weave morphisms back and forth between two modules—turning an entire category of topological summaries into a metric space!

---

## 📖 Overview

A metric on $$X$$ measures pairs of points. Modern data science needs a second layer: measuring pairs of **spaces**. Gromov–Hausdorff, bottleneck, Wasserstein on diagrams, and interleaving on persistence modules are these “space-level” metrics — and they exploded in 2023–2026.

![Hausdorff distance](https://upload.wikimedia.org/wikipedia/commons/2/21/Hausdorff_distance_sample.svg)
*Hausdorff distance between two sets in one ambient space — the step before Gromov–Hausdorff. Source: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hausdorff_distance_sample.svg)*

---

## 🎯 Intuition

Hausdorff $$d_H(A,B)$$ asks: how well is every point of $$A$$ approximated by $$B$$ (and conversely)? Gromov–Hausdorff drops the demand that $$A$$ and $$B$$ already sit in one space: we may *choose a placement* before measuring $$d_H$$. That is Lecture 04.02’s “equivalent metrics”, lifted one level.

### Worked Example (Step by Step): Computing $$d_H$$ vs. $$d_{GH}$$ by Hand on Tiny Point Sets

Check both distances explicitly to feel the difference between *ambient position* and *intrinsic shape*:

**Part A — Hausdorff distance $$d_H$$ in $$\mathbb{R}$$.** Let $$A = \{0, 2\}$$ and $$B = \{0, 1, 3\}$$:
- Worst-case distance from $$A$$ to $$B$$: $$d(0, B) = 0$$; $$d(2, B) = \min(\vert 2-0\vert, \vert 2-1\vert, \vert 2-3\vert) = 1 \implies \max_{a\in A} d(a, B) = 1$$.
- Worst-case distance from $$B$$ to $$A$$: $$d(0, A) = 0$$; $$d(1, A) = 1$$; $$d(3, A) = \vert 3-2\vert = 1 \implies \max_{b\in B} d(b, A) = 1$$.
- Therefore: $$d_H(A, B) = \max(1, 1) = \mathbf{1}$$.

**Part B — Gromov–Hausdorff distance $$d_{GH}$$ via correspondence distortion.** Recall that for compact metric spaces, $$d_{GH}(X, Y) = \frac{1}{2}\inf_R \operatorname{dis}(R)$$ over surjective correspondences $$R \subseteq X \times Y$$, where $$\operatorname{dis}(R) = \sup_{(x,y),(x',y')\in R} \vert d_X(x,x') - d_Y(y,y')\vert$$.
- Compare two 2-point spaces: $$X = \{x_1, x_2\}$$ with $$d_X(x_1, x_2) = 2$$, and $$Y = \{y_1, y_2\}$$ with $$d_Y(y_1, y_2) = 5$$.
- Under the bijection $$R = \{(x_1, y_1), (x_2, y_2)\}$$, the only nonzero pairwise distance difference is $$\vert 2 - 5\vert = 3$$, so $$\operatorname{dis}(R) = 3$$ and:

$$
d_{GH}(X, Y) = \frac{1}{2} \times 3 = \mathbf{1.5}.
$$

- **The punchline on rigid motion:** place $$X = \{0, 2\}$$ and $$X' = \{100, 102\}$$ in $$\mathbb{R}$$. Their ambient Hausdorff distance is $$d_H(X, X') = \mathbf{100}$$ (miles apart!), yet their Gromov–Hausdorff distance is $$d_{GH}(X, X') = \mathbf{0}$$ because $$d_X(0,2) = d_{X'}(100,102) = 2$$!

### Explanation: Lifting Metrics from Points to Entire Spaces

1. **Separate *where* a shape sits from *what* it is:** $$d_H$$ penalizes translations and rotations; $$d_{GH}$$ mods out every rigid motion and ambient coordinate frame, comparing pure pairwise distance tables.
2. **Pay the computational price with algebraic proxies:** computing exact $$d_{GH}$$ between large point clouds is NP-hard! That is why mathematicians bound it from below using fast computable invariants like persistent homology: $$d_B(\mathrm{Dgm}(X), \mathrm{Dgm}(Y)) \le d_{GH}(X, Y)$$.
3. **Add labels and colors without losing stability:** real molecules carry atom types (C, N, O). 2024–2025 chromatic Gromov–Hausdorff metrics require correspondences to match same-colored atoms while preserving triangle inequality and stability.
4. **Lift metrics one step further to modules and Reeb graphs:** the interleaving distance $$d_I$$ compares persistence modules directly via $$\varepsilon$$-shifts, letting statisticians build rigorous confidence regions around shapes (Pegoraro et al., 2026).

**Quick check.** If $$X$$ is a single point ($$\operatorname{diam}(X) = 0$$) and $$Y$$ is any compact metric space of diameter $$D$$, what is $$d_{GH}(X, Y)$$? The only correspondence pairs the single point of $$X$$ with every point of $$Y$$, whose maximum distance difference is $$\vert 0 - D\vert = D$$, so $$d_{GH}(X, Y) = \mathbf{D/2}$$!

---

## 📐 Four concrete advances

### 1. GH stability for labeled sets and generalized landscapes

Fu et al. (2025) prove that persistent homology of labeled sets is Gromov–Hausdorff stable, and they introduce generalized landscapes. This is completeness + continuity at the space level: a Cauchy sequence of point clouds yields a Cauchy sequence of barcodes.

- Yaoying Fu, Evgeniya Lagoda, Shiying Li, Tom Needham, Lander Ver Hoef, *Persistent Homology for Labeled Datasets: Gromov–Hausdorff Stability and Generalized Landscapes*, arXiv:2512.08794 (2025).

### 2. GH-type metrics for coloured / molecular data

Wee, Gong, Tuschmann, and Xia (2024) use a cohomology-based Gromov–Hausdorff metric to quantify molecular similarity. Draganov, Rosenmeier, and Zava (2025) define GH distance between *chromatic metric pairs* and prove stability for “six-pack” invariants. The metric is no longer Euclidean on $$\mathbb{R}^d$$ — the Chapter 04 slogan “many metrics, one topology”.

- JunJie Wee, Xue Gong, Wilderich Tuschmann, Kelin Xia, *A cohomology-based Gromov–Hausdorff metric approach for quantifying molecular similarity*, arXiv:2411.13887 (2024).
- Ondřej Draganov, Sophie Rosenmeier, Nicolò Zava, *Gromov–Hausdorff distance between chromatic metric pairs and stability of the six-pack*, arXiv:2507.17994 (2025).

### 3. Interleaving: a metric on modules, not only on diagrams

Interleaving distance compares two persistence modules by “sliding” them along the scale line. Papers in 2026 push both algorithms (Aoki; Farahbakhsh Touli–Hotz–Masood; Althaf–Chattopadhyay–Saeki) and confidence regions for Reeb graphs (Pegoraro–Conforti–Carrière). Formally
$$
d_I(M,N)=\inf\{\varepsilon\ge 0: M,N\text{ are }\varepsilon\text{-interleaved}\}.
$$
This is an (extended) metric on a category — completeness and computability are live Chapter 04 questions.

- Matteo Pegoraro, Alberto Conforti, Mathieu Carrière, *Building confidence regions for Reeb graphs using the interleaving distance*, arXiv:2607.08458 (2026).
- Elena Farahbakhsh Touli, Ingrid Hotz, Talha Bin Masood, *Towards Computing Average Merge Tree Based on the Interleaving Distance*, arXiv:2603.00783 (2026).

### 4. GH in neural latent space

Borde, Arroyo, Morales, Posner, and Dong (2023) use GH to *infer* products of model manifolds for latent geometry — Neural Latent Geometry Search. Metric spaces are not only inputs: they are hypotheses about the hidden space a network is learning.

- Haitz Sáez de Ocáriz Borde et al., *Neural Latent Geometry Search: Product Manifold Inference via Gromov–Hausdorff-Informed Bayesian Optimization*, arXiv:2309.04810 (2023).

---

## 🧠 Papers and references

- Munkres, *Topology*, Ch. 7.
- Burago–Burago–Ivanov, *A Course in Metric Geometry* (GH background).
- The arXiv items above.

## 🔗 Applications

Comparing two proteins that do not share a $$\mathbb{R}^3$$ frame (different alignments) requires GH or an alignment-invariant metric — the reason Chapter 04 separates “metric” from “coordinates”.

## Video tham khảo

- **xem trước** [An introduction to the Gromov-Hausdorff distance](https://www.youtube.com/watch?v=tvbkSt_QxnE) — Applied Algebraic Topology Network, English. The Gromov–Hausdorff distance, the metric between shapes that this note is about.
- [What is the distance between two sets of points? &#124; Hausdorff Distance](https://www.youtube.com/watch?v=zGKfU91-hU0) — CHALK, English. Hausdorff distance between two point sets, the simpler layer inside GH.
- [Week 6 Lecture 6C Interleaving Distance](https://www.youtube.com/watch?v=rXrLVH04FnA) — Vidit Nanda, English. Interleaving distance on persistence modules, not only on point clouds.

## 🧩 Exercises

1. Compute $$d_H$$ between $$\{0,1\}$$ and $$\{0,1,2\}$$ in $$\mathbb{R}$$.
2. In words, distinguish $$d_H$$ from $$d_{GH}$$ for two unit equilateral triangles in two different planes.
3. Why does $$d_I$$ use an $$\inf$$ rather than a $$\min$$? Relate this to completeness.
