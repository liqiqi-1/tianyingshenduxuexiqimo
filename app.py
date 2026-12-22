"""Local multilingual customer-service demo with scripted speech and catalog data."""

from __future__ import annotations

import base64
import binascii
import json
import os
import sys
import threading
import tempfile
import uuid
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

import numpy as np
import soundfile as sf

PROJECT_ROOT = Path(__file__).resolve().parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
MAX_REQUEST_BYTES = 24 * 1024 * 1024
PORT = 8765
MAX_AUDIO_BYTES = 16 * 1024 * 1024
MAX_AUDIO_SECONDS = 25
ASR_MODEL_DIR = Path(
    os.environ.get(
        "NORDLINE_ASR_MODEL_DIR",
        str(PROJECT_ROOT / "models" / "funasr_nano_asr"),
    )
)
QWEN_TOKENIZER_DIR = Path(
    os.environ.get(
        "NORDLINE_QWEN_TOKENIZER_DIR",
        str(PROJECT_ROOT / "assets" / "qwen3-0.6b"),
    )
)
FUNASR_SOURCE_DIR = PROJECT_ROOT / "FunASR-main"
ASR_LANGUAGE_PROMPTS = {
    "cmn": "中文",
    "deu": "德语",
    "eng": "英语",
    "fin": "芬兰语",
    "fra": "法语",
    "ita": "意大利语",
    "nld": "荷兰语",
    "pol": "波兰语",
    "por": "葡萄牙语",
    "rus": "俄语",
    "spa": "西班牙语",
    "swe": "瑞典语",
}

SUPPORTED_LOCALES = {"zh", "en", "de"}

LANGUAGE_NAMES = {
    "cmn": {"zh": "中文", "en": "Mandarin Chinese", "de": "Mandarin-Chinesisch"},
    "deu": {"zh": "德语", "en": "German", "de": "Deutsch"},
    "eng": {"zh": "英语", "en": "English", "de": "Englisch"},
    "fin": {"zh": "芬兰语", "en": "Finnish", "de": "Finnisch"},
    "fra": {"zh": "法语", "en": "French", "de": "Französisch"},
    "ita": {"zh": "意大利语", "en": "Italian", "de": "Italienisch"},
    "nld": {"zh": "荷兰语", "en": "Dutch", "de": "Niederländisch"},
    "pol": {"zh": "波兰语", "en": "Polish", "de": "Polnisch"},
    "por": {"zh": "葡萄牙语", "en": "Portuguese", "de": "Portugiesisch"},
    "rus": {"zh": "俄语", "en": "Russian", "de": "Russisch"},
    "spa": {"zh": "西班牙语", "en": "Spanish", "de": "Spanisch"},
    "swe": {"zh": "瑞典语", "en": "Swedish", "de": "Schwedisch"},
}

INTENT_LABELS = {
    "zh": {
        "shipping": "订单与物流",
        "returns": "退换与退款",
        "payment": "付款问题",
        "product": "商品咨询",
        "human": "人工服务",
        "general": "其他咨询",
    },
    "en": {
        "shipping": "Orders & delivery",
        "returns": "Returns & refunds",
        "payment": "Payment",
        "product": "Product question",
        "human": "Human support",
        "general": "General question",
    },
    "de": {
        "shipping": "Bestellung & Versand",
        "returns": "Rückgabe & Erstattung",
        "payment": "Zahlung",
        "product": "Produktfrage",
        "human": "Persönlicher Service",
        "general": "Allgemeine Frage",
    },
}

