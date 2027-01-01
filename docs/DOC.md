# Portfolio Surface

Section 1 notes: how to see $V(S_1, S_2)$ as a surface.

## Read this first

- $V(S_1, S_2)$ is a **surface**: each price pair maps to one portfolio value.
- Shares alone, $100 S_1 + 80 S_2$, make a **plane**.
- $\phi$ is a small **nonlinear ripple**, at most $\pm 50$.
- A **cross-section** fixes one price and walks along the other.
- A **contour** keeps $V$ fixed: same wealth, different price pairs.
- Straight parallel contours mean a plane. Curved contours mean the function is nonlinear.
- On this price window, $V$ still **looks** almost linear because $\phi$ is tiny next to thousands.

---

## 1. The model

$$
V(S_1, S_2) = w_1 S_1 + w_2 S_2 + \phi(S_1, S_2)
$$

- $S_1, S_2$: asset prices
- $w_1 = 100$, $w_2 = 80$: shares held
- $\phi(S_1, S_2) = 50 \sin(S_1 / 20) \cos(S_2 / 20)$: nonlinear interaction term

In code, with default $k = 50$:

```python
phi = k * np.sin(s1/20) * np.cos(s2/20)
```

This is the same $\phi$ used later for the surface, the contours, and the partial derivatives. The `/20` inside sine and cosine sets how quickly the ripple oscillates as prices change.

In practice, a term like $\phi$ can come from options, spread or basket derivatives, or nonlinear funding / margin costs. Correlation is not on that list: it changes how likely a joint price move is, not the value at given prices.

The job in this project is to analyze this model as given.

---

## 2. Two prices make a surface

A function of one variable is a curve. A function of two variables is a surface in 3D:

- floor axes: $S_1$ and $S_2$
- height: $V$, the portfolio value at those prices

Shares alone give a plane. $\phi$ bends that plane. Because the bend changes from place to place, the slopes $\partial V / \partial S_1$ and $\partial V / \partial S_2$ also change from place to place.

![3D view of shares, phi, and the full portfolio](img/portfolio_3d_phi.png)

- Left: shares alone, a plane
- Middle: $\phi$ alone, clearly curved, between $-50$ and $+50$
- Right: full $V$, plane + $\phi$. It looks almost like the left panel because $\pm 50$ is tiny next to values of several thousand

---

## 3. Cross-section: cut the surface

If you fix $S_2$ and walk in the $S_1$ direction, you trace a **curve**, a cross-section of the surface. The slope of that curve is $\partial V / \partial S_1$.

Quiz: walking in $S_1$ with $S_2$ fixed traces **a curve (cross-section of the surface)**.

![Cross-sections reveal the shape of each surface](img/image.png)

On the bowl, a vertical cut is a parabola and a horizontal cut is a circle. On the plane, every cut is a straight line with constant slope.

---

## 4. Heatmap: look at the surface from above

Each pixel is one price pair. Color is $V$: purple = lower, yellow = higher.

![Portfolio value heatmap around (100, 100)](img/portfolio_heatmap.png)

Grid: center $(100, 100)$, `range_size=40`, `num_points=50`. Color rises toward the top-right because $100 S_1 + 80 S_2$ dominates. $\phi$ only adds a small ripple.

---

## 5. Contour lines: same height, same wealth

A contour line joins all points with the **same** $V$. It is a horizontal cut of the surface, then viewed from above.

- Cross-section: fix $S_2$, vary $S_1$. You cut the surface into a curve.
- Contour: fix $V$, move in the $(S_1, S_2)$ plane.

![3D contour idea: bowl, portfolio surface, and top view](img/portfolio_contour_3d.png)

1. Bowl: the red circle is every point with $f = 2$.
2. Portfolio: the red curve is every price pair with $V = 18000$. The dashed red line on the floor is that same curve seen from above.
3. Top view: the contour map.

![Contour lines of portfolio value](img/portfolio_contours.png)

On this surface the contours are nearly straight and tilted. They slope more steeply than $45^\circ$ because $w_1 = 100 \gt w_2 = 80$: if $S_1$ rises, $S_2$ must fall more to keep $V$ unchanged.

