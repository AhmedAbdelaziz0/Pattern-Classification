# Sheet 1

$`P(c_k|x) = \frac{P(x|c_k) P(c_k)}{P(x)}`$

Where: 
- $`P(c_k|x)`$ is posterior probability
- $`P(x|c_k)`$ is likelihood
- $`P(c_k)`$ is prior probability
- $`P(x)`$ probability of x, or evidence

## Finding the Error in Bayesian Classification

1. **Given:**
   - $`P(x | w_1) = u(-3, 2)`$
   - $`P(x | w_2) = u(-1, 1)`$
   
   **Find the error given:**
   - a) $`P(w_1) = 0.4`$, $`P(w_2) = 0.6`$
   - b) $`P(w_1) = 0.8`$, $`P(w_2) = 0.2`$
   
   Calculate the risk using the cost matrix $`\lambda = \begin{bmatrix} 1 & 5 \\ 10 & 2 \end{bmatrix}`$ for the two cases.

<details>
    <summary>Answer</summary>

$`P(x | w_1) = \frac{1}{2-(-3)} = \frac{1}{5}`$

$`P(x | w_2) = \frac{1}{1-(-1)} = \frac{1}{2}`$

**a)**

$`P(w_1) = 0.4, P(w_2) = 0.6`$

$`P(w_1 | x) = P(x | w_1) * P(w_1) = 0.2 * 0.4 = 0.08`$

$`P(w_2 | x) = P(x | w_2) * P(w_2) = 0.5 * 0.6 = 0.3`$

$`P(error | x) = min(P(w_1 | x), P(w_2 | x))`$

$`P(error | x) = 0.08 * (1 - -1) = 0.16`$

![Figure 1](Figure_1.png)

**b)**

$`P(w_1) = 0.8, P(w_2) = 0.2`$

$`P(w_1 | x) = P(x | w_1) * P(w_1) = 0.2 * 0.8 = 0.16`$

$`P(w_2 | x) = P(x | w_2) * P(w_2) = 0.5 * 0.2 = 0.1`$

$`P(error | x) = min(P(w_1 | x), P(w_2 | x))`$

$`P(error | x) = 0.1 * (1 - (-1)) = 0.2`$

![Figure 2](Figure_2.png)

------------

**Risk a)**

$`R(\alpha | x) \lambda P(w|x) = \begin{bmatrix} 1 & 5 \\ 10 & 2 \end{bmatrix} \begin{bmatrix} 0.08 \\ 0.3 \end{bmatrix} = \begin{bmatrix} 1.58 \\ 1.4 \end{bmatrix}\`$

Choose lower risk (second action)

**b)**

$`R(\alpha | x) \lambda P(w|x) = \begin{bmatrix} 1 & 5 \\ 10 & 2 \end{bmatrix} \begin{bmatrix} 0.16 \\ 0.1 \end{bmatrix} = \begin{bmatrix} 0.66 \\ 1.8 \end{bmatrix}\`$

Choose lower risk (first action)


</details>

2. **Given:**
   - $`P(x | w_1) = \begin{cases} 2x & \text{if } 0 \leq x \leq 0.5 \\ -\frac{2}{3}(x - 2) & \text{if } 0.5 < x \leq 2 \end{cases}`$
   - $`P(x | w_2) = u(1.5, 3)`$
   
   **Find the error given:**
   - a) $`P(w_1) = 0.5`$, $`P(w_2) = 0.5`$
   - b) $`P(w_1) = 0.75`$, $`P(w_2) = 0.25`$


<details>
    <summary>Answer</summary>

$`P(x|w_2) = \frac{1}{3-1.5} = \frac{2}{3}`$

$`P(x|w_1) = \begin{cases} 2x & 0 \leq x \leq 0.5 \\ \frac{-2}{3}(x-2) & 0.5 \lt x \leq 2 \end{cases}`$

**a)**

$`P(w_1|x) = P(x|w_1) * P(w_1) = \begin{cases} x \\ \frac{-(x-2)}{3} \end{cases}`$


################################
#########STOPPED################
################################

$`P(w_2|x) = P(x|w_2) * P(w_2) = \frac{1}{3}`$


**b)**



</details>


3. **Given:**
   - $`P(x | w1) = \begin{cases} 2x & \text{if } 0 \leq x \leq 0.5 \\ -\frac{2}{3}(x - 2) & \text{if } 0.5 < x \leq 2 \end{cases}`$
   - $`P(x | w2) = u(1, 1.8)`$
   
   **Find the error given:**
   - a) $`P(w1) = 0.5`$, $`P(w2) = 0.5`$

4. **Given:**
   - $`P(x | w1) = `$ normal distribution with mean = 0, variance = 1
   - $`P(x | w2) = u(0.5, 1)`$
   
   **Find the error given:**
   - a) $`P(w1) = 0.7`$, $`P(w2) = 0.3`$
   - b) $`P(w1) = 0.9`$, $`P(w2) = 0.1`$
