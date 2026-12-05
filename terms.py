#!/usr/bin/env python3
"""Собирает terms.html (условия использования): python3 terms.py. Оформление — как у privacy.html."""
import html

SUPPORT = '<a href="./">{}</a>'
PRIVACY = '<a href="privacy.html">{}</a>'

LANGS = {
    'en': dict(
        tab='English', title='Terms of Use', date='Effective 5 December 2026',
        summary=['Baker Calculator is a calculator for bread and dough recipes.', 'The basic calculator is free; Pro is an optional subscription.',
                 'Subscriptions are billed and managed by the App Store or Google Play.', 'Results are estimates: check them against your own experience.'],
        app=('The app', ['These terms apply to the Baker Calculator app for iPhone, iPad and Android ("the app"). By installing or using the app you agree to them. If you do not agree, please do not use the app.']),
        subscription=('Baker Calculator Pro', [
            'Pro unlocks additional features: water temperature, preferments, flour blends, true hydration, mixer friction, yeast conversion and waste allowance.',
            'Pro is an auto-renewable subscription, monthly or yearly. The yearly plan may start with a free trial; if you do not cancel before the trial ends, the yearly price is charged.',
            'Payment is charged to your App Store or Google Play account when you confirm the purchase (or when the trial ends).',
            'The subscription renews automatically unless it is cancelled at least 24 hours before the end of the current period. Your account is charged for renewal within 24 hours before the period ends.',
            'Prices are shown in the app before you buy and may differ by country.']),
        cancel=('Cancellation and refunds', ['You can manage or cancel your subscription at any time in your App Store or Google Play account settings. Cancelling stops future renewals; Pro stays active until the end of the period you have paid for. Refunds are handled by Apple or Google under their own rules.']),
        use=('Using the app', ['You may use the app for personal and commercial baking. You may not copy, modify, resell or reverse-engineer the app, or use it in a way that breaks the law or the rules of the store you got it from.']),
        disclaimer=('Calculations', ["The app calculates quantities and temperatures from the values you enter using common baking formulas. Results are estimates: flour, ovens, mixers and kitchens differ. Use your own judgement, especially with hot water and food safety. The app is provided \"as is\", without warranties of any kind."]),
        liability=('Liability', ['To the extent permitted by law, we are not liable for indirect or consequential losses, or for failed bakes, wasted ingredients or other results of using the calculations. Nothing in these terms limits rights you have under consumer law in your country.']),
        changes=('Changes', ['We may update these terms. The new version will be published on this page with a new effective date; continuing to use the app after that means you accept it.']),
        contact=('Contact', ['Questions about these terms: write to us through the ' + SUPPORT.format('support page') + '. How we handle data is described in the ' + PRIVACY.format('privacy policy') + '.']),
    ),
    'ru': dict(
        tab='Русский', title='Условия использования', date='Действуют с 5 декабря 2026 г.',
        summary=['Baker Calculator — калькулятор рецептов хлеба и теста.', 'Базовый калькулятор бесплатный, Pro — необязательная подписка.',
                 'Оплатой и управлением подпиской занимаются App Store или Google Play.', 'Результаты — расчётные: сверяйте их со своим опытом.'],
        app=('Приложение', ['Эти условия относятся к приложению Baker Calculator для iPhone, iPad и Android («приложение»). Устанавливая или используя приложение, вы соглашаетесь с ними. Если вы не согласны, не используйте приложение.']),
        subscription=('Baker Calculator Pro', [
            'Pro открывает дополнительные функции: температуру воды, преферменты, смеси муки, настоящую гидратацию, нагрев при замесе, пересчёт дрожжей и запас на потери.',
            'Pro — автоматически продлеваемая подписка на месяц или год. Годовой план может начинаться с бесплатного пробного периода; если не отменить подписку до его окончания, списывается годовая стоимость.',
            'Оплата списывается с аккаунта App Store или Google Play при подтверждении покупки (или после окончания пробного периода).',
            'Подписка продлевается автоматически, если не отменить её минимум за 24 часа до конца текущего периода. Плата за продление списывается в течение 24 часов до окончания периода.',
            'Цены показываются в приложении до покупки и могут отличаться в разных странах.']),
        cancel=('Отмена и возврат', ['Управлять подпиской и отменить её можно в любой момент в настройках аккаунта App Store или Google Play. После отмены подписка не продлевается, а Pro работает до конца оплаченного периода. Возвраты проводят Apple или Google по своим правилам.']),
        use=('Использование', ['Приложением можно пользоваться для домашней и коммерческой выпечки. Нельзя копировать, изменять, перепродавать или декомпилировать приложение, а также использовать его в нарушение закона или правил магазина, из которого оно установлено.']),
        disclaimer=('Расчёты', ['Приложение рассчитывает количества и температуры по введённым вами значениям с помощью общепринятых пекарских формул. Результаты расчётные: мука, печи, миксеры и кухни различаются. Полагайтесь и на свой опыт, особенно когда речь о горячей воде и безопасности продуктов. Приложение предоставляется «как есть», без каких-либо гарантий.']),
        liability=('Ответственность', ['В пределах, допустимых законом, мы не отвечаем за косвенные убытки, неудачную выпечку, испорченные ингредиенты и другие последствия использования расчётов. Эти условия не ограничивают права, которые даёт вам закон о защите прав потребителей вашей страны.']),
        changes=('Изменения', ['Мы можем обновлять эти условия. Новая версия публикуется на этой странице с новой датой; продолжая пользоваться приложением, вы принимаете её.']),
        contact=('Связь', ['Вопросы об условиях: напишите нам через ' + SUPPORT.format('страницу поддержки') + '. Как мы обращаемся с данными, описано в ' + PRIVACY.format('политике конфиденциальности') + '.']),
    ),
}

