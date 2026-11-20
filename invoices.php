<?php
session_set_cookie_params(['httponly' => true, 'samesite' => 'Lax', 'secure' => !empty($_SERVER['HTTPS'])]);
session_start();
header('X-Robots-Tag: noindex, nofollow');

// تحقق من الجلسة
if (!isset($_SESSION['authenticated']) || $_SESSION['authenticated'] !== true) {
    header("Location: login.php");
    exit;
}

$invoicesDir = __DIR__ . '/INVOICES';
$files = is_dir($invoicesDir) ? array_values(array_diff(scandir($invoicesDir), ['.', '..'])) : [];
?>

<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="robots" content="noindex, nofollow">
    <title>قائمة الفواتير</title>
    <style>
        body {
            font-family: Arial;
            padding: 40px;
            background: #f2f2f2;
        }
        h2 {
            text-align: center;
        }
        ul {
            max-width: 600px;
            margin: auto;
            background: white;
            padding: 20px;
            border-radius: 10px;
            list-style: none;
            box-shadow: 0 0 10px #ccc;
        }
        li {
            padding: 10px 0;
            border-bottom: 1px solid #ddd;
        }
        a {
            text-decoration: none;
            color: #007bff;
        }
    </style>
</head>
<body>

<h2>📄 قائمة الفواتير</h2>
<p style="text-align:center"><a href="logout.php">تسجيل الخروج</a></p>
<ul>
<?php
foreach ($files as $file) {
    $name = htmlspecialchars($file, ENT_QUOTES, 'UTF-8');
    $url  = 'https://spacenll.site/INVOICES/' . rawurlencode($file);
    echo "<li><a href=\"{$url}\" target=\"_blank\" rel=\"noopener noreferrer\">{$name}</a></li>";
}
if (!$files) { echo '<li>لا توجد فواتير حالياً.</li>'; }
?>
</ul>

</body>
</html>