The contour $V = 18{,}000$ is the set of price pairs that leave wealth unchanged. At $(100, 100)$, the portfolio is worth about $17{,}986$. If both prices rise together, you move to higher contours.

Quiz: straight parallel contours mean **the function is linear (a plane)**. After $\phi$ is added, contours become curved.

---

## 6. What $\phi$ adds, and why it curves the surface

![Portfolio contours and the interaction term](img/nonlinear_adds.png)

Grid: center $(100, 100)$, `range_size=60`, `num_points=160`. Dots mark current prices.

**Left:** contours of full $V$. They look almost straight because the share plane dominates. On this map, $V$ runs from $7{,}181$ to $28{,}793$.

**Right:** only the leftover

$$
V - (100 S_1 + 80 S_2) = \phi
$$

- blue: $\phi \gt 0$, $\phi$ adds value
- red: $\phi \lt 0$, $\phi$ subtracts value
- white: $\phi \approx 0$

At $(100, 100)$:

- shares alone: $18{,}000$
- `portfolio_value(100, 100)`: $17{,}986.40$
- $\phi \approx -13.60$

$\phi$ returns a scalar at each point, but that scalar **changes with the prices**. That is what creates curvature.

- Add a constant, e.g. $+50$: the plane only shifts up. Still flat.
- Add a degree-1 term, e.g. $+50 S_1$: the plane only tilts. Still flat.
- Add $\phi$: some points go up, others go down, by a wavy rule. The surface curves.

| Piece | Size on this map | Shape |
| --- | --- | --- |
| Shares $100 S_1 + 80 S_2$ | thousands to tens of thousands | plane, straight contours |
| Interaction $\phi$ | between $-50$ and $+50$ | wavy checkerboard |
| Full value $V$ | shares + $\phi$ | almost a plane, with a small ripple |

---

## 7. What to remember

1. $V(S_1, S_2)$ is a surface.
2. A slice with one price fixed is a cross-section; its slope is a partial derivative.
3. A contour is a constant-wealth path.
4. Linear portfolios have straight contours; $\phi$ makes them curved.
5. $\phi$ is nonlinear because it changes with prices in a non-linear way, even though each value of $\phi$ is just a number.
6. Here the curve is real but small, so many plots still look almost flat.

Every later risk surface, option prices, portfolio values, loss functions, is a function of several variables. Surfaces, slices, and contours are the geometric language for those problems.

---

## Implementation notes

### `portfolio_value` must accept arrays

`create_evaluation_grid` builds 2D price grids, then evaluates the whole surface:

```python
V_grid = portfolio_value(S1_grid, S2_grid)
```

### Error: `math.sin` / `math.cos` on a grid

```text
TypeError: only length-1 arrays can be converted to Python scalars
```

`math.sin` and `math.cos` accept one number. The grids are arrays. Use NumPy:

```python
phi = k * np.sin(s1 / 20) * np.cos(s2 / 20)
```

Then both calls work:

```python
portfolio_value(100, 100)          # one number
portfolio_value(S1_grid, S2_grid)  # full surface
```

---

# Section 2: Local Behavior at a Point

Section 1 looked at the whole surface. Now we zoom in on one market state and ask how $V$ changes if prices move a little.

## Read this first

- Pick the point $(S_1^{\ast}, S_2^{\ast}) = (100, 100)$. Both assets trade at 100.
- At that point, $V \approx 17{,}986$.
- The question is: if we nudge prices slightly from here, how does $V$ change?
- The two answers are the partial derivatives: slope in $S_1$, and slope in $S_2$.
- Those slopes come from the same $V$ and $\phi$ as in Section 1. The $\cos(S_1/20)$ terms appear only after differentiating $\phi$.

---

## 1. Zoom in on one point

Pick

$$
(S_1^{\ast}, S_2^{\ast}) = (100, 100)
$$

At this exact point, both assets trade at 100 dollars. The portfolio value here is about $17{,}986$ dollars.

The question: how does $V$ change if we nudge prices slightly from this point?

Local behavior describes how a function changes for small perturbations around a point. We care because:

