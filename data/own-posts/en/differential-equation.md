---
title: Differential Equations
genre: math
---

Differential equations are often taught by mixing together **types of equations**, **solution methods**, **theoretical foundations**, and **applications**, making it difficult to see the overall structure of the subject.

If we organize the field according to the **MECE** principle (Mutually Exclusive, Collectively Exhaustive), the clearest approach is to divide it into four major pillars:

- **What is being solved?** (Classification of equations)
- **How is it solved?** (Solution methods)
- **Why does the solution work?** (Theory)
- **What is it used for?** (Applications)

```text
Differential Equations
├── 1. Classification of Equations (What)
├── 2. Solution Methods (How)
├── 3. Theory (Why)
└── 4. Applications
```

---

# 1 Classification of Equations (What)

## 1.1 Ordinary Differential Equations (ODEs)

The unknown function depends on a single independent variable.

```math
\frac{dy}{dx}=f(x,y)
```

### First-Order ODEs

- Separable equations
- Homogeneous equations
- Exact equations
- First-order linear equations
- Bernoulli equations
- Riccati equations
- Clairaut equations
- Lagrange equations

### Higher-Order ODEs

- Second-order linear equations
- *n*th-order linear equations
- Euler (Cauchy–Euler) equations
- Higher-order nonlinear equations

### By Linearity

- Linear
- Nonlinear

### By Coefficients

- Constant-coefficient equations
- Variable-coefficient equations

### By Homogeneity

- Homogeneous
- Nonhomogeneous

---

## 1.2 Partial Differential Equations (PDEs)

The unknown function depends on multiple independent variables.

```math
u(x,y,t)
```

### Classification

#### Elliptic PDEs

- Laplace equation
- Poisson equation

#### Parabolic PDEs

- Heat equation

#### Hyperbolic PDEs

- Wave equation

#### Other PDEs

- Advection (Transport) equation
- Burgers' equation
- Navier–Stokes equations
- Schrödinger equation
- Maxwell's equations

---

# 2 Solution Methods (How)

## 2.1 Elementary Methods

- Separation of variables
- Integrating factor
- Exact equation method
- Homogeneous substitution
- Bernoulli transformation

---

## 2.2 Linear ODE Methods

- Characteristic equation
- Method of undetermined coefficients
- Variation of parameters
- Green's functions

---

## 2.3 Series Solutions

- Taylor series expansion
- Frobenius method
- Special functions

---

## 2.4 Integral Transforms

- Fourier transform
- Laplace transform
- Z-transform

---

## 2.5 PDE Solution Methods

- Separation of variables
- Method of characteristics
- Fourier series
- Fourier transform
- Green's functions
- Eigenfunction expansion

---

## 2.6 Numerical Methods

### Initial Value Problems (IVPs)

- Euler's method
- Improved Euler (Heun's) method
- Runge–Kutta methods
- Adams methods

### Boundary Value Problems (BVPs)

- Finite Difference Method (FDM)
- Finite Element Method (FEM)
- Finite Volume Method (FVM)
- Spectral methods

---

# 3 Theory (Why)

## 3.1 Existence of Solutions

- Existence theorems
- Uniqueness theorems
- Picard iteration

---

## 3.2 Properties of Solutions

- Stability
- Asymptotic stability
- Periodic solutions
- Conserved quantities (Invariants)

---

## 3.3 Linear Systems Theory

- Eigenvalues
- Eigenvectors
- Fundamental matrix
- State-space representation

---

## 3.4 Nonlinear Theory

- Equilibrium points
- Jacobian matrix
- Linearization
- Lyapunov stability
- Bifurcation theory
- Chaos

---

# 4 Applications

## Control Engineering

- Transfer functions
- State equations
- PID control
- Feedback control

---

## Electrical Circuits

- RC circuits
- RL circuits
- RLC circuits

---

## Mechanical Systems

- Vibrations
- Damping
- Resonance

---

## Fluid Dynamics

- Heat conduction
- Wave propagation
- Fluid flow

---

## Quantum Mechanics

- Schrödinger equation

---

## Economics and Biology

- Logistic equation
- Population models
- Epidemic models
- Black–Scholes equation

---

# Recommended Learning Roadmap

```text
Differential Equations
│
├─① First-Order ODEs
│   ├─Separation of variables
│   ├─Exact equations
│   ├─Integrating factors
│   └─Bernoulli equations
│
├─② Second-Order Linear ODEs
│   ├─Characteristic equations
│   ├─Method of undetermined coefficients
│   ├─Variation of parameters
│   └─Initial value problems
│
├─③ Connections to Linear Algebra
│   ├─Matrices
│   ├─Eigenvalues
│   └─State-space equations
│
├─④ Laplace Transform
│
├─⑤ Fourier Series
│
├─⑥ Fourier Transform
│
├─⑦ Partial Differential Equations
│   ├─Heat equation
│   ├─Wave equation
│   └─Laplace equation
│
├─⑧ Numerical Methods
│
└─⑨ Nonlinear Dynamics
    ├─Stability
    ├─Bifurcation
    └─Chaos
```

---

This organization covers nearly all of the material typically taught in undergraduate mathematics, engineering, and physics programs. By structuring the subject along the four dimensions of

> **Classification of Equations -> Solution Methods -> Theory -> Applications**

it provides a taxonomy that is close to being **MECE (Mutually Exclusive, Collectively Exhaustive)**.

---

# Differential equation

# Feature Structure

# ordinary or partial

(変数が1つか複数か)

# n階微分方程式

ではその中の導関数の最高階数をその微分方程式の階数という。

# 線形か否か

線形

yやuの従属変数とその導関数などが全て１次式である微分方程式


# 正規形・非正規形

# 連立か否か

$$
F(x, y, y', y'', ...,y^{(n)})=0\\
$$

$$
y^{(n)}=f(x, y, y', y'', ...,y^{(n-1)})\\但しF(x, y, y', y'', ... , y^{(n-1)})は一価関数。\\{}\\{}\\以上のように表せる場合、正規形と呼ぶ。
$$

 

常微分方程式は、偏微分方程式の特殊なケースと言えます。例えばニュートンの運動方程式は、未知関数の1つの変数tに関する微分しか含まない方程式です。一般に、未知関数の複数の変数に関する偏微分を含む方程式が、偏微分というわけです。
