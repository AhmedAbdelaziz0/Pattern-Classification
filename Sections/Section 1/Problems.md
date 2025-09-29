# Problem

Apply **Bayesian classification** to categorize data points into distinct classes.

---

## Instructions

1.  Generate **1,000 random data points** following a **normal distribution**, specifying both the mean $(\mu)$ and standard deviation $(\sigma)$.
2.  Train the model using the training set.
3.  Assess the model's **accuracy** using the test set.

---

## Math

### **Bayes' Theorem:**

$$P(c_k | x) = \frac{P(x | c_k) \cdot P(c_k)}{P(x)}$$

Where:

* $P(c_k | x)$: **Posterior probability**—the probability of class $c_k$ given the data point $x$.

* $P(x | c_k)$: **Likelihood**—the probability of $x$ given class $c_k$.
    * For a normal distribution:
        $$f(x | \mu, \sigma) = \frac{e^{-\frac{(x - \mu)^2}{2\sigma^2}}}{\sqrt{2 \pi} \sigma}$$

* $P(c_k)$: **Prior probability**—the probability of class $c_k$.
    * $$P(c_k) = \frac{\text{Number of data points in class } c_k}{\text{Total number of data points}}$$

* $P(x)$: **Marginal probability** or **Evidence**—the probability of $x$.
    * $$P(x) = \sum_{c_k} P(x | c_k) \cdot P(c_k) \quad \text{for all classes } c_k$$