1. Real market moves are often small.
2. Derivatives give linear approximations that are valid locally.
3. We can predict portfolio changes without recomputing the full function.

The partial derivatives at a point are the instantaneous rates of change.

---

## 2. Start from the same $V$ as Section 1

The partial derivative $\partial V / \partial S_1$ measures how $V$ changes when only $S_1$ changes, holding $S_2$ fixed. Likewise, $\partial V / \partial S_2$ holds $S_1$ fixed.

We keep the same model as before:

$$
V = w_1 S_1 + w_2 S_2 + k \sin(S_1 / 20)\cos(S_2 / 20)
$$

In code, the last term is:

```python
phi = k * np.sin(s1/20) * np.cos(s2/20)
```

For the numerical work we choose $w_1 = 100$, $w_2 = 80$, $k = 50$. The symbols stay general so the same derivation still works if those numbers change.

---

## 3. Differentiate the general model

Useful chain-rule facts:

$$
\frac{d}{dx}\sin\left(\frac{x}{20}\right) = \frac{1}{20}\cos\left(\frac{x}{20}\right)
$$

$$
\frac{d}{dx}\cos\left(\frac{x}{20}\right) = -\frac{1}{20}\sin\left(\frac{x}{20}\right)
$$

Hold $S_2$ fixed. Then $w_2 S_2$ is constant, $w_1 S_1$ contributes $w_1$, and only $\sin(S_1/20)$ changes inside the interaction term:

$$
\frac{\partial V}{\partial S_1} = w_1 + k \cdot \frac{1}{20} \cos\left(\frac{S_1}{20}\right)\cos\left(\frac{S_2}{20}\right)
$$

Hold $S_1$ fixed. Then $w_1 S_1$ is constant, $w_2 S_2$ contributes $w_2$, and only $\cos(S_2/20)$ changes:

$$
\frac{\partial V}{\partial S_2} = w_2 + k \cdot \sin\left(\frac{S_1}{20}\right) \cdot \left(-\frac{1}{20}\right)\sin\left(\frac{S_2}{20}\right)
$$

So the partial derivatives of our model are:

$$
\frac{\partial V}{\partial S_1} = w_1 + \frac{k}{20} \cos\left(\frac{S_1}{20}\right)\cos\left(\frac{S_2}{20}\right)
$$

$$
\frac{\partial V}{\partial S_2} = w_2 - \frac{k}{20} \sin\left(\frac{S_1}{20}\right)\sin\left(\frac{S_2}{20}\right)
$$

$\cos(S_1/20)$ is not a new model. It appears when we differentiate $\sin(S_1/20)$. The factor $k/20$ is $k$ times the chain-rule factor $1/20$.

### Generalized form

The $20$ is only the scale we chose for the ripple. If we write the interaction term with a free scale $a \gt 0$,

$$
V = w_1 S_1 + w_2 S_2 + k \sin\left(\frac{S_1}{a}\right)\cos\left(\frac{S_2}{a}\right)
$$

the same chain rule gives

$$
\frac{\partial V}{\partial S_1} = w_1 + \frac{k}{a} \cos\left(\frac{S_1}{a}\right)\cos\left(\frac{S_2}{a}\right)
$$

$$
\frac{\partial V}{\partial S_2} = w_2 - \frac{k}{a} \sin\left(\frac{S_1}{a}\right)\sin\left(\frac{S_2}{a}\right)
$$

- $w_1$ and $w_2$ set the baseline slopes from the shares.
- $k$ sets how large the extra slope from the interaction can be.
- $a$ sets how quickly that extra slope oscillates as prices change. A smaller $a$ makes the ripple tighter, and also makes $k/a$ larger.

Our report uses the special case $a = 20$. With $w_1 = 100$, $w_2 = 80$, $k = 50$, we have $k/20 = 2.5$:

$$
\frac{\partial V}{\partial S_1} = 100 + 2.5 \cos\left(\frac{S_1}{20}\right)\cos\left(\frac{S_2}{20}\right)
$$

