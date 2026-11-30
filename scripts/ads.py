"""Reklam altyapısı (konsey kararı, 30 Kasım 2026).

Kurallar:
- `config.json` → `ads.enabled` false ise çıktıda reklama ait hiçbir iz kalmaz (bant, betik, ads.txt, alan).
- Açıkken ziyaretçi "Çerezlere izin ver" demeden Google'a hiçbir istek gitmez; betik yalnız izinden sonra,
  reklam alanı ekrana yaklaşınca eklenir. Reklamlar kişiselleştirilmemiş istenir (requestNonPersonalizedAds=1).
- Reklam yalnız ön bilgisinde `ads: true` yazan rehberde, içeriğin sonunda tek alan olarak çıkar.
- Sağlık, hukuk, çocuk ve öğrenci, mağdur ve güvenlik, para ve karşılaştırma rehberlerinde reklam yasak;
  bu rehberlere `ads: true` yazılırsa derleme durur.
- Yurt dışı aktarım dayanağı (`ads.transfer_basis`) yazılmadan reklam açılamaz.
"""
from __future__ import annotations

import html
import json
import re

e = html.escape

CLIENT_RE = re.compile(r"^ca-pub-\d{16}$")
SLOT_RE = re.compile(r"^\d{6,20}$")
ADS_TXT_RE = re.compile(r"^google\.com, pub-\d{16}, DIRECT, f08c47fec0942fa0$")
STORAGE_KEY = "mt-reklam"

BLOCKED_TOPICS = {"guvenlik", "egitim", "uretim"}  # güvenlik ve mağdur, öğrenci ve çocuk, para
BLOCKED_TYPES = {"karsilastirma"}  # tarafsızlık: karşılaştırmada reklam yok
BLOCKED_SLUGS = {
    # sağlık
    "tahlil-sonucu-yapay-zeka", "claude-beslenme-kocu",
    # hukuk
    "avukatlar-icin-yapay-zeka", "isyerinde-yapay-zeka-kullanmak", "sozlesme-sablonu", "yapay-zeka-sozlesme-kontrol",
    "yapay-zekayla-dilekce", "yapay-zeka-ve-telif", "sirket-yapay-zeka-politikasi", "sohbet-robotu-kurmadan-once",
    "yapay-zeka-icerik-etiketi", "muhasebeciler-icin-yapay-zeka",
    # para ve test yöntemi
    "yapay-zeka-aboneligi-turkiye", "yapay-zekaya-hesap-yaptirmak", "test-yontemi",
}


def settings(cfg: dict) -> dict:
    return cfg.get("ads") or {}


def enabled(cfg: dict) -> bool:
    return bool(settings(cfg).get("enabled"))


def validate_config(cfg: dict) -> None:
    if not enabled(cfg):
        return
    a = settings(cfg)
    if not CLIENT_RE.match(a.get("client") or ""):
        raise ValueError("Reklam açık ama 'ads.client' ca-pub- ile başlayan 16 haneli yayıncı kimliği değil.")
    if not SLOT_RE.match(str(a.get("slot") or "")):
        raise ValueError("Reklam açık ama 'ads.slot' (AdSense reklam birimi numarası) boş ya da hatalı.")
    if not (a.get("transfer_basis") or "").strip():
        raise ValueError("Reklam açık ama 'ads.transfer_basis' boş: Google'a yurt dışı aktarımın KVKK m.9 dayanağı "
                         "yazılmadan reklam açılamaz.")


def blocked_reason(g: dict) -> str | None:
    if g["slug"] in BLOCKED_SLUGS:
        return "sağlık, hukuk ya da para rehberi"
    if g.get("topic") in BLOCKED_TOPICS:
        return f"'{g['topic']}' konusundaki rehberler"
    if g.get("type") in BLOCKED_TYPES:
        return "karşılaştırma rehberi"
    return None


def check_guides(guides: list[dict]) -> None:
    for g in guides:
        if g.get("ads") and (why := blocked_reason(g)):
            raise ValueError(f"{g['slug']}.md: 'ads: true' yazılamaz ({why}); bu rehberlerde reklam yasak.")


def wants_slot(g: dict, cfg: dict) -> bool:
    return enabled(cfg) and bool(g.get("ads")) and not g.get("draft") and blocked_reason(g) is None


def slot_html(cfg: dict) -> str:
    a = settings(cfg)
    return (f'<aside class="ad" aria-label="Reklam"><span class="ad-label">Reklam</span>'
            f'<ins class="adsbygoogle" style="display:block" data-ad-client="{e(a["client"])}" '
            f'data-ad-slot="{e(str(a["slot"]))}" data-ad-format="auto" data-full-width-responsive="true"></ins></aside>')


def head_js() -> str:
    """Boyamadan önce: izin varsa reklam alanı yer ayırsın (sonradan kayma olmasın)."""
    return (f'try{{if(localStorage.getItem("{STORAGE_KEY}")==="evet")'
            'document.documentElement.classList.add("ads-on")}catch(e){}')


def consent_html(privacy_href: str) -> str:
    return (f'<div class="consent" id="reklam-izni" role="region" aria-label="Çerez izni" hidden>'
            '<div class="wrap"><p>Bu sayfanın sonunda Google reklamı gösterebilmem için Google\'ın çerez kullanmasına '
            'izin vermen gerekiyor. Reklam sana göre seçilmez. İzin verirsen Google çerez kullanır ve IP adresin yurt '
            'dışına, Google\'a gider. İzin vermezsen Google\'a hiçbir şey gönderilmez. '
            f'<a href="{e(privacy_href)}">Ayrıntılar</a></p>'
            '<div class="consent-actions"><button type="button" class="consent-btn" data-consent="hayir">Çerezsiz devam et</button>'
            '<button type="button" class="consent-btn" data-consent="evet">Çerezlere izin ver</button></div></div></div>\n')