RESPONSES = {
    "shipping": {
        "zh": "演示订单 NL-482913 的包裹已于 12 月 17 日在法兰克福完成清关，正转运至柏林当地配送网络，预计 12 月 20 日送达。跨境物流超过 48 小时没有新扫描时，我可以为您登记人工核查。",
        "en": "Demo order NL-482913 cleared customs at the Frankfurt hub on Dec 17 and is moving into Berlin's local delivery network. The current estimate is Dec 20. If cross-border tracking has no new scan for 48 hours, I can flag it for a support review.",
        "de": "Die Demo-Bestellung NL-482913 hat am 17. Dezember das Zollzentrum Frankfurt verlassen und wird an das Berliner Zustellnetz übergeben. Die Zustellung ist derzeit für den 20. Dezember geplant. Gibt es 48 Stunden lang keinen neuen Scan, kann ich eine Prüfung durch den Support vormerken.",
    },
    "returns": {
        "zh": "演示订单 NL-481762 中的 Alpine Trek GTX 徒步鞋已于 12 月 16 日送达。签收后 30 天内可申请退货，鞋子需未使用并保留原包装。此处仅展示退货规则，不会提交真实申请。",
        "en": "The Alpine Trek GTX shoes in demo order NL-481762 were delivered on Dec 16. You can request a return within 30 days of delivery if they are unworn and in their original packaging. This demo does not submit a real return.",
        "de": "Die Alpine Trek GTX aus der Demobestellung NL-481762 wurde am 16. Dezember zugestellt. Eine Rückgabe ist innerhalb von 30 Tagen nach Erhalt möglich, sofern die Schuhe ungetragen und originalverpackt sind. Diese Demo sendet keine echte Rückgabeanfrage.",
    },
    "payment": {
        "zh": "演示订单 NL-484208 中的 Mastercard 付款目前显示为预授权，金额为 €129.00（含 VAT）。订单确认后状态会同步；银行卡预授权通常在 3–5 个工作日内完成或释放。",
        "en": "Demo order NL-484208 shows a €129.00 Mastercard authorization, including VAT. The order status updates when payment confirmation arrives. A card authorization is usually completed or released within 3–5 business days.",
        "de": "Für die Demobestellung NL-484208 wird die Mastercard-Zahlung über 129,00 € inklusive MwSt. derzeit als Vorautorisierung angezeigt. Nach Bestätigung der Bestellung wird der Zahlungsstatus aktualisiert. Eine Kartenreservierung wird meist innerhalb von 3–5 Werktagen abgeschlossen oder freigegeben.",
    },
    "product": {
        "zh": "Stormpack 28L 防水背包容量为 28 升，重量约 1.1 千克，采用再生防撕裂面料，配有可收纳防雨罩和 15 英寸电脑夹层。演示目录显示黑曜灰款有库存，售价 €119.00（含 VAT）。",
        "en": "The Stormpack 28L waterproof backpack holds 28 litres and weighs about 1.1 kg. It uses recycled ripstop fabric and includes a stowable rain cover and a 15-inch laptop sleeve. The demo catalogue shows Obsidian in stock at €119.00, including VAT.",
        "de": "Der wasserdichte Stormpack 28L fasst 28 Liter und wiegt etwa 1,1 kg. Er besteht aus recyceltem Ripstop-Gewebe und hat eine verstaubare Regenhülle sowie ein Fach für 15-Zoll-Laptops. Im Demokatalog ist Obsidian für 119,00 € inklusive MwSt. verfügbar.",
    },
    "human": {
        "zh": "我已记录您希望联系人工客服。演示环境不会创建真实工单；正式系统可在这里提交会话记录并接入人工队列。",
        "en": "I’ve noted that you would like to speak with a person. This demo does not create a live support ticket; a production system would send this conversation to the agent queue.",
        "de": "Ich habe vermerkt, dass Sie mit einer Person sprechen möchten. In dieser Demo wird kein echter Supportfall erstellt; ein Produktivsystem würde das Gespräch an das Supportteam weiterleiten.",
    },
    "general": {
        "zh": "我可以协助查询物流、退换货、付款和商品信息。您可以补充订单号或具体问题，我会继续帮您处理。",
        "en": "I can help with delivery, returns, payments, and product details. Add an order number or a little more context and I’ll take it from there.",
        "de": "Ich helfe bei Versand, Rückgabe, Zahlungen und Produktinformationen. Nennen Sie mir Ihre Bestellnummer oder beschreiben Sie Ihr Anliegen kurz genauer.",
    },
}