RTL = {'ar'}
SECTIONS = ['app', 'subscription', 'cancel', 'use', 'disclaimer', 'liability', 'changes', 'contact']
LISTS = {'subscription'}  # разделы-списки; в остальных абзацы (тексты уже содержат разметку ссылок)


def article(lang, d):
    dir_attr = ' dir="rtl"' if lang in RTL else ''
    out = [f'  <article class="lang" data-lang="{lang}" lang="{lang}"{dir_attr} hidden>',
           f'    <div>\n      <h1>{html.escape(d["title"])}</h1>\n      <div class="date">{html.escape(d["date"])}</div>\n    </div>',
           '    <div class="summary">\n      <ul>\n' + ''.join(f'        <li>{html.escape(x)}</li>\n' for x in d['summary']) + '      </ul>\n    </div>']
    for key in SECTIONS:
        title, items = d[key]
        body = ('      <ul>\n' + ''.join(f'        <li>{x}</li>\n' for x in items) + '      </ul>') if key in LISTS \
            else '\n'.join(f'      <p>{x}</p>' for x in items)
        out.append(f'    <section>\n      <h2>{html.escape(title)}</h2>\n{body}\n    </section>')
    out.append('  </article>')
    return '\n\n'.join(out)


tabs = '\n'.join(f'      <button role="tab" aria-selected="false" data-lang="{l}" lang="{l}">{html.escape(d["tab"])}</button>' for l, d in LANGS.items())
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Baker Calculator Terms</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Source+Sans+3:wght@400;600&display=swap">
<style>
  /* Сгенерировано terms.py — правьте тексты там. Одна колонка; язык выбирается вкладкой, #lang в адресе или языком браузера. */
  :root {{
    --bg: #F6F1E9; --card: #FFFDF9; --fg: #2B2118; --muted: #6E6152; --rule: #E4D9C8; --accent: #9C5522;
    --display: 'Fraunces', Georgia, 'Times New Roman', serif;
    --body: 'Source Sans 3', -apple-system, 'Segoe UI', Roboto, 'Noto Sans', sans-serif;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --bg: #1A1511; --card: #231D17; --fg: #F1E8DC; --muted: #B3A493; --rule: #3A3027; --accent: #E09A5F; color-scheme: dark }}
  }}
  [hidden] {{ display: none !important }}
  body {{ margin: 0; background: var(--bg); color: var(--fg); font: 17px/1.6 var(--body);
    padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
  main {{ max-width: 680px; margin: 0 auto; padding-block: 40px 64px; display: grid; gap: 28px; }}
  header {{ display: grid; gap: 10px; }}
  .app {{ font-size: 13px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: var(--accent); }}
  h1 {{ font: 600 clamp(30px, 6vw, 40px)/1.15 var(--display); margin: 0; text-wrap: balance; }}
  [lang="zh"] h1, [lang="hi"] h1, [lang="ar"] h1, [lang="zh"] h2, [lang="hi"] h2, [lang="ar"] h2 {{ font-family: var(--body); font-weight: 700; }}
  h2 {{ font: 600 21px/1.3 var(--display); margin: 0 0 6px; text-wrap: balance; }}
  .date {{ color: var(--muted); font-size: 15px; }}
  .tabs {{ display: flex; flex-wrap: wrap; gap: 6px; }}
  .tabs button {{ font: 600 15px var(--body); color: var(--fg); background: transparent; border: 1px solid var(--rule);
    border-radius: 999px; padding: 6px 14px; cursor: pointer; }}
  .tabs button[aria-selected="true"] {{ background: var(--accent); border-color: var(--accent); color: var(--bg); }}
  .tabs button:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
  .summary {{ background: var(--card); border: 1px solid var(--rule); border-radius: 14px; padding: 18px 20px; }}
  .summary ul {{ margin: 0; padding-inline-start: 20px; display: grid; gap: 4px; }}
  section {{ border-top: 1px solid var(--rule); padding-top: 20px; }}
  section p, section ul {{ margin: 0 0 10px; }}
  section ul {{ padding-inline-start: 20px; }}
  a {{ color: var(--accent); }}
  .lang {{ display: grid; gap: 22px; }}
</style>
</head>
<body>
<main>
  <header>
    <div class="app">Baker Calculator</div>
    <div class="tabs" role="tablist">
{tabs}
    </div>
  </header>

{chr(10).join(article(l, d) for l, d in LANGS.items())}
</main>

<script>
  const langs = {list(LANGS)};
  const tabs = document.querySelectorAll('.tabs button');
  const show = (lang) => {{
    tabs.forEach((b) => b.setAttribute('aria-selected', String(b.dataset.lang === lang)));
    document.querySelectorAll('article.lang').forEach((a) => (a.hidden = a.dataset.lang !== lang));
    document.documentElement.lang = lang;
  }};
  tabs.forEach((b) => b.addEventListener('click', () => {{ show(b.dataset.lang); history.replaceState(null, '', '#' + b.dataset.lang); }}));
  // Язык: #ru в адресе (так открывает приложение), иначе язык браузера, иначе английский.
  const pick = (code) => langs.find((l) => (code || '').toLowerCase().startsWith(l));
  const fromUrl = () => show(pick(location.hash.slice(1)) || pick(navigator.language) || 'en');
  window.addEventListener('hashchange', fromUrl);
  fromUrl();
</script>
</body>
</html>
'''
open('terms.html', 'w').write(page)
print('ok')
