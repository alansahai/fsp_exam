<!-- session_set.php  (Page 1 - Store Session) -->
<?php
session_start();
if (isset($_POST['username']) && !empty($_POST['username'])) {
    $_SESSION['username'] = htmlspecialchars($_POST['username']);
    header('Location: session_get.php');
    exit();
}
?>
<!DOCTYPE html>
<html>

<head>
    <title>Session - Page 1</title>
</head>

<body>
    <h2>Set Session - Page 1</h2>
    <form method="POST" action="">
        <label>Enter Username: </label>
        <input type="text" name="username">
        <input type="submit" value="Save & Go to Page 2">
    </form>
</body>

</html>


<!-- session_get.php  (Page 2 - Retrieve Session) -->
<?php
session_start();
if (isset($_SESSION['username'])) {
    $user = $_SESSION['username'];
    echo "<h2>Welcome back, <strong>$user</strong>!</h2>";
    echo "<p>Your username was retrieved from the session.</p>";
    echo "<a href='session_set.php'>Go back to Page 1</a>";
} else {
    echo "<h2>No session found. Please go back and enter a username.</h2>";
    echo "<a href='session_set.php'>Go to Page 1</a>";
}
?>