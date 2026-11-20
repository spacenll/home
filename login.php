<?php
declare(strict_types=1);
session_set_cookie_params(['httponly' => true, 'samesite' => 'Lax', 'secure' => !empty($_SERVER['HTTPS'])]);
session_start();
header('X-Robots-Tag: noindex, nofollow');

// هاش bcrypt لكلمة السر (لا تُخزَّن كلمة السر نفسها في الكود).
// يُفضّل ضبط ADMIN_PASSWORD_HASH كمتغير بيئة في Render؛ ولتوليد هاش جديد:  php -r "echo password_hash('كلمتك', PASSWORD_DEFAULT);"
$hash = getenv('ADMIN_PASSWORD_HASH') ?: '$2y$12$/4cnpxHeSvdkGPSVo29SX.cjVi2UXLCzliJEdp/EM0YPeX2//OHRG';

$error = null;
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // إبطاء المحاولات المتكررة (حماية بسيطة من التخمين)
    $_SESSION['fails'] = $_SESSION['fails'] ?? 0;
    if ($_SESSION['fails'] >= 5) { usleep(1500000); }

    $password = (string)($_POST['password'] ?? '');
    if (password_verify($password, $hash)) {
        session_regenerate_id(true);
        $_SESSION['authenticated'] = true;
        $_SESSION['fails'] = 0;
        header('Location: invoices.php');
        exit;
    }
    $_SESSION['fails']++;
    $error = 'كلمة السر غير صحيحة!';
}
?>
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>تسجيل الدخول</title>
<style>
  *{box-sizing:border-box}
  body{margin:0;min-height:100dvh;display:grid;place-items:center;font-family:"Segoe UI",Tahoma,Arial,sans-serif;background:#0b0b0c;color:#f4f1e8;padding:1.25rem}
  form{width:min(100%,360px);background:#121214;border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:2rem;text-align:center}
  h1{font-size:1.15rem;margin:0 0 1.25rem}
  input{width:100%;min-height:48px;padding:.6rem 1rem;border-radius:10px;border:1px solid rgba(255,255,255,.18);background:#1a1a1d;color:inherit;font-size:1rem;margin-bottom:.9rem}
  input:focus-visible,button:focus-visible{outline:2px solid #ffd633;outline-offset:2px}
  button{width:100%;min-height:48px;border:0;border-radius:999px;background:#ffd633;color:#0b0b0c;font-weight:700;font-size:1rem;cursor:pointer}
  .error{color:#ff8a8a;margin-top:.9rem;font-size:.92rem}
</style>
</head>
<body>
<form method="POST" autocomplete="off">
  <h1>أدخل كلمة السر للدخول إلى الفواتير</h1>
  <label class="sr" for="p" style="position:absolute;left:-9999px">كلمة السر</label>
  <input id="p" type="password" name="password" placeholder="كلمة السر" required autofocus>
  <button type="submit">دخول</button>
  <?php if ($error): ?><div class="error" role="alert"><?= htmlspecialchars($error, ENT_QUOTES, 'UTF-8') ?></div><?php endif; ?>
</form>
</body>
</html>