$$
\frac{\partial V}{\partial S_2} = 80 - 2.5 \sin\left(\frac{S_1}{20}\right)\sin\left(\frac{S_2}{20}\right)
$$

Shares alone would give the constant slopes $w_1$ and $w_2$. The extra pieces come from the interaction term, so the slopes change from point to point.

---

## 4. Plug in the point $(100, 100)$

$$
\frac{100}{20} = 5
$$

- $\partial V / \partial S_1 \approx 100.20$
- $\partial V / \partial S_2 \approx 77.70$

The partial derivative $\partial V / \partial S_1 \approx 100.20$ means that if $S_1$ increases by <span>$</span>1 while $S_2$ stays fixed, the portfolio value increases by approximately <span>$</span>100.20. This is slightly more than $w_1 = 100$ because of the nonlinear $\phi$ term's contribution at this specific point.

The partial derivative $\partial V / \partial S_2 \approx 77.70$ means that if $S_2$ increases by <span>$</span>1 while $S_1$ stays fixed, the portfolio value increases by approximately <span>$</span>77.70. This is slightly less than $w_2 = 80$ because of the nonlinear $\phi$ term's contribution at this specific point.

If $S_1$ increases from <span>$</span>100 to <span>$</span>102 while $S_2$ stays at <span>$</span>100, the price step is $\Delta S_1 = 2$. Using the partial derivative at the starting point:

$$
\Delta V \approx 100.20 \times 2 = 200.40
$$

So $V$ increases by approximately <span>$</span>200.40. The number $100.20$ is a rate, dollars of $V$ per dollar of $S_1$. The change in $V$ is that rate times the size of the move.

Plugging $102$ into `compute_partial_derivatives` answers a different question. It returns the new slope at $(102, 100)$, not the change in portfolio value along the way from $100$ to $102$.

![Local behavior at (100, 100)](img/local_behavior.png)

The figure shows the same two slopes. Near $(100, 100)$, the orange line is the slope in $S_1$ and the blue line is the slope in $S_2$. The two cross-sections have tangents $100.20$ and $77.70$. The last panel plots true $V$ minus the tangent: the error is about $0$ at the point and grows as prices move farther away. On the cross-sections the curve and the tangent still look close, because the share plane dominates. The error panel is where the leftover bend becomes visible.

---

## 5. Local linear approximation

Near $(100, 100)$:

$$
\Delta V \approx 100.20\thinspace \Delta S_1 + 77.70\thinspace \Delta S_2
$$

This is the same first-order Taylor approximation written in vector form:

$$
f(\mathbf{x}) \approx f(\mathbf{a}) + \nabla f(\mathbf{a})^\top (\mathbf{x} - \mathbf{a})
$$

Here $f = V$, $\mathbf{a} = (100, 100)$, $\mathbf{x} = (S_1, S_2)$, and

$$
\nabla V(100, 100) \approx (100.20,\ 77.70)
$$

The move from $(100, 100)$ to $(102, 100)$ is $\mathbf{x} - \mathbf{a} = (2, 0)$, so

$$
\Delta V \approx (100.20,\ 77.70)^\top (2,\ 0) = 200.40
$$

Example with both prices moving: $\Delta S_1 = 2$, $\Delta S_2 = -1$

$$
\Delta V \approx 100.20 \cdot 2 + 77.70 \cdot (-1) = 122.70
$$

This estimate uses only the slopes at the current point. It is reliable for small moves, and less reliable for large moves.

---

## 6. What to remember

1. First zoom in on one point, here $(100, 100)$.
2. Start from $V = w_1 S_1 + w_2 S_2 + k\sin(S_1/20)\cos(S_2/20)$.
3. Differentiating $\sin(S_1/20)$ produces $\cos(S_1/20)$. That is why those terms appear.
4. In general, if the scale is $a$, then $\partial V/\partial S_1 = w_1 + (k/a)\cos(S_1/a)\cos(S_2/a)$ and $\partial V/\partial S_2 = w_2 - (k/a)\sin(S_1/a)\sin(S_2/a)$. We use $a = 20$.
5. Because of the interaction term, the sensitivities are not exactly $w_1$ and $w_2$.
6. A partial derivative is a rate. To estimate $\Delta V$, multiply that rate by the price step: $100.20 \times 2 = 200.40$.
7. That product is first-order Taylor: $f(\mathbf{x}) \approx f(\mathbf{a}) + \nabla f(\mathbf{a})^\top (\mathbf{x} - \mathbf{a})$.
8. The tangent plane matches the surface near the point, then drifts away.