DEMO_ORDERS = {
    "shipping": {
        "title": "订单摘要", "demo_label": "跨境配送", "reference_label": "订单号",
        "item": "North Ridge 三层冲锋衣", "variant": "杜松绿 · M 码 · 1 件", "number": "NL-482913",
        "amount": "€149.00", "tax_note": "含 VAT", "customer": "Mina Chen", "destination": "Berlin, Germany",
        "carrier": "DHL Express", "tracking": "JD014600006281", "payment": "Visa ···· 0482 · 已付款",
        "shipment_title": "跨境配送轨迹", "delivery_status": "已完成清关 · 法兰克福枢纽", "eta": "预计 12 月 20 日送达",
        "product_type": "jacket", "has_order": True, "has_timeline": True,
        "events": [
            {"title": "订单与付款已确认", "detail": "12 月 15 日 · 柏林时间", "state": "done"},
            {"title": "离开上海出口枢纽", "detail": "12 月 16 日 · 中国标准时间", "state": "done"},
            {"title": "法兰克福清关完成", "detail": "12 月 17 日 · 柏林时间", "state": "current"},
            {"title": "送达柏林地址", "detail": "预计 12 月 20 日", "state": "upcoming"},
        ],
    },
    "returns": {
        "title": "退货订单", "demo_label": "退换与退款", "reference_label": "订单号",
        "item": "Alpine Trek GTX 徒步鞋", "variant": "石墨灰 · EU 39 · 1 双", "number": "NL-481762",
        "amount": "€184.50", "tax_note": "含 VAT", "customer": "Lukas Weber", "destination": "Leipzig, Germany",
        "carrier": "GLS", "tracking": "GLS00DE98264175", "payment": "PayPal · 已付款",
        "shipment_title": "签收与退货资格", "delivery_status": "已送达 · 当前可申请退货", "eta": "签收日期 · 12 月 16 日",
        "product_type": "boots", "has_order": True, "has_timeline": True,
        "events": [
            {"title": "订单已确认", "detail": "12 月 10 日 · 柏林时间", "state": "done"},
            {"title": "从上海发出", "detail": "12 月 11 日 · 中国标准时间", "state": "done"},
            {"title": "送达莱比锡地址", "detail": "12 月 16 日 · GLS", "state": "current"},
            {"title": "30 天退货期限内", "detail": "未使用并保留原包装即可申请", "state": "upcoming"},
        ],
    },
    "payment": {
        "title": "付款订单", "demo_label": "付款核对", "reference_label": "订单号",
        "item": "Meridian 35L 徒步背包", "variant": "苔藓绿 · 35 L · 1 件", "number": "NL-484208",
        "amount": "€129.00", "tax_note": "含 VAT", "customer": "Ava Müller", "destination": "Amsterdam, Netherlands",
        "carrier": "PostNL", "tracking": "3STNDR482150", "payment": "Mastercard ···· 1128 · 授权待确认",
        "shipment_title": "付款与订单状态", "delivery_status": "等待支付结果同步 · 未交运", "eta": "确认付款后生成预计送达时间",
        "product_type": "backpack", "has_order": True, "has_timeline": True,
        "events": [
            {"title": "顾客提交订单", "detail": "12 月 18 日 · 阿姆斯特丹时间", "state": "done"},
            {"title": "银行卡预授权", "detail": "Mastercard ···· 1128", "state": "current"},
            {"title": "等待支付结果同步", "detail": "订单确认后安排跨境发货", "state": "upcoming"},
        ],
    },
    "product": {
        "title": "商品资料", "demo_label": "商品目录", "reference_label": "商品编号",
        "item": "Stormpack 28L 防水背包", "variant": "黑曜灰 · 28 L · 1 件", "number": "SP-2804",
        "amount": "€119.00", "tax_note": "含 VAT", "customer": "", "destination": "", "carrier": "", "tracking": "", "payment": "",
        "shipment_title": "商品规格", "delivery_status": "28 L 容量 · 约 1.1 kg", "eta": "再生防撕裂面料 · 可收纳防雨罩",
        "product_type": "backpack", "has_order": False, "has_timeline": False, "events": [],
    },
}