def footer_link() -> str:
    return ' &nbsp;|&nbsp; <a href="#reklam-izni" data-consent-open>Çerez tercihleri</a>'


def loader_js(cfg: dict) -> str:
    client = json.dumps(settings(cfg)["client"])
    return ("(function(){var K='" + STORAGE_KEY + "',box=document.getElementById('reklam-izni');if(!box)return;\n"
            "function get(){try{return localStorage.getItem(K)}catch(e){return null}}\n"
            "function set(v){try{localStorage.setItem(K,v)}catch(e){}}\n"
            "var slots=document.querySelectorAll('ins.adsbygoogle');\n"
            "function load(){if(!slots.length||window.__mtAds)return;window.__mtAds=1;\n"
            "  var go=function(){var s=document.createElement('script');s.async=true;s.crossOrigin='anonymous';\n"
            "    s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+encodeURIComponent(" + client + ");\n"
            "    document.head.appendChild(s);var q=window.adsbygoogle=window.adsbygoogle||[];q.requestNonPersonalizedAds=1;\n"
            "    [].forEach.call(slots,function(){q.push({})})};\n"
            "  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(en){\n"
            "    if(en.some(function(x){return x.isIntersecting})){io.disconnect();go()}},{rootMargin:'600px'});\n"
            "    [].forEach.call(slots,function(s){io.observe(s)})}else go()}\n"
            "var v=get();if(v==='evet'){document.documentElement.classList.add('ads-on');load()}\n"
            "else if(v!=='hayir'&&slots.length)box.hidden=false;\n"
            "[].forEach.call(box.querySelectorAll('[data-consent]'),function(b){b.addEventListener('click',function(){\n"
            "  var c=b.getAttribute('data-consent'),was=get();set(c);box.hidden=true;\n"
            "  if(c==='evet'){document.documentElement.classList.add('ads-on');load()}\n"
            "  else if(was==='evet')location.reload()})});\n"
            "[].forEach.call(document.querySelectorAll('[data-consent-open]'),function(a){a.addEventListener('click',function(ev){\n"
            "  ev.preventDefault();box.hidden=false;var f=box.querySelector('button');if(f)f.focus()})});\n"
            "})();")


def ads_txt(cfg: dict) -> str:
    line = f'google.com, {settings(cfg)["client"].replace("ca-", "", 1)}, DIRECT, f08c47fec0942fa0'
    if not ADS_TXT_RE.match(line):
        raise ValueError("ads.txt satırı beklenen biçimde değil: " + line)
    return line + "\n"


PRIVACY_NO_ADS = ("Bu site çerez kullanmaz, ziyaretçi takibi yapmaz ve form içermez. Rehberlerdeki şablon alanlarına "
                  "yazdıkların ve meslek aracındaki seçimlerin yalnızca tarayıcında kalır, hiçbir yere gönderilmez.")
PRIVACY_ADS_LEAD = ("Bu site kendi adına çerez kullanmaz, ziyaretçi takibi yapmaz ve form içermez. Rehberlerdeki şablon "
                    "alanlarına yazdıkların ve meslek aracındaki seçimlerin yalnızca tarayıcında kalır, hiçbir yere "
                    "gönderilmez. Reklamlarla ilgili istisna aşağıda.")


def privacy_lead(cfg: dict) -> str:
    return PRIVACY_ADS_LEAD if enabled(cfg) else PRIVACY_NO_ADS


def privacy_ads(cfg: dict) -> str:
    if not enabled(cfg):
        return ""
    basis = e(settings(cfg)["transfer_basis"].strip())
    return ("    <h3 id=\"reklam\">Reklamlar</h3>\n"
            "    <p>Bazı genel rehberlerin sonunda Google AdSense reklamı gösteriyorum. Sağlık, hukuk, çocuk ve öğrenci, "
            "güvenlik, para ve karşılaştırma rehberlerinde reklam yok. Reklam kodu yalnızca sen \"Çerezlere izin ver\" "
            "dersen yüklenir; izin vermezsen Google'a hiçbir istek gitmez ve o sayfada reklam gösterilmez. Seçimin yalnızca "
            "kendi tarayıcında saklanır.</p>\n"
            "    <p>İzin verirsen Google LLC ve bağlı şirketleri reklamı göstermek, aynı reklamın sık gösterilmesini "
            "sınırlamak, gösterimleri raporlamak ve sahte tıklamaları tespit etmek için tarayıcına çerez yerleştirir ve "
            "okur; IP adresin, tarayıcı ve cihaz bilgilerin ile ziyaret ettiğin sayfa Google'a, yani yurt dışına "
            "(başta ABD ve İrlanda) aktarılır. Reklamları kişiselleştirilmemiş olarak istiyorum: Google reklamı sayfanın "
            "içeriğine göre seçer, geçmiş gezinmene göre değil. Çerezler için dayanak açık rızandır (KVKK m.5/1); "
            f"yurt dışına aktarımın dayanağı: {basis}</p>\n"
            "    <p>İznini sayfanın altındaki \"Çerez tercihleri\" bağlantısından istediğin an geri alabilirsin; geri "
            "aldığında reklam kodu bir daha yüklenmez. Google'ın bu verileri nasıl kullandığını "
            "<a href=\"https://policies.google.com/technologies/partner-sites?hl=tr\" rel=\"noopener\">Google'ın "
            "açıklamasında</a> okuyabilirsin.</p>\n")