# Section 3: Combined Market Moves

Markets move together. When both assets move at once, the two partial derivatives alone are not enough. We need a direction in the price plane, then a way to measure the slope in that direction.

## Read this first

- A market move is a direction $\mathbf{u} = (u_1, u_2)$ in the $(S_1, S_2)$ plane.
- The gradient $\nabla V$ collects the two partial derivatives into one vector.
- At a chosen point, the gradient points in the steepest uphill direction.
- The directional derivative measures the slope in **any** chosen direction $\mathbf{u}$, not only the steepest one.
- $\mathbf{u}$ does not redirect the gradient. The gradient already has its own direction. $\mathbf{u}$ is the direction we choose to walk.

---

## 1. Directions in the plane

A direction in the $(S_1, S_2)$ plane is a vector

$$
\mathbf{u} = (u_1, u_2)
$$

Examples:

- $\mathbf{u} = (1, 0)$: move only in $S_1$
- $\mathbf{u} = (0, 1)$: move only in $S_2$
- $\mathbf{u} = (1, 1)$: both assets increase equally
- $\mathbf{u} = (1, -1)$: $S_1$ up, $S_2$ down, a spread move

For a directional derivative, $\mathbf{u}$ is taken as a unit vector, $\Vert \mathbf{u}\Vert  = 1$. The vector $(1, 1)$ first becomes $(1/\sqrt{2},\ 1/\sqrt{2})$.

---

## 2. Gradient and directional derivative

The gradient collects the two first-order sensitivities:

$$
\nabla V = \left(\frac{\partial V}{\partial S_1},\ \frac{\partial V}{\partial S_2}\right)
$$

At $(100, 100)$:

$$
\nabla V(100, 100) \approx (100.20,\ 77.70)
$$

The directional derivative in direction $\mathbf{u}$ is the dot product

$$
D_{\mathbf{u}} V = \nabla V \cdot \mathbf{u}
$$

It needs both a point and a direction. Partial derivatives are the special cases $\mathbf{u} = (1, 0)$ and $\mathbf{u} = (0, 1)$.

The gradient gives one special direction: the steepest ascent. The directional derivative is defined for any direction we choose. If the steepest direction is $A$, but we walk in another direction $U$, $D_U V$ still reports the slope along $U$. That slope is usually smaller than the steepest slope. If $U$ is perpendicular to the gradient, $D_U V = 0$: we are walking along a contour.

![Directions, gradient, and directional derivative at (100, 100)](img/directional_moves.png)

Left: the gradient at $(100, 100)$ points about $37.8^\circ$, close to northeast. East, north, northeast, and the spread move are other directions we may choose. Right: the directional derivative for every compass direction. The peak sits where the gradient points, about $126.80$. The two zeros are the contour directions, $90^\circ$ either side of the gradient.

At this point:

- East $(1, 0)$: $D_U V \approx 100.20$
- North $(0, 1)$: $D_U V \approx 77.70$
- Northeast $(1, 1)$: $D_U V \approx 125.80$
- Gradient direction: $D_U V \approx 126.80$

Northeast is close to the gradient, so its rate is almost the maximum. It is not exactly the maximum, because $\mathbf{u}$ was chosen separately from the gradient.

The gradient also measures exposure to a combined price move. A contour direction can make the first-order change zero for that one path. Canceling the gradient itself, by offsetting about $100.20$ shares of asset 1 and $77.70$ shares of asset 2, makes the first-order change zero for every small direction. That is delta-hedging.



# Section 4: Curvature and the Hessian

Sections 2 and 3 used first-order information: the gradient tells how $V$ changes for a small move. The gradient itself changes as we move across the surface. Second derivatives measure that change. That is curvature.

## Read this first

