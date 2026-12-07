# Day 3, part 2

We want to count every square whose four corners are all `#`, tilted squares too. Where do we start? Suppose we know two opposite corners $P_1$ and $P_2$ of a square. Can we find the other two corners $P_3$ and $P_4$? Yes, and there is only one answer, so one diagonal fixes the whole square. The plan is to take every pair of `#` cells as a diagonal $P_1P_2$, compute $P_3$ and $P_4$, and check if both are `#`.

To compute them, we first need to know how to rotate a vector. What happens to $\vec{v} = (a, b)$ when we rotate it by $90^\circ$?

![Turning a vector (a, b) by +90, -90 and 180 degrees](images/day3-rotate.svg)

Rotate the right triangle with legs $a$ and $b$ together with $\vec{v}$. The horizontal leg $a$ becomes vertical and the vertical leg $b$ becomes horizontal, so the two coordinates swap places and one of them changes sign:

$$
R_{+90^\circ}(a, b) = (-b, a), \qquad R_{-90^\circ}(a, b) = (b, -a)
$$

Now back to the square. Let $M$ be the midpoint of $P_1P_2$ and let $\overrightarrow{MP_2} = (a, b)$. The diagonals of a square cross at their midpoint, have the same length, and are perpendicular. Since $MP_3 \perp MP_2$, $MP_4 \perp MP_2$ and $MP_3 = MP_4 = MP_2$, the two vectors $\overrightarrow{MP_3}$ and $\overrightarrow{MP_4}$ are the vector $(a, b)$ rotated by $+90^\circ$ and $-90^\circ$:

$$
\overrightarrow{MP_3} = (-b, a), \qquad \overrightarrow{MP_4} = (b, -a)
$$

![The other two corners of a square from one diagonal](images/day3-square.svg)

With $P_1 = (r_1, c_1)$ and $P_2 = (r_2, c_2)$, we have $M = \left(\frac{r_1 + r_2}{2}, \frac{c_1 + c_2}{2}\right)$ and $(a, b) = \left(\frac{r_2 - r_1}{2}, \frac{c_2 - c_1}{2}\right)$, so

$$
P_3 = \left(\frac{r_1 + r_2 - (c_2 - c_1)}{2},\ \frac{c_1 + c_2 + (r_2 - r_1)}{2}\right)
$$

$$
P_4 = \left(\frac{r_1 + r_2 + (c_2 - c_1)}{2},\ \frac{c_1 + c_2 - (r_2 - r_1)}{2}\right)
$$

Every coordinate is divided by 2. Can it leave a half? Look at the same square from one of its sides.

![Both ends of a diagonal are on the same checkerboard color](images/day3-checkerboard.svg)

Let $\vec{s} = \overrightarrow{P_1P_3} = (p, q)$. Since $P_3P_2 \perp P_1P_3$ and $P_3P_2 = P_1P_3$, the vector $\overrightarrow{P_3P_2}$ is $\vec{s}$ rotated by $\pm 90^\circ$, so it is $(-q, p)$ or $(q, -p)$. Then

$$
\overrightarrow{P_1P_2} = \overrightarrow{P_1P_3} + \overrightarrow{P_3P_2} = (p - q,\ p + q) \ \text{ or } \ (p + q,\ q - p)
$$

and in both cases its two coordinates add up to an even number, $2p$ or $2q$. So $(r_2 + c_2) - (r_1 + c_1)$ is always even. If we color the grid like a checkerboard by $r + c$, the two ends of a diagonal always have the same color. When $r_1 + c_1$ and $r_2 + c_2$ have the same parity, every numerator above is even, and $P_3$ and $P_4$ land on whole cells. So we split the `#` cells into the two colors and only pair cells of the same color.

How many times do we find each square? It has two diagonals, $P_1P_2$ and $P_3P_4$, so we find it twice, and the answer is the count divided by 2.
