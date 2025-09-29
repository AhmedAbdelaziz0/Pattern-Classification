## Essential Functions in `matplotlib.pyplot`

1.  **`plt.plot()`**: Generates a line plot.

    ```python
    plt.plot(x, y)
    ```

2.  **`plt.title()`**: Sets the title for the plot.

    ```python
    plt.title("Plot Title")
    ```

3.  **`plt.xlabel()`**: Labels the x-axis.

    ```python
    plt.xlabel("X-axis Label")
    ```

4.  **`plt.ylabel()`**: Labels the y-axis.

    ```python
    plt.ylabel("Y-axis Label")
    ```

5.  **`plt.legend()`**: Adds a legend to the plot.

    ```python
    plt.legend(["Label 1", "Label 2"])
    ```

6.  **`plt.xlim()`**: Specifies the limits for the x-axis.

    ```python
    plt.xlim(left, right)
    ```

7.  **`plt.ylim()`**: Specifies the limits for the y-axis.

    ```python
    plt.ylim(bottom, top)
    ```

8.  **`plt.grid()`**: Displays a grid on the plot.

    ```python
    plt.grid()
    ```

9.  **`plt.show()`**: Renders the plot.

    ```python
    plt.show()
    ```

-----

## Example of Usage

```python
import matplotlib.pyplot as plt

# Sample Data
x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

# Create a plot
plt.plot(x, y, label='Line')
plt.title('Sample Plot')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.legend()
plt.grid()
plt.show()
```
