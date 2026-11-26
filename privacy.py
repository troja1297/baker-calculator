#!/usr/bin/env python3
"""Собирает privacy.html из текстов на всех языках приложения: python3 privacy.py"""
import html

SUPPORT = '<a href="./">{}</a>'
RC = '<a href="https://www.revenuecat.com/privacy">{}</a>'

# Порядок как в приложении. Каждый язык: подпись вкладки, тексты разделов.
LANGS = {
    'en': dict(
        tab='English', title='Privacy Policy', date='Effective 25 November 2026',
        summary=['No account and no sign-up.', 'Your recipes and settings stay on your device.',
                 'No ads, no analytics, no tracking across apps.', 'Payments are handled by Apple or Google. We never see your card details.'],
        device=('Data stored on your device', ["Baker Calculator saves your recipes, your chosen language and the state of your Pro subscription in the app's local storage on your device. This data is not sent to us or to anyone else. Deleting the app deletes it."]),
        purchases=('Purchases and subscriptions', [
            'Baker Calculator Pro is sold as an auto-renewable subscription through the App Store or Google Play. The store processes the payment under its own privacy policy, and we receive no payment card or billing details.',
            'To confirm that your subscription is active, the app uses RevenueCat, Inc. RevenueCat receives a random anonymous app user ID, your purchase and transaction history for this app, and basic technical data: device model, operating system and app version, store country and IP address. It does not receive your name or email. See the ' + RC.format('RevenueCat privacy policy') + '.',
            'You can manage or cancel your subscription at any time in your App Store or Google Play account settings.']),
        dont=("What we don't do", ["We don't show ads and don't use advertising identifiers.", "We don't use analytics or crash-reporting services.",
                                   "We don't sell or share personal data.", "We don't track you across other apps or websites."]),
        children=('Children', ['The app is not directed at children under 13 and does not knowingly collect their personal data.']),
        rights=('Your rights', ['Because we hold no personal data on our side, there is nothing for us to export or delete. To have your anonymous purchase record removed from RevenueCat, contact us through the ' + SUPPORT.format('support page') + '.']),
        changes=('Changes', ['If this policy changes, we will update it on this page and change the effective date above.']),
    ),
    'zh': dict(
        tab='简体中文', title='隐私政策', date='2026 年 11 月 25 日起生效',
        summary=['无需账户，无需注册。', '你的配方和设置只保存在你的设备上。', '没有广告、没有分析统计，也不会跨应用追踪。', '付款由 Apple 或 Google 处理，我们看不到你的银行卡信息。'],
        device=('保存在设备上的数据', ['Baker Calculator 会把你的配方、所选语言和 Pro 订阅状态保存在设备上的应用本地存储中。这些数据不会发送给我们或任何其他人。删除应用即会删除这些数据。']),
        purchases=('购买与订阅', [
            'Baker Calculator Pro 通过 App Store 或 Google Play 以自动续订订阅的形式销售。付款由商店按其自身的隐私政策处理，我们不会收到任何银行卡或账单信息。',
            '为确认你的订阅是否有效，应用使用 RevenueCat, Inc. 的服务。RevenueCat 会收到一个随机的匿名应用用户 ID、你在本应用中的购买和交易记录，以及基本技术数据：设备型号、操作系统和应用版本、商店所在国家/地区和 IP 地址。它不会收到你的姓名或电子邮箱。详见 ' + RC.format('RevenueCat 隐私政策') + '。',
            '你可以随时在 App Store 或 Google Play 账户设置中管理或取消订阅。']),
        dont=('我们不做的事', ['不展示广告，不使用广告标识符。', '不使用分析或崩溃报告服务。', '不出售或分享个人数据。', '不在其他应用或网站中追踪你。']),
        children=('儿童', ['本应用不面向 13 岁以下儿童，也不会有意收集他们的个人数据。']),
        rights=('你的权利', ['由于我们这边不保存任何个人数据，因此没有可供导出或删除的内容。如需从 RevenueCat 删除你的匿名购买记录，请通过' + SUPPORT.format('支持页面') + '联系我们。']),
        changes=('变更', ['如本政策有变，我们会在本页更新，并修改上方的生效日期。']),
    ),
    'hi': dict(
        tab='हिन्दी', title='गोपनीयता नीति', date='25 नवंबर 2026 से प्रभावी',
        summary=['कोई खाता नहीं, कोई साइन-अप नहीं।', 'आपकी रेसिपी और सेटिंग आपके डिवाइस पर ही रहती हैं।',
                 'कोई विज्ञापन नहीं, कोई एनालिटिक्स नहीं, ऐप्स के पार कोई ट्रैकिंग नहीं।', 'भुगतान Apple या Google संभालते हैं। हम आपके कार्ड का विवरण कभी नहीं देखते।'],
        device=('आपके डिवाइस पर सहेजा गया डेटा', ['Baker Calculator आपकी रेसिपी, चुनी गई भाषा और Pro सदस्यता की स्थिति आपके डिवाइस पर ऐप के लोकल स्टोरेज में सहेजता है। यह डेटा न हमें भेजा जाता है, न किसी और को। ऐप हटाने पर यह भी हट जाता है।']),
        purchases=('खरीदारी और सदस्यता', [
            'Baker Calculator Pro, App Store या Google Play के ज़रिए अपने-आप नवीनीकृत होने वाली सदस्यता के रूप में बेचा जाता है। भुगतान स्टोर अपनी गोपनीयता नीति के तहत संसाधित करता है, और हमें कोई कार्ड या बिलिंग विवरण नहीं मिलता।',
            'आपकी सदस्यता सक्रिय है या नहीं, यह जाँचने के लिए ऐप RevenueCat, Inc. का उपयोग करता है। RevenueCat को एक यादृच्छिक गुमनाम ऐप यूज़र ID, इस ऐप में आपकी खरीदारी और लेन-देन का इतिहास, और बुनियादी तकनीकी डेटा मिलता है: डिवाइस मॉडल, ऑपरेटिंग सिस्टम और ऐप का संस्करण, स्टोर का देश और IP पता। इसे आपका नाम या ईमेल नहीं मिलता। देखें ' + RC.format('RevenueCat की गोपनीयता नीति') + '।',
            'आप अपनी सदस्यता कभी भी App Store या Google Play खाते की सेटिंग में प्रबंधित या रद्द कर सकते हैं।']),
        dont=('हम क्या नहीं करते', ['हम विज्ञापन नहीं दिखाते और विज्ञापन पहचानकर्ता का उपयोग नहीं करते।', 'हम एनालिटिक्स या क्रैश-रिपोर्टिंग सेवाओं का उपयोग नहीं करते।',
                                     'हम व्यक्तिगत डेटा न बेचते हैं, न साझा करते हैं।', 'हम आपको दूसरे ऐप्स या वेबसाइटों पर ट्रैक नहीं करते।']),
        children=('बच्चे', ['यह ऐप 13 वर्ष से कम उम्र के बच्चों के लिए नहीं है और जानबूझकर उनका व्यक्तिगत डेटा एकत्र नहीं करता।']),
        rights=('आपके अधिकार', ['हम अपनी ओर से कोई व्यक्तिगत डेटा नहीं रखते, इसलिए निर्यात करने या हटाने के लिए कुछ नहीं है। RevenueCat से अपना गुमनाम खरीदारी रिकॉर्ड हटवाने के लिए ' + SUPPORT.format('सहायता पेज') + ' के ज़रिए हमसे संपर्क करें।']),
        changes=('बदलाव', ['अगर यह नीति बदलती है, तो हम इस पेज को अपडेट करेंगे और ऊपर दी गई प्रभावी तिथि बदल देंगे।']),
    ),
    'es': dict(
        tab='Español', title='Política de privacidad', date='Vigente desde el 25 de noviembre de 2026',
        summary=['Sin cuenta ni registro.', 'Tus recetas y ajustes se quedan en tu dispositivo.',
                 'Sin anuncios, sin analítica y sin seguimiento entre apps.', 'Los pagos los gestionan Apple o Google. Nunca vemos los datos de tu tarjeta.'],
        device=('Datos guardados en tu dispositivo', ['Baker Calculator guarda tus recetas, el idioma elegido y el estado de tu suscripción Pro en el almacenamiento local de la app en tu dispositivo. Estos datos no se envían ni a nosotros ni a nadie más. Al borrar la app, se borran.']),
        purchases=('Compras y suscripciones', [
            'Baker Calculator Pro se vende como suscripción de renovación automática a través del App Store o Google Play. La tienda procesa el pago según su propia política de privacidad y no recibimos ningún dato de tarjeta ni de facturación.',
            'Para comprobar que tu suscripción está activa, la app utiliza RevenueCat, Inc. RevenueCat recibe un identificador anónimo y aleatorio de usuario de la app, tu historial de compras y transacciones en esta app y datos técnicos básicos: modelo del dispositivo, versión del sistema operativo y de la app, país de la tienda y dirección IP. No recibe tu nombre ni tu correo electrónico. Consulta la ' + RC.format('política de privacidad de RevenueCat') + '.',
            'Puedes gestionar o cancelar tu suscripción en cualquier momento en los ajustes de tu cuenta del App Store o Google Play.']),
        dont=('Lo que no hacemos', ['No mostramos anuncios ni usamos identificadores publicitarios.', 'No usamos servicios de analítica ni de informes de fallos.',
                                    'No vendemos ni compartimos datos personales.', 'No te seguimos en otras apps ni sitios web.']),
        children=('Menores', ['La app no está dirigida a menores de 13 años y no recopila conscientemente sus datos personales.']),
        rights=('Tus derechos', ['Como no guardamos datos personales de nuestro lado, no hay nada que exportar ni borrar. Para eliminar tu registro anónimo de compras en RevenueCat, escríbenos a través de la ' + SUPPORT.format('página de soporte') + '.']),
        changes=('Cambios', ['Si esta política cambia, la actualizaremos en esta página y cambiaremos la fecha de vigencia indicada arriba.']),
    ),
    'fr': dict(
        tab='Français', title='Politique de confidentialité', date='En vigueur depuis le 25 novembre 2026',
        summary=['Ni compte ni inscription.', 'Vos recettes et réglages restent sur votre appareil.',
                 'Ni publicité, ni statistiques, ni suivi entre applications.', 'Les paiements sont gérés par Apple ou Google. Nous ne voyons jamais vos données de carte.'],
        device=('Données enregistrées sur votre appareil', ['Baker Calculator enregistre vos recettes, la langue choisie et l’état de votre abonnement Pro dans le stockage local de l’application sur votre appareil. Ces données ne sont envoyées ni à nous ni à personne d’autre. Supprimer l’application les supprime.']),
        purchases=('Achats et abonnements', [
            'Baker Calculator Pro est vendu sous forme d’abonnement à renouvellement automatique via l’App Store ou Google Play. Le paiement est traité par la boutique selon sa propre politique de confidentialité, et nous ne recevons aucune donnée de carte ni de facturation.',
            'Pour vérifier que votre abonnement est actif, l’application utilise RevenueCat, Inc. RevenueCat reçoit un identifiant utilisateur anonyme et aléatoire, votre historique d’achats et de transactions dans cette application, ainsi que des données techniques de base : modèle de l’appareil, versions du système et de l’application, pays de la boutique et adresse IP. Il ne reçoit ni votre nom ni votre e-mail. Consultez la ' + RC.format('politique de confidentialité de RevenueCat') + '.',
            'Vous pouvez gérer ou résilier votre abonnement à tout moment dans les réglages de votre compte App Store ou Google Play.']),
        dont=('Ce que nous ne faisons pas', ['Nous n’affichons pas de publicité et n’utilisons pas d’identifiants publicitaires.', 'Nous n’utilisons aucun service de statistiques ni de rapports de plantage.',
                                             'Nous ne vendons ni ne partageons de données personnelles.', 'Nous ne vous suivons pas dans d’autres applications ou sites web.']),
        children=('Enfants', ['L’application ne s’adresse pas aux enfants de moins de 13 ans et ne collecte pas sciemment leurs données personnelles.']),
        rights=('Vos droits', ['Comme nous ne conservons aucune donnée personnelle de notre côté, il n’y a rien à exporter ni à supprimer. Pour faire supprimer votre historique d’achats anonyme chez RevenueCat, contactez-nous via la ' + SUPPORT.format('page d’assistance') + '.']),
        changes=('Modifications', ['Si cette politique change, nous la mettrons à jour sur cette page et modifierons la date d’entrée en vigueur ci-dessus.']),
    ),
    'ar': dict(
        tab='العربية', title='سياسة الخصوصية', date='سارية اعتبارًا من 25 نوفمبر 2026',
        summary=['لا حساب ولا تسجيل.', 'تبقى وصفاتك وإعداداتك على جهازك.', 'لا إعلانات ولا تحليلات ولا تتبّع عبر التطبيقات.', 'تتولى Apple أو Google عمليات الدفع. لا نرى بيانات بطاقتك أبدًا.'],
        device=('البيانات المحفوظة على جهازك', ['يحفظ Baker Calculator وصفاتك واللغة التي اخترتها وحالة اشتراك Pro في التخزين المحلي للتطبيق على جهازك. لا تُرسل هذه البيانات إلينا ولا إلى أي جهة أخرى، وتُحذف بحذف التطبيق.']),
        purchases=('المشتريات والاشتراكات', [
            'يُباع Baker Calculator Pro كاشتراك يتجدد تلقائيًا عبر App Store أو Google Play. يعالج المتجر عملية الدفع وفق سياسة الخصوصية الخاصة به، ولا نتلقى أي بيانات بطاقة أو فوترة.',
            'للتحقق من أن اشتراكك نشط، يستخدم التطبيق خدمة RevenueCat, Inc. تتلقى RevenueCat معرّف مستخدم عشوائيًا مجهول الهوية، وسجل مشترياتك ومعاملاتك في هذا التطبيق، وبيانات تقنية أساسية: طراز الجهاز وإصدار نظام التشغيل والتطبيق وبلد المتجر وعنوان IP. ولا تتلقى اسمك أو بريدك الإلكتروني. راجع ' + RC.format('سياسة خصوصية RevenueCat') + '.',
            'يمكنك إدارة اشتراكك أو إلغاؤه في أي وقت من إعدادات حسابك في App Store أو Google Play.']),
        dont=('ما لا نفعله', ['لا نعرض إعلانات ولا نستخدم معرّفات إعلانية.', 'لا نستخدم خدمات التحليلات أو تقارير الأعطال.', 'لا نبيع البيانات الشخصية ولا نشاركها.', 'لا نتتبعك في التطبيقات أو المواقع الأخرى.']),
        children=('الأطفال', ['التطبيق غير موجّه للأطفال دون 13 عامًا، ولا يجمع بياناتهم الشخصية عن علم.']),
        rights=('حقوقك', ['لأننا لا نحتفظ بأي بيانات شخصية من جهتنا، لا يوجد ما نصدّره أو نحذفه. لحذف سجل مشترياتك المجهول من RevenueCat، تواصل معنا عبر ' + SUPPORT.format('صفحة الدعم') + '.']),
        changes=('التغييرات', ['إذا تغيّرت هذه السياسة، فسنحدّث هذه الصفحة ونغيّر تاريخ السريان أعلاه.']),
    ),
    'ru': dict(
        tab='Русский', title='Политика конфиденциальности', date='Действует с 25 ноября 2026 г.',
        summary=['Без аккаунта и регистрации.', 'Рецепты и настройки хранятся только на вашем устройстве.',
                 'Нет рекламы, аналитики и отслеживания между приложениями.', 'Оплату проводят Apple или Google. Данные карты мы не видим.'],
        device=('Данные на устройстве', ['Baker Calculator сохраняет ваши рецепты, выбранный язык и статус подписки Pro в локальном хранилище приложения на устройстве. Эти данные не передаются ни нам, ни третьим лицам и удаляются вместе с приложением.']),
        purchases=('Покупки и подписка', [
            'Baker Calculator Pro продаётся как автоматически продлеваемая подписка через App Store или Google Play. Платёж обрабатывает магазин по своей политике конфиденциальности. Данные карты и платёжные реквизиты к нам не попадают.',
            'Чтобы проверить, активна ли подписка, приложение использует сервис RevenueCat, Inc. RevenueCat получает случайный анонимный идентификатор пользователя приложения, историю покупок в этом приложении и технические данные: модель устройства, версии системы и приложения, страну магазина и IP-адрес. Имя и email сервис не получает. Подробнее в ' + RC.format('политике RevenueCat') + '.',
            'Управлять подпиской и отменить её можно в любой момент в настройках аккаунта App Store или Google Play.']),
        dont=('Чего мы не делаем', ['Не показываем рекламу и не используем рекламные идентификаторы.', 'Не используем сервисы аналитики и отчётов о сбоях.',
                                    'Не продаём и не передаём персональные данные.', 'Не отслеживаем вас в других приложениях и на сайтах.']),
        children=('Дети', ['Приложение не предназначено для детей младше 13 лет и сознательно не собирает их данные.']),
        rights=('Ваши права', ['Мы не храним у себя персональных данных, поэтому выгружать или удалять с нашей стороны нечего. Чтобы удалить анонимную запись о покупках из RevenueCat, напишите нам через ' + SUPPORT.format('страницу поддержки') + '.']),
        changes=('Изменения', ['Если политика изменится, мы обновим эту страницу и дату вступления в силу.']),
    ),
}
RTL = {'ar'}
SECTIONS = ['device', 'purchases', 'dont', 'children', 'rights', 'changes']
LISTS = {'dont'}  # разделы-списки; в остальных абзацы (тексты уже содержат разметку ссылок)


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
<title>Baker Calculator Privacy</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Source+Sans+3:wght@400;600&display=swap">
<style>
  /* Сгенерировано privacy.py — правьте тексты там. Одна колонка; язык выбирается вкладкой, #lang в адресе или языком браузера. */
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
open('privacy.html', 'w').write(page)
print('ok')
