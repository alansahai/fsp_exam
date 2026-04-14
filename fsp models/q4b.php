<!-- login_check.php -->
<?php
if (isset($_POST['username']) && isset($_POST['password'])) {
    $username = $_POST['username'];
    $password = $_POST['password'];


    if ($username === 'admin' && $password === '1234') {
        echo "<h2 style='color:green;'>
             Login Successful! Welcome, Admin.</h2>";
    } else {
        echo "<h2 style='color:red;'>
             Login Failed! Invalid credentials.</h2>";
        echo "<a href='login.html'>Try Again</a>";
    }
} else {
    echo "<p>No data received. Please fill the form.</p>";
}
?>