CUSTOMER_RESPONSE_TRANSLATIONS = {
    "shipping": {
        "fin": "Tilauksen NL-482913 lähetys tullattiin Frankfurtissa 17. joulukuuta ja siirtyy nyt Berliinin jakeluun. Arvioitu toimitus on 20. joulukuuta. Jos seuranta ei päivity 48 tuntiin, asiakastuki voi tarkistaa lähetyksen.",
        "fra": "Le colis NL-482913 a été dédouané à Francfort le 17 décembre et rejoint le réseau de livraison de Berlin. La livraison est prévue le 20 décembre. Sans nouveau scan pendant 48 heures, le service client peut vérifier l'envoi.",
        "ita": "La spedizione NL-482913 ha superato la dogana a Francoforte il 17 dicembre e raggiunge la rete di consegna di Berlino. La consegna è prevista per il 20 dicembre. Se il tracking non si aggiorna per 48 ore, il servizio clienti può verificare la spedizione.",
        "nld": "De zending NL-482913 is op 17 december ingeklaard in Frankfurt en gaat naar het lokale bezorgnetwerk in Berlijn. De bezorging wordt verwacht op 20 december. Als de tracking 48 uur niet verandert, kan de klantenservice de zending controleren.",
        "pol": "Przesyłka NL-482913 przeszła odprawę celną we Frankfurcie 17 grudnia i trafia do sieci dostaw w Berlinie. Doręczenie jest przewidywane na 20 grudnia. Jeśli śledzenie nie zmieni się przez 48 godzin, obsługa klienta może sprawdzić przesyłkę.",
        "por": "A encomenda NL-482913 passou pela alfândega em Frankfurt no dia 17 de dezembro e segue para a rede de entregas de Berlim. A entrega está prevista para 20 de dezembro. Se o rastreamento ficar 48 horas sem atualização, o apoio ao cliente poderá verificar o envio.",
        "rus": "Отправление NL-482913 прошло таможню во Франкфурте 17 декабря и направляется в местную службу доставки Берлина. Доставка ожидается 20 декабря. Если отслеживание не обновится за 48 часов, поддержка сможет проверить отправление.",
        "spa": "El envío NL-482913 pasó la aduana en Frankfurt el 17 de diciembre y continúa hacia la red de reparto de Berlín. La entrega está prevista para el 20 de diciembre. Si el seguimiento no se actualiza durante 48 horas, atención al cliente puede revisar el envío.",
        "swe": "Försändelsen NL-482913 tullklarerades i Frankfurt den 17 december och går vidare till det lokala nätet i Berlin. Leveransen beräknas till den 20 december. Om spårningen inte uppdateras på 48 timmar kan kundtjänst kontrollera försändelsen.",
    },
    "returns": {
        "fin": "Demotilauksen NL-481762 Alpine Trek GTX -vaelluskengät toimitettiin 16. joulukuuta. Palautusta voi pyytää 30 päivän kuluessa, jos kenkiä ei ole käytetty ja alkuperäinen pakkaus on tallella. Demo ei lähetä oikeaa palautuspyyntöä.",
        "fra": "Les chaussures Alpine Trek GTX de la commande NL-481762 ont été livrées le 16 décembre. Le retour est possible sous 30 jours si elles n'ont pas été portées et sont dans leur emballage d'origine. La démo n'envoie aucune demande réelle.",
        "ita": "Le scarpe Alpine Trek GTX dell'ordine NL-481762 sono state consegnate il 16 dicembre. Il reso è possibile entro 30 giorni se non sono state usate e sono nella confezione originale. La demo non invia richieste reali.",
        "nld": "De Alpine Trek GTX-schoenen van bestelling NL-481762 zijn op 16 december bezorgd. Retourneren kan binnen 30 dagen als de schoenen ongedragen zijn en in de originele verpakking zitten. Deze demo verstuurt geen echte aanvraag.",
        "pol": "Buty Alpine Trek GTX z zamówienia NL-481762 dostarczono 16 grudnia. Zwrot jest możliwy w ciągu 30 dni, jeśli buty są nienoszone i w oryginalnym opakowaniu. Demo nie wysyła prawdziwego zgłoszenia.",
        "por": "As botas Alpine Trek GTX do pedido NL-481762 foram entregues em 16 de dezembro. A devolução pode ser pedida em 30 dias se não tiverem sido usadas e estiverem na embalagem original. A demonstração não envia um pedido real.",
        "rus": "Ботинки Alpine Trek GTX из заказа NL-481762 доставлены 16 декабря. Возврат возможен в течение 30 дней, если обувь не использовалась и сохранена оригинальная упаковка. Демоверсия не отправляет реальную заявку.",
        "spa": "Las botas Alpine Trek GTX del pedido NL-481762 se entregaron el 16 de diciembre. Puedes devolverlas en un plazo de 30 días si no se han usado y conservan el embalaje original. La demostración no envía una solicitud real.",
        "swe": "Alpine Trek GTX-kängorna i order NL-481762 levererades den 16 december. Retur kan begäras inom 30 dagar om kängorna är oanvända och ligger i originalförpackningen. Demonstrationen skickar ingen riktig förfrågan.",
    },
    "payment": {
        "fin": "Demotilaus NL-484208 näyttää 129,00 €:n Mastercard-katevarauksen (sis. ALV). Tilauksen tila päivittyy maksun vahvistuttua. Katevaraus veloitetaan tai vapautetaan yleensä 3–5 arkipäivässä.",
        "fra": "La commande NL-484208 affiche une préautorisation Mastercard de 129,00 € TTC. Le statut sera actualisé après confirmation du paiement. Une préautorisation est généralement débitée ou libérée sous 3 à 5 jours ouvrés.",
        "ita": "L'ordine NL-484208 mostra una preautorizzazione Mastercard di 129,00 € IVA inclusa. Lo stato si aggiornerà dopo la conferma del pagamento. La preautorizzazione viene di solito addebitata o rilasciata entro 3–5 giorni lavorativi.",
        "nld": "Bestelling NL-484208 toont een Mastercard-reservering van € 129,00 inclusief btw. De status wordt bijgewerkt zodra de betaling is bevestigd. Een kaartreservering wordt meestal binnen 3–5 werkdagen afgeschreven of vrijgegeven.",
        "pol": "Zamówienie NL-484208 pokazuje autoryzację Mastercard na 129,00 € z VAT. Status zaktualizuje się po potwierdzeniu płatności. Blokada na karcie jest zwykle rozliczana lub zwalniana w ciągu 3–5 dni roboczych.",
        "por": "O pedido NL-484208 apresenta uma autorização Mastercard de 129,00 € com IVA. O estado será atualizado após a confirmação do pagamento. A pré-autorização costuma ser cobrada ou libertada em 3–5 dias úteis.",
        "rus": "В заказе NL-484208 отображается авторизация Mastercard на 129,00 € с учетом НДС. Статус обновится после подтверждения платежа. Блокировка обычно списывается или снимается в течение 3–5 рабочих дней.",
        "spa": "El pedido NL-484208 muestra una autorización Mastercard de 129,00 € con IVA. El estado se actualizará cuando se confirme el pago. La preautorización suele cobrarse o liberarse en un plazo de 3 a 5 días laborables.",
        "swe": "Order NL-484208 visar en Mastercard-reservation på 129,00 € inklusive moms. Statusen uppdateras när betalningen har bekräftats. En kortreservation debiteras eller släpps vanligtvis inom 3–5 arbetsdagar.",
    },
    "product": {
        "fin": "Vedenpitävän Stormpack 28L -repun tilavuus on 28 litraa ja paino noin 1,1 kg. Siinä on kierrätetty ripstop-kangas, pakattava sadesuoja ja 15 tuuman kannettavan tasku. Obsidian-väriä on saatavilla demokatalogissa hintaan 119,00 € (sis. ALV).",
        "fra": "Le sac imperméable Stormpack 28L offre 28 litres et pèse environ 1,1 kg. Il est en tissu ripstop recyclé et comprend une housse de pluie et une poche pour ordinateur de 15 pouces. Le coloris Obsidian est disponible dans le catalogue démo à 119,00 € TTC.",
        "ita": "Lo zaino impermeabile Stormpack 28L offre 28 litri e pesa circa 1,1 kg. È realizzato in ripstop riciclato e include una copertura antipioggia e uno scomparto per laptop da 15 pollici. Il colore Obsidian è disponibile nel catalogo demo a 119,00 € IVA inclusa.",
        "nld": "De waterdichte Stormpack 28L-rugzak heeft een inhoud van 28 liter en weegt ongeveer 1,1 kg. Hij is gemaakt van gerecycled ripstop en heeft een opbergbare regenhoes en een laptopvak voor 15 inch. Obsidian is in de demo-catalogus beschikbaar voor € 119,00 inclusief btw.",
        "pol": "Wodoodporny plecak Stormpack 28L ma pojemność 28 litrów i waży około 1,1 kg. Wykonano go z recyklingowanej tkaniny ripstop, ma pokrowiec przeciwdeszczowy i przegrodę na laptop 15 cali. Kolor Obsidian jest dostępny w katalogu demo za 119,00 € z VAT.",
        "por": "A mochila impermeável Stormpack 28L tem 28 litros e pesa cerca de 1,1 kg. É feita de tecido ripstop reciclado e inclui uma capa de chuva e um compartimento para portátil de 15 polegadas. Obsidian está disponível no catálogo de demonstração por 119,00 € com IVA.",
        "rus": "Водонепроницаемый рюкзак Stormpack 28L вмещает 28 литров и весит около 1,1 кг. Он сделан из переработанной ткани рипстоп, оснащен дождевым чехлом и отделением для ноутбука 15 дюймов. Цвет Obsidian есть в демокаталоге за 119,00 € с учетом НДС.",
        "spa": "La mochila impermeable Stormpack 28L tiene 28 litros y pesa aproximadamente 1,1 kg. Está hecha de tejido ripstop reciclado e incluye una funda para lluvia y un compartimento para portátil de 15 pulgadas. Obsidian está disponible en el catálogo de demostración por 119,00 € con IVA.",
        "swe": "Den vattentäta Stormpack 28L-ryggsäcken rymmer 28 liter och väger cirka 1,1 kg. Den är gjord av återvunnet ripstoptyg och har regnskydd och ett fack för en 15-tums dator. Obsidian finns i demokatalogen för 119,00 € inklusive moms.",
    },
}