- The Hessian $H$ collects all second partial derivatives of $V$.
- Curvature says how fast the slope changes, not which way the slope currently points.
- Eigenvalues of $H$ are the curvatures along the principal directions.
- A linear approximation assumes the gradient stays constant. Curvature is why that assumption fails as the move gets larger.
- The second-order correction is the quadratic term $\frac12 \mathbf{d}^\top H \mathbf{d}$.

---

## 1. Why first order is not enough

A first-order approximation treats the gradient as constant. On this surface the gradient changes, because $\phi$ bends the plane. For a larger move, the linear prediction drifts away from the true $V$.

High curvature means the slope changes quickly, so the linear approximation fails sooner. Low curvature means the surface stays close to its tangent plane for longer.

---

## 2. The Hessian

The Hessian is the matrix of second partial derivatives:

$$
H = \begin{pmatrix} \partial^2 V / \partial S_1^2 & \partial^2 V / \partial S_1 \partial S_2 \cr \partial^2 V / \partial S_2 \partial S_1 & \partial^2 V / \partial S_2^2 \end{pmatrix}
$$

Start from the first derivatives of our model:

$$
\frac{\partial V}{\partial S_1} = w_1 + \frac{k}{20}\cos\left(\frac{S_1}{20}\right)\cos\left(\frac{S_2}{20}\right)
$$

$$
\frac{\partial V}{\partial S_2} = w_2 - \frac{k}{20}\sin\left(\frac{S_1}{20}\right)\sin\left(\frac{S_2}{20}\right)
$$

The share terms $w_1 S_1 + w_2 S_2$ have second derivatives equal to zero. Differentiating the interaction terms once more gives

$$
\frac{\partial^2 V}{\partial S_1^2} = -\frac{k}{400}\sin\left(\frac{S_1}{20}\right)\cos\left(\frac{S_2}{20}\right)
$$

$$
\frac{\partial^2 V}{\partial S_2^2} = -\frac{k}{400}\sin\left(\frac{S_1}{20}\right)\cos\left(\frac{S_2}{20}\right)
$$

$$
\frac{\partial^2 V}{\partial S_1 \partial S_2} = -\frac{k}{400}\cos\left(\frac{S_1}{20}\right)\sin\left(\frac{S_2}{20}\right)
$$

The factor $400 = 20^2$ comes from the chain rule twice. In code:

```python
h11 = -k/400 * np.sin(s1/20) * np.cos(s2/20)
h22 = -k/400 * np.sin(s1/20) * np.cos(s2/20)
h12 = -k/400 * np.cos(s1/20) * np.sin(s2/20)
```

### Generalized form

If the ripple scale is a free number $a \gt 0$,

$$
V = w_1 S_1 + w_2 S_2 + k \sin\left(\frac{S_1}{a}\right)\cos\left(\frac{S_2}{a}\right)
$$

then

$$
\frac{\partial^2 V}{\partial S_1^2} = \frac{\partial^2 V}{\partial S_2^2} = -\frac{k}{a^2}\sin\left(\frac{S_1}{a}\right)\cos\left(\frac{S_2}{a}\right)
$$

$$
\frac{\partial^2 V}{\partial S_1 \partial S_2} = -\frac{k}{a^2}\cos\left(\frac{S_1}{a}\right)\sin\left(\frac{S_2}{a}\right)
$$

Our report uses $a = 20$, so $a^2 = 400$. A smaller $a$ makes the surface bend more sharply.

---

## 3. At the point $(100, 100)$

With $k = 50$:

$$
H(100, 100) \approx \begin{pmatrix} 0.034 & 0.034 \cr 0.034 & 0.034 \end{pmatrix}
$$

Here $h_{11} = h_{12} = h_{22}$. The eigenvalues are

$$
\lambda_1 \approx 0.068, \qquad \lambda_2 \approx 0
$$

The matching unit eigenvectors are about

$$
\mathbf{v}_1 = \left(\frac{1}{\sqrt{2}},\ \frac{1}{\sqrt{2}}\right), \qquad \mathbf{v}_2 = \left(\frac{1}{\sqrt{2}},\ -\frac{1}{\sqrt{2}}\right)
$$

