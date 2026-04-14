<!-- factorial.php -->
<!DOCTYPE html>
<html>

<head>
    <title>Factorial Calculator</title>
</head>

<body>
    <h2>Factorial Calculator</h2>
    <form method="POST" action="">
        <label>Enter a number (>= 0): </label>
        <input type="number" name="num" min="0">
        <input type="submit" value="Calculate">
    </form>


    <?php
    if (isset($_POST['num'])) {
        $n = (int) $_POST['num'];
        if ($n < 0) {
            echo "<p>Factorial is not defined for negative numbers.</p>";
        } else {
            $fact = 1;
            for ($i = 1; $i <= $n; $i++) {
                $fact = $fact * $i;
            }
            echo "<h3>Factorial of $n = $fact</h3>";
        }
    }
    ?>
</body>

</html>