INTENT_KEYWORDS = {
    "shipping": (
        "物流", "包裹", "快递", "配送", "送达", "订单到", "发货", "tracking", "delivery",
        "delivered", "shipment", "parcel", "package", "shipping", "sendung", "liefer",
        "paket", "versand", "paketti", "toimitus", "colis", "livraison", "spedizione",
        "pacco", "pakket", "bezorging", "przesyłka", "dostawa", "encomenda", "entrega",
        "посылка", "доставка", "paquete", "leverans",
    ),
    "returns": (
        "退货", "退款", "退换", "退回", "return", "refund", "exchange", "send back",
        "rückgabe", "zurückgeben", "erstattung", "umtausch", "palaut", "retour", "rendu",
        "reso", "restitu", "retourneren", "zwrot", "devolver", "возврат", "devolver", "retur",
    ),
    "payment": (
        "付款", "支付", "扣款", "信用卡", "支付失败", "payment", "charged", "charge",
        "billing", "card", "zahlung", "bezahlt", "belastung", "rechnung", "maksu", "paiement",
        "pagamento", "betaling", "płatność", "оплата", "pago", "betalning",
    ),
    "product": (
        "材质", "尺寸", "尺码", "库存", "商品", "product", "size", "material", "stock",
        "available", "produkt", "größe", "material", "verfügbarkeit", "bestand", "tuote", "koko",
        "produit", "taille", "matériau", "taglia", "materiale", "maat", "rozmiar", "produkt",
        "tamanho", "размер", "материал", "tamaño", "capacidad", "storlek", "stormpack",
        "capacity", "capacité", "capacità", "inhoud", "pojemność", "capacidade", "объем", "volym",
    ),
    "human": (
        "人工", "客服人员", "真人", "转接", "agent", "human", "person", "support agent",
        "mitarbeiter", "mensch", "persönlich sprechen", "asiakaspalvelu", "conseiller", "operatore",
        "medewerker", "konsultant", "atendente", "оператор", "agente", "kundtjänst",
    ),
}