So the surface bends upward when both prices move together, and has no second-order bend when one price rises and the other falls.

![Curvature and principal directions at (100, 100)](img/curvature_hessian.png)

Left: the two principal directions at $(100, 100)$. Middle: after removing the linear prediction, the leftover along the curved direction follows $\frac12 \lambda d^2$. At distance $10$, that quadratic term is $3.40$. Right: along the flat direction, the quadratic term is $0$. A small leftover remains from higher-order terms.

---

## 4. How to read the eigenvalues

- $\lambda \gt 0$: in that principal direction the surface bends upward. The slope increases as we move.
- $\lambda \lt 0$: in that principal direction the surface bends downward. The slope decreases as we move.
- Large $|\lambda|$: sharp bend. The linear approximation fails quickly.
- $\lambda \approx 0$: almost no second-order bend. The linear approximation stays useful longer.

The sign of $\lambda$ describes the bend, not the current slope. At $(100, 100)$ the gradient is not zero, so $V$ can still rise even while the surface bends.

At this point one eigenvalue is positive and one is zero, so $H$ is positive semidefinite. The surface curves upward in one principal direction and is flat, to second order, in the perpendicular direction.

If the two eigenvalues had opposite signs, the point would be a saddle: upward bend in one principal direction and downward bend in the other.

---

## 5. The quadratic term

The general second-order Taylor expansion is

$$
f(\mathbf{x}) \approx f(\mathbf{a}) + \nabla f(\mathbf{a})^\top (\mathbf{x} - \mathbf{a}) + \frac12 (\mathbf{x} - \mathbf{a})^\top H(\mathbf{a}) (\mathbf{x} - \mathbf{a})
$$

Write the move as $\mathbf{x} - \mathbf{a} = d\thinspace \mathbf{u}$, with $\mathbf{u}$ a unit vector and $d$ the distance. The quadratic contribution is

$$
\frac12 \mathbf{d}^\top H \mathbf{d} = \frac12 d^2 \thinspace  \mathbf{u}^\top H \mathbf{u}
$$

If $\mathbf{u}$ is a unit eigenvector, $H\mathbf{u} = \lambda \mathbf{u}$, so $\mathbf{u}^\top H \mathbf{u} = \lambda$, and the formula simplifies to

$$
\frac12 \lambda d^2
$$

Move $10$ units in the direction of maximum curvature, $\lambda \approx 0.068$:

$$
\frac12 \times 0.068 \times 10^2 = 3.4
$$

The quadratic term adds about $3.40$ dollars to the linear prediction. That is only the second-order piece. The true gap between $V$ and the linear prediction can be a little larger, because higher-order terms are still missing.

---

## 6. What to remember

1. The Hessian stores the second derivatives, the curvature of $V$.
2. Shares alone have zero second derivatives. All curvature here comes from $\phi$.
3. In general the scale $a$ enters as $k/a^2$. We use $a = 20$, so the factor is $k/400$.
4. Eigenvalues are curvatures along the principal directions.
5. At $(100, 100)$, $\lambda \approx 0.068$ and $0$: a trough, flat in the spread direction.
6. The quadratic term is $\frac12 \lambda d^2$ along an eigenvector. For $d = 10$, that is $3.40$.



# Section 5: Taylor Approximation

The full surface does not need to be recomputed after every small price move. A local Taylor expansion estimates the new value from the value, gradient, and Hessian at the starting point.

## Read this first

- First order uses $V$ and the gradient. It is the tangent plane.
- Second order adds the Hessian. It is the quadratic correction.
- Both approximations are local: the error grows as the move gets larger.
- Second order helps most when the move follows a curved principal direction. It does not automatically beat first order on every path.
- `risk_report` collects the value, gradient, steepest rate, curvatures, and the three changes for one move.

---

## 1. First-order approximation

Expand around a starting point $(S_1^{\ast}, S_2^{\ast})$:

$$
V(S_1, S_2) \approx V(S_1^{\ast}, S_2^{\ast}) + \frac{\partial V}{\partial S_1}(S_1 - S_1^{\ast}) + \frac{\partial V}{\partial S_2}(S_2 - S_2^{\ast})
$$

