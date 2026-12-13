# Ажил 3 — AI self-healing
AI: ChatGPT
Model: GPT-6.2
Date: 2026-12-14

## Prompt
Analyze the updated DOM. Replace the broken #loginBtn locator.
Explain confidence and limitations.
```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```
## AI response
Suggested locator: form.auth-form button.btn-primary[type="submit"]
Confidence: high for the supplied DOM.
Future CSS class changes may break this locator.
