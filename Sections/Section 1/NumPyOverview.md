# NumPy Overview

---

## Array Creation Functions

1.  **`numpy.array()`**: Generates an array from a Python list or tuple.
    ```python
    import numpy as np
    np.array([1, 2, 3])
    ```

2.  **`numpy.arange()`**: Creates an array of evenly spaced values within a specified range (stop exclusive).
    ```python
    np.arange(0, 10, 2) # [0, 2, 4, 6, 8]
    ```

3.  **`numpy.linspace()`**: Generates an array with a defined number of evenly spaced values between two endpoints (inclusive by default).
    ```python
    np.linspace(0, 1, 5) # [0.0, 0.25, 0.5, 0.75, 1.0]
    ```

---

## Array Manipulation Functions

4.  **`numpy.reshape()`**: Alters the shape of an array without modifying its data.
    ```python
    arr = np.arange(6)
    np.reshape(arr, (2, 3))
    ```

5.  **`numpy.transpose()`**: Swaps the rows and columns of an array.
    ```python
    np.transpose(arr)
    ```

6.  **`numpy.concatenate()`**: Merges two or more arrays along a specified axis.
    ```python
    arr1 = np.array([1, 2])
    arr2 = np.array([3, 4])
    np.concatenate((arr1, arr2), axis=0) # [1, 2, 3, 4]
    ```

---

## Mathematical Functions

7.  **`numpy.sum()`**: Calculates the sum of the elements in an array (or along an axis).
    ```python
    np.sum(arr)
    ```

8.  **`numpy.mean()`**: Computes the mean (average) value of the elements in an array.
    ```python
    np.mean(arr)
    ```

9.  **`numpy.median()`**: Determines the median value of the elements in an array.
    ```python
    np.median(arr)
    ```

10. **`numpy.std()`**: Calculates the standard deviation of the elements in an array.
    ```python
    np.std(arr)
    ```

11. **`numpy.dot()`**: Computes the dot product of two arrays (for matrix multiplication).
    ```python
    np.dot(arr1, arr2)
    ```

---

## Random Functions (from `numpy.random`)

12. **`numpy.random.rand()`**: Produces random numbers uniformly distributed over the interval **[0, 1)**.
    ```python
    np.random.rand(2, 3)
    ```

13. **`numpy.random.randn()`**: Creates random numbers drawn from the **standard normal distribution** ($\mu=0, \sigma=1$).
    ```python
    np.random.randn(2, 3)
    ```

14. **`numpy.random.randint()`**: Generates random integers within a specified range (low inclusive, high exclusive).
    ```python
    np.random.randint(low=0, high=10, size=(2, 3))
    ```

15. **`numpy.random.normal()`**: Draws random samples from a **normal (Gaussian) distribution** with specified mean ($\mu$) and standard deviation ($\sigma$).

---

## Array Inspection Functions

16. **`numpy.shape`**: Returns the dimensions of an array as a tuple. (Note: This is an **attribute**, not a function).
    ```python
    arr.shape
    ```