UI_COPY = {
    "zh": {"source_value": "\u672c\u5730\u6f14\u793a\u77e5\u8bc6\u5e93"},
    "en": {"source_value": "Local demo knowledge base"},
    "de": {"source_value": "Lokale Demo-Wissensbasis"},
}


def detect_intent(text: str) -> str:
    normalized = text.casefold()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(keyword.casefold() in normalized for keyword in keywords):
            return intent
    return "general"


class FunAsrNanoSpeechRecognizer:
    """Lazily load the supplied FunASR Nano checkpoint for local transcription."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._asr_model = None
        self._load_error: str | None = None

    def load(self) -> None:
        if self._asr_model is not None:
            return
        if self._load_error:
            raise RuntimeError(self._load_error)

        with self._lock:
            if self._asr_model is not None:
                return
            try:
                import torch

                if not (ASR_MODEL_DIR / "config.yaml").is_file():
                    raise FileNotFoundError(f"Fine-tuned model config not found: {ASR_MODEL_DIR / 'config.yaml'}")
                if not (ASR_MODEL_DIR / "model.pt").is_file():
                    raise FileNotFoundError(f"Fine-tuned model weights not found: {ASR_MODEL_DIR / 'model.pt'}")
                for required_file in ("config.json", "tokenizer.json", "tokenizer_config.json"):
                    if not (QWEN_TOKENIZER_DIR / required_file).is_file():
                        raise FileNotFoundError(
                            f"Qwen tokenizer asset is missing: {QWEN_TOKENIZER_DIR / required_file}"
                        )

                source_path = str(FUNASR_SOURCE_DIR.resolve())
                if source_path in sys.path:
                    sys.path.remove(source_path)
                sys.path.insert(0, source_path)
                from funasr import AutoModel

                device = "cuda:0" if torch.cuda.is_available() else "cpu"
                asr_model = AutoModel(
                    model=str(ASR_MODEL_DIR),
                    device=device,
                    trust_remote_code=False,
                    disable_update=True,
                    disable_pbar=True,
                    ncpu=4,
                    llm_conf={"init_param_path": str(QWEN_TOKENIZER_DIR)},
                    tokenizer_conf={"init_param_path": str(QWEN_TOKENIZER_DIR)},
                    ctc_decoder=None,
                    ctc_weight=0.0,
                )
                self._asr_model = asr_model
                print(f"Fine-tuned FunASR Nano loaded on {device} from {ASR_MODEL_DIR}.")
            except Exception as error:
                self._load_error = str(error)
                raise RuntimeError(
                    "The fine-tuned FunASR model could not be loaded. "
                    "Check the model checkpoint, Qwen tokenizer assets, and local FunASR source. "
                    f"Details: {error}"
                ) from error

    def transcribe(self, audio_path: Path, language_code: str) -> tuple[str, str, None]:
        self.load()

        waveform, sample_rate = sf.read(str(audio_path), dtype="float32", always_2d=False)
        waveform = np.asarray(waveform, dtype=np.float32)
        if waveform.ndim == 2:
            waveform = waveform.mean(axis=1)
        if waveform.ndim != 1 or waveform.size == 0:
            raise ValueError("The recorded audio is empty. Please record a short phrase and retry.")
        if sample_rate != 16_000:
            raise ValueError("The browser recording has an unsupported sample rate. Please record it again.")
        if waveform.size > MAX_AUDIO_SECONDS * 16_000:
            raise ValueError(f"Keep recordings to {MAX_AUDIO_SECONDS} seconds or less.")
        if language_code not in ASR_LANGUAGE_PROMPTS:
            raise ValueError("Choose a supported customer language before recording.")

        with self._lock:
            generated = self._asr_model.generate(
                input=[str(audio_path)],
                batch_size=1,
                language=ASR_LANGUAGE_PROMPTS[language_code],
                itn=False,
            )
        transcript = generated[0].get("text", "").strip() if generated else ""

        if not transcript:
            raise ValueError("No speech was recognized. Please speak clearly and retry.")
        return transcript, language_code, None


asr_recognizer = FunAsrNanoSpeechRecognizer()


class CustomerServiceRequestHandler(BaseHTTPRequestHandler):
    server_version = "NordlineDemo/1.0"
    session_contexts: dict[str, dict[str, str]] = {}
    session_contexts_lock = threading.Lock()

    def log_message(self, format_string: str, *args: Any) -> None:
        print(f"[{self.log_date_time_string()}] {format_string % args}")

    def send_json(self, status: HTTPStatus, payload: dict[str, Any]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        route = urlparse(self.path).path
        if route == "/favicon.ico":
            self.send_response(HTTPStatus.NO_CONTENT)
            self.end_headers()
            return
        if route == "/api/health":
            self.send_json(
                HTTPStatus.OK,
                {
                    "status": "ready",
                    "speech_input_mode": "finetuned-funasr-nano",
                    "speech_models_loaded": asr_recognizer._asr_model is not None,
                },
            )
            return
        if route == "/api/order":
            intent = parse_qs(urlparse(self.path).query).get("intent", ["shipping"])[0]
            order = DEMO_ORDERS.get(intent, DEMO_ORDERS["shipping"])
            self.send_json(HTTPStatus.OK, {"order": order})
            return

        assets = {
            "/": ("index.html", "text/html; charset=utf-8"),
            "/styles.css": ("styles.css", "text/css; charset=utf-8"),
            "/app.js": ("app.js", "text/javascript; charset=utf-8"),
        }
        asset = assets.get(route)
        if asset is None:
            self.send_error(HTTPStatus.NOT_FOUND, "Page not found")
            return
        file_path = FRONTEND_DIR / asset[0]
        if not file_path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "The demo page asset is missing")
            return

        body = file_path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", asset[1])
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        route = urlparse(self.path).path
        if route not in {"/api/chat", "/api/transcribe"}:
            self.send_error(HTTPStatus.NOT_FOUND, "Endpoint not found")
            return

        content_length = int(self.headers.get("Content-Length", "0"))
        if content_length <= 0 or content_length > MAX_REQUEST_BYTES:
            self.send_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": "Request is empty or too large."})
            return

        try:
            request_body = json.loads(self.rfile.read(content_length).decode("utf-8"))
            if not isinstance(request_body, dict):
                raise ValueError("The request body must be a JSON object.")
            if route == "/api/transcribe":
                self.handle_transcription(request_body)
            else:
                self.handle_chat(request_body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": "The message request could not be read."})
        except ValueError as error:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": str(error)})
        except RuntimeError as error:
            self.send_json(HTTPStatus.SERVICE_UNAVAILABLE, {"error": str(error)})
        except OSError as error:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": f"Could not read the audio recording: {error}"})
        except (ConnectionError, BrokenPipeError):
            print("The browser closed this conversation request.")

    def handle_transcription(self, request_body: dict[str, Any]) -> None:
        audio_payload = request_body.get("audio_base64")
        if not isinstance(audio_payload, str) or not audio_payload:
            raise ValueError("No audio recording was received. Please record a short phrase and retry.")
        try:
            audio_bytes = base64.b64decode(audio_payload, validate=True)
        except (binascii.Error, ValueError) as error:
            raise ValueError("The audio recording could not be read. Please record it again.") from error
        if not audio_bytes:
            raise ValueError("The audio recording is empty. Please record a short phrase and retry.")
        if len(audio_bytes) > MAX_AUDIO_BYTES:
            raise ValueError("Keep audio recordings under 16 MB and try again.")

        mime_type = str(request_body.get("mime_type", "audio/webm")).split(";", 1)[0].lower()
        if mime_type not in {"audio/wav", "audio/x-wav"}:
            raise ValueError("The browser could not convert the recording to WAV. Please retry with Chrome or Edge.")
        file_suffix = ".wav"
        temporary_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(suffix=file_suffix, delete=False) as audio_file:
                audio_file.write(audio_bytes)
                temporary_path = Path(audio_file.name)
            language_code = str(request_body.get("language", "cmn"))
            transcript, language_code, confidence = asr_recognizer.transcribe(
                temporary_path,
                language_code,
            )
        finally:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)

        self.send_json(
            HTTPStatus.OK,
            {
                "transcript": transcript,
                "detected_language": language_code,
                "language_name": LANGUAGE_NAMES[language_code]["zh"],
                "confidence": confidence,
            },
        )

    def handle_chat(self, request_body: dict[str, Any]) -> None:
        locale = request_body.get("locale", "zh")
        if locale not in SUPPORTED_LOCALES:
            raise ValueError("Choose Chinese, English, or German for the demo reply language.")

        text = str(request_body.get("text", "")).strip()
        session_id = str(request_body.get("session_id", ""))
        if not session_id or len(session_id) > 100:
            raise ValueError("The conversation session is missing. Start a new conversation and retry.")
        if request_body.get("audio_base64"):
            raise ValueError("Transcribe the recording before sending the message.")

        if not text:
            raise ValueError("Type a customer question or use the microphone demo.")

        customer_language = request_body.get("customer_language", "cmn")
        if customer_language not in LANGUAGE_NAMES:
            raise ValueError("Choose one of the 12 supported customer languages.")
        input_kind = "audio" if request_body.get("input_kind") == "audio" else "text"
        detected_language = request_body.get("recognized_language", customer_language)
        if detected_language not in LANGUAGE_NAMES:
            detected_language = customer_language
        demo_intent = request_body.get("demo_intent")
        valid_intents = {"shipping", "returns", "payment", "product", "human", "general"}
        intent = demo_intent if demo_intent in valid_intents else detect_intent(text)
        follow_up_markers = (
            "那個訂單", "那个订单", "那怎么", "還有嗎", "还有吗", "再說", "再说", "它呢",
            "that order", "what about", "and then", "and that", "tell me more", "how about that",
            "check it", "diese bestellung", "und dann", "und die bestellung", "was ist damit", "mehr dazu",
        )
        with self.session_contexts_lock:
            context = self.session_contexts.setdefault(session_id, {})
            if intent == "general" and context.get("last_intent") and any(
                marker in text.casefold() for marker in follow_up_markers
            ):
                intent = context["last_intent"]
            context["last_intent"] = intent
        language_locale = {"cmn": "zh", "eng": "en", "deu": "de"}.get(customer_language, "en")
        response = CUSTOMER_RESPONSE_TRANSLATIONS.get(intent, {}).get(customer_language)
        if response is None:
            response = RESPONSES[intent].get(language_locale, RESPONSES[intent]["en"])
        order = DEMO_ORDERS.get(intent, DEMO_ORDERS["shipping"])

        turn = {
            "id": str(uuid.uuid4()),
            "input_kind": input_kind,
            "detected_language": detected_language,
            "detected_language_name": LANGUAGE_NAMES[detected_language][locale],
            "confidence": request_body.get("language_confidence") if input_kind == "audio" else None,
            "intent": intent,
            "intent_label": INTENT_LABELS[locale][intent],
            "response": response,
            "source": UI_COPY[locale]["source_value"],
            "order_number": order["number"],
            "order": order,
            "created_at": self.log_date_time_string(),
        }
        self.send_json(HTTPStatus.OK, {"turn": turn})


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", PORT), CustomerServiceRequestHandler)
    server.daemon_threads = True
    print(f"NORDLINE customer-service demo is ready at http://127.0.0.1:{PORT}")
    print("Speech input uses the fine-tuned FunASR Nano model, loaded on the first microphone request.")
    threading.Timer(1.0, webbrowser.open, args=(f"http://127.0.0.1:{PORT}",)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopping the local demo service.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
