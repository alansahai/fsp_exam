<!-- feedback.php -->
<!DOCTYPE html>
<html>

<head>
    <title>Feedback Form</title>
</head>

<body>
    <h2>Submit Your Feedback</h2>
    <form method="POST" action="">
        <label>Name:</label><br>
        <input type="text" name="name"><br><br>
        <label>Email:</label><br>
        <input type="email" name="email"><br><br>
        <label>Feedback:</label><br>
        <textarea name="feedback" rows="4" cols="40"></textarea>
        <br><br>
        <input type="submit" value="Submit Feedback">
    </form>


    <?php
    if (isset($_POST['name'])) {
        $name = htmlspecialchars($_POST['name']);
        $email = htmlspecialchars($_POST['email']);
        $feedback = htmlspecialchars($_POST['feedback']);


        echo "<hr>";
        echo "<h3>Submitted Feedback:</h3>";
        echo "<p><strong>Name:</strong> $name</p>";
        echo "<p><strong>Email:</strong> $email</p>";
        echo "<p><strong>Feedback:</strong> $feedback</p>";
    }
    ?>
</body>

</html>