This is the same first-order Taylor formula as before:

$$
f(\mathbf{x}) \approx f(\mathbf{a}) + \nabla f(\mathbf{a})^\top (\mathbf{x} - \mathbf{a})
$$

In code, the gradient and the value are evaluated only at the starting point. The new prices enter only through the displacements $\Delta S_1$ and $\Delta S_2$.

From $(100, 100)$ to $(105, 98)$:

- true $V(105, 98) \approx 18{,}331.99$
- first-order approximation $\approx 18{,}332.00$
- error $\approx -0.01$

For this small move, the tangent plane is already very close.

---

## 2. Second-order approximation

Add the Hessian term:

$$
V \approx V^{\ast} + \nabla V^\top \Delta\mathbf{S} + \frac12 \Delta\mathbf{S}^\top H \Delta\mathbf{S}
$$

Written out with the Hessian entries:

$$
\frac12 \Delta\mathbf{S}^\top H \Delta\mathbf{S} = \frac12 \left( h_{11}(\Delta S_1)^2 + 2 h_{12}\thinspace \Delta S_1\thinspace \Delta S_2 + h_{22}(\Delta S_2)^2 \right)
$$

In Python the square is `**`, not `^`:

```python
quadratic_term = (1/2) * (
    h11 * delta_s1**2
    + 2 * h12 * delta_s1 * delta_s2
    + h22 * delta_s2**2
)
```

`^` is bitwise XOR, so `delta_s1^2` does not mean $(\Delta S_1)^2$.

From $(100, 100)$ to $(110, 95)$:

- true $V(110, 95) \approx 18{,}598.67$
- first-order approximation $\approx 18{,}599.91$, absolute error $\approx 1.23$
- second-order approximation $\approx 18{,}600.33$, absolute error $\approx 1.66$

On this particular move, the quadratic correction does not reduce the error. The Hessian at $(100, 100)$ adds a positive bend, while the linear prediction is already slightly high. The second-order term is still the right next piece of Taylor; it is not a guarantee of a smaller error on every path.

---

## 3. Where the quadratic term helps

![Linear and quadratic Taylor error from (100, 100)](img/taylor_approx.png)

Left: along the northeast direction, true $V$, first order, and second order stay close on the scale of $V$. Right: the absolute error. Along northeast, the curved principal direction, second order stays below first order as the move grows. Along the path toward $(110, 95)$, the two errors are closer, and quadratic can be slightly worse.

Along the spread direction, the Hessian eigenvalue is about $0$, so the quadratic term adds almost nothing. The leftover error there comes from higher-order terms.

The linear error grows roughly with the square of the distance. That is why a move of $2$ is cheap and a move of $20$ is not.

---

## 4. Risk report for one move

`risk_report` gathers the local objects for a move from the starting prices to the new prices:

- `value`: $V$ at the start
- `gradient`: $(\partial V / \partial S_1,\ \partial V / \partial S_2)$ at the start
- `max_rate`: directional derivative along the gradient, the steepest rate
- `curvatures`: Hessian eigenvalues, largest magnitude first
- `true_change`: $V$ at the new prices minus $V$ at the start
- `linear_change`: change predicted by the first-order approximation
- `quadratic_change`: change predicted by the second-order approximation

`max_rate` uses the gradient as the direction. The new prices are the destination of the move, not the direction of steepest ascent.

For the move from $(100, 100)$ to $(110, 95)$:

- true change $\approx 612.27$
- linear change $\approx 613.51$
- quadratic change $\approx 613.93$

---

## 5. What to remember

1. First-order Taylor is the tangent plane: value plus gradient times the move.
2. Second-order Taylor adds $\frac12 \Delta\mathbf{S}^\top H \Delta\mathbf{S}$.
3. In code, square with `**`.
4. Both approximations are local. Error grows as the move grows.
5. Second order helps most along a curved principal direction. On some paths it can be slightly worse than first order.
6. `risk_report` compares the true change with the two predicted changes for one move.
