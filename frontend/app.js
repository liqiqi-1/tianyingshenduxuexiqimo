const UI = {
  zh: {
    brand: "NORDLINE 客服台", subtitle: "跨境户外用品 · 支持演示", workspace: "演示商店", workspace_state: "本地演示环境",
    new_chat: "新建会话", history: "最近会话", title: "多语言会话", subtitle_main: "语音识别、意图判断与知识答复", session_label: "演示会话",
    language_label: "客户语种", interface_language: "工作台", welcome: "下午好。今天有什么可以帮您？", welcome_detail: "输入顾客的问题，或点击麦克风录音并识别语音。示例问题可直接点选。",
    nav_label: "会话导航", brand_home: "NORDLINE 客服台首页",
    suggestions: "常见问题", composer_placeholder: "写下您的问题…", voice_demo: "语音输入", send: "发送", cancel: "取消处理",
    busy: "正在整理问题并匹配商品与订单资料…", busy_reply: "正在生成回复…", assistant: "NORDLINE 助手", you: "您", right_title: "客户与订单", right_hint: "识别、知识库和订单信息会显示在这里",
    detected_language: "识别语种", intent: "问题类型", source: "答复来源", source_value: "本地演示知识库", reference: "参考内容", ref_shipping: "示例订单 · NL-240518",
    customer: "顾客", ship_to: "配送至", carrier: "承运商", tracking: "运单号", payment: "付款方式", shipment_title: "跨境配送轨迹", order_loading: "正在载入演示订单…", order_error: "订单样例暂不可用", order_title: "订单摘要", order_demo: "演示订单",
    error_title: "这条消息没有处理完成", retry: "重试", network_error: "无法连接本地演示服务。请确认服务窗口仍在运行，然后重试。", request_timeout: "服务响应超时。请检查服务是否仍在运行，然后重试。",
    history_empty: "还没有其他会话", clear: "清空记录", date_today: "今天", copy: "复制回复", copied: "已复制",
    demo_data: "演示资料", demo_attachment_note: "仅记录文件名，本地演示不上传文件内容", audio_attachment_note: "语音已转写", attachment_label: "附件", attachment_remove: "移除附件", attachment_too_large: "附件超过 512 KB，演示会话只接受小型文件", attachment_added: "已添加附件",
    assigned_to: "已分配给", assignment_cleared: "已取消分配", unassigned_demo: "未分配 · 本地演示", service_connecting: "正在连接", service_online: "演示服务在线", service_offline: "服务离线",
    transcribed: "语音转写", text_source: "文字输入", status_ready: "可接收消息", status_processing: "正在处理", status_failed: "处理失败",
    speech_requesting: "正在请求麦克风…", speech_recording: "正在录音，点击麦克风结束…", speech_transcribing: "正在识别语音…", speech_model_loading: "首次使用，正在加载微调模型并识别…", speech_complete: "识别完成",
    speech_empty: "没有录到声音，请再试一次。", speech_large: "录音文件超过 16 MB，请缩短录音后重试。", speech_too_long: "语音附件不能超过 25 秒，请剪短后重试。", speech_decode_failed: "无法读取此音频格式，请尝试 WAV、MP3、M4A、OGG 或 WebM 文件。",
    speech_unsupported: "此浏览器不支持网页录音，请使用较新的 Chrome 或 Edge。", speech_failed: "语音识别失败，请重试。",
    speech_permission_error: "无法访问麦克风。请在浏览器中允许此页面使用麦克风后重试。",
    speech_permission_timeout: "麦克风权限请求超时。请检查浏览器的麦克风权限后重试。",
    unknown_language: "未能识别", no_content: "请输入问题，或点击麦克风开始录音。",
    server_unavailable: "模型尚未就绪。请检查本地模型文件后重启演示服务。", today: "今天", yesterday: "昨天", just_now: "刚刚",
    clear_session: "清空当前会话", clear_history: "清空记录", profile_workspace: "演示工作区",
    cancelled: "请求已中断，可以重试。",
    category: { shipping: "订单与物流", returns: "退换与退款", payment: "付款问题", product: "商品咨询", human: "人工服务", general: "其他咨询" },
    examples: ["我的包裹到哪里了？", "这件商品可以退货吗？", "付款成功了，但订单还没更新。"],
  },
  en: {
    brand: "NORDLINE Support", subtitle: "Outdoor goods · service demo", workspace: "Demo shop", workspace_state: "Local demo environment",
    new_chat: "New conversation", history: "Recent conversations", title: "Multilingual support", subtitle_main: "Speech recognition, intent routing, and a knowledge-based reply", session_label: "Demo conversation",
    language_label: "Customer language", interface_language: "Workspace", welcome: "Good afternoon. How can I help today?", welcome_detail: "Type a customer question or record speech with the microphone.",
    nav_label: "Conversation navigation", brand_home: "NORDLINE Support home",
    suggestions: "Common questions", composer_placeholder: "Write your question…", voice_demo: "Voice input", send: "Send", cancel: "Cancel request",
    busy: "Matching the question with product and order details…", busy_reply: "Generating a reply…", assistant: "NORDLINE assistant", you: "You", right_title: "Customer context", right_hint: "Recognition, knowledge, and order details appear here",
    detected_language: "Detected language", intent: "Intent", source: "Reply source", source_value: "Local demo knowledge base", reference: "References", ref_shipping: "Sample order · NL-240518",
    customer: "Customer", ship_to: "Ship to", carrier: "Carrier", tracking: "Tracking", payment: "Payment", shipment_title: "Cross-border route", order_loading: "Loading demo order…", order_error: "Sample order is unavailable", order_title: "Order summary", order_demo: "Demo order",
    error_title: "This message was not completed", retry: "Retry", network_error: "The local demo service could not be reached. Check that its window is still running, then retry.", request_timeout: "The service took too long to respond. Check that it is still running, then retry.",
    history_empty: "No other conversations yet", clear: "Clear history", date_today: "Today", copy: "Copy reply", copied: "Copied",
    demo_data: "Demo data", demo_attachment_note: "Filename only. This local demo does not upload file contents.", audio_attachment_note: "Audio transcribed", attachment_label: "Attachment", attachment_remove: "Remove", attachment_too_large: "The attachment is over 512 KB. This demo accepts small files only.", attachment_added: "Attachment added",
    assigned_to: "Assigned to", assignment_cleared: "Assignment cleared", unassigned_demo: "Unassigned · local demo", service_connecting: "Connecting", service_online: "Demo service online", service_offline: "Service offline",
    transcribed: "Voice transcript", text_source: "Typed message", status_ready: "Ready for a message", status_processing: "Processing", status_failed: "Could not process",
    speech_requesting: "Requesting microphone access…", speech_recording: "Recording. Click the microphone to finish…", speech_transcribing: "Transcribing speech…", speech_model_loading: "Loading the fine-tuned model for its first use…", speech_complete: "Transcription complete",
    speech_empty: "No audio was recorded. Please try again.", speech_large: "The recording exceeds 16 MB. Use a shorter recording and retry.", speech_too_long: "Audio attachments must be 25 seconds or shorter. Trim the file and retry.", speech_decode_failed: "This audio format could not be read. Try a WAV, MP3, M4A, OGG, or WebM file.",
    speech_unsupported: "This browser does not support web recording. Try a recent version of Chrome or Edge.", speech_failed: "Speech recognition failed. Please retry.",
    speech_permission_error: "Microphone access is unavailable. Allow microphone access for this page in your browser, then retry.",
    speech_permission_timeout: "The microphone permission request timed out. Check the browser microphone permission and retry.",
    unknown_language: "Not detected", no_content: "Write a question or record a voice message.",
    server_unavailable: "The model is not ready. Check the local model files and restart the demo service.", today: "Today", yesterday: "Yesterday", just_now: "Just now",
    clear_session: "Clear current conversation", clear_history: "Clear history", profile_workspace: "Demo workspace",
    cancelled: "Request stopped. You can retry it.",
    category: { shipping: "Orders & delivery", returns: "Returns & refunds", payment: "Payment", product: "Product question", human: "Human support", general: "General question" },
    examples: ["Could you check my delivery?", "Can I return an unused item?", "My payment went through, but the order has not updated."],
  },
  de: {
    brand: "NORDLINE Kundenservice", subtitle: "Outdoor-Artikel · Service-Demo", workspace: "Demoladen", workspace_state: "Lokale Demo-Umgebung",
    new_chat: "Neues Gespräch", history: "Letzte Gespräche", title: "Mehrsprachiger Service", subtitle_main: "Spracherkennung, Anliegen und Antwort aus der Wissensbasis", session_label: "Demogespräch",
    language_label: "Kundensprache", interface_language: "Arbeitsbereich", welcome: "Guten Tag. Wie kann ich Ihnen helfen?", welcome_detail: "Geben Sie eine Kundenfrage ein oder nehmen Sie Sprache mit dem Mikrofon auf.",
    nav_label: "Gesprächsnavigation", brand_home: "Startseite NORDLINE Kundenservice",
    suggestions: "Häufige Fragen", composer_placeholder: "Ihre Frage…", voice_demo: "Spracheingabe", send: "Senden", cancel: "Abbrechen",
    busy: "Produkt- und Bestelldaten werden abgeglichen…", busy_reply: "Antwort wird erstellt…", assistant: "NORDLINE Assistent", you: "Sie", right_title: "Kundenkontext", right_hint: "Erkennung, Wissen und Bestelldetails erscheinen hier",
    detected_language: "Erkannte Sprache", intent: "Anliegen", source: "Antwortquelle", source_value: "Lokale Demo-Wissensbasis", reference: "Quellen", ref_shipping: "Musterbestellung · NL-240518",
    customer: "Kunde", ship_to: "Lieferung nach", carrier: "Versanddienst", tracking: "Sendungsnummer", payment: "Zahlung", shipment_title: "Grenzüberschreitender Versand", order_loading: "Demobestellung wird geladen…", order_error: "Demobestellung ist nicht verfügbar", order_title: "Bestellübersicht", order_demo: "Demobestellung",
    ref_returns: "Rückgabe · Demoregel", ref_payment: "Zahlung · häufige Schritte", demo_note: "Demodaten", demo_detail: "Bestelldaten und Regeln sind lokale Beispiele. Es wird keine echte Bestellung oder Anfrage angelegt.",
    error_title: "Diese Nachricht wurde nicht verarbeitet", retry: "Erneut versuchen", network_error: "Der lokale Dienst ist nicht erreichbar. Prüfen Sie, ob das Dienstfenster noch läuft, und versuchen Sie es erneut.", request_timeout: "Der Dienst hat zu lange gebraucht. Prüfen Sie, ob er noch läuft, und versuchen Sie es erneut.",
    history_empty: "Noch keine weiteren Gespräche", clear: "Verlauf löschen", date_today: "Heute", copy: "Antwort kopieren", copied: "Kopiert",
    demo_data: "Demodaten", demo_attachment_note: "Nur der Dateiname wird vermerkt. Diese lokale Demo lädt keine Dateiinhalte hoch.", audio_attachment_note: "Audio transkribiert", attachment_label: "Anhang", attachment_remove: "Entfernen", attachment_too_large: "Der Anhang ist größer als 512 KB. Diese Demo akzeptiert nur kleine Dateien.", attachment_added: "Anhang hinzugefügt",
    assigned_to: "Zugewiesen an", assignment_cleared: "Zuweisung entfernt", unassigned_demo: "Nicht zugewiesen · lokale Demo", service_connecting: "Verbindung wird hergestellt", service_online: "Demodienst online", service_offline: "Dienst offline",
    transcribed: "Sprachtranskript", text_source: "Textnachricht", status_ready: "Bereit für eine Nachricht", status_processing: "Wird verarbeitet", status_failed: "Verarbeitung fehlgeschlagen",
    speech_requesting: "Mikrofonzugriff wird angefragt…", speech_recording: "Aufnahme läuft. Zum Beenden auf das Mikrofon klicken…", speech_transcribing: "Sprache wird erkannt…", speech_model_loading: "Das feinabgestimmte Modell wird zum ersten Mal geladen…", speech_complete: "Transkription abgeschlossen",
    speech_empty: "Es wurde kein Ton aufgenommen. Bitte versuchen Sie es erneut.", speech_large: "Die Aufnahme ist größer als 16 MB. Kürzen Sie sie und versuchen Sie es erneut.", speech_too_long: "Audioanhänge dürfen höchstens 25 Sekunden lang sein. Kürzen Sie die Datei und versuchen Sie es erneut.", speech_decode_failed: "Dieses Audioformat kann nicht gelesen werden. Versuchen Sie es mit WAV, MP3, M4A, OGG oder WebM.",
    speech_unsupported: "Dieser Browser unterstützt keine Webaufnahmen. Verwenden Sie eine aktuelle Version von Chrome oder Edge.", speech_failed: "Die Spracherkennung ist fehlgeschlagen. Bitte versuchen Sie es erneut.",
    speech_permission_error: "Kein Mikrofonzugriff. Erlauben Sie den Mikrofonzugriff für diese Seite im Browser und versuchen Sie es erneut.",
    speech_permission_timeout: "Die Mikrofonberechtigung hat zu lange gedauert. Prüfen Sie die Browserberechtigung und versuchen Sie es erneut.",
    unknown_language: "Nicht erkannt", no_content: "Schreiben Sie eine Frage oder nehmen Sie eine Sprachnachricht auf.",
    server_unavailable: "Das Modell ist nicht bereit. Prüfen Sie die lokalen Modelldateien und starten Sie den Dienst neu.", today: "Heute", yesterday: "Gestern", just_now: "Gerade eben",
    clear_session: "Aktuelles Gespräch leeren", clear_history: "Verlauf löschen", profile_workspace: "Demo-Arbeitsbereich",
    cancelled: "Anfrage angehalten. Sie können sie erneut versuchen.",
    category: { shipping: "Bestellung & Versand", returns: "Rückgabe & Erstattung", payment: "Zahlung", product: "Produktfrage", human: "Persönlicher Service", general: "Allgemeine Frage" },
    examples: ["Wo ist meine Sendung gerade?", "Kann ich einen unbenutzten Artikel zurückgeben?", "Die Zahlung ist erfolgt, aber die Bestellung wurde nicht aktualisiert."],
  },
};

const LANGUAGE_NAMES = {
  cmn: { zh: "中文", en: "Mandarin Chinese", de: "Mandarin-Chinesisch" },
  deu: { zh: "德语", en: "German", de: "Deutsch" },
  eng: { zh: "英语", en: "English", de: "Englisch" },
  fin: { zh: "芬兰语", en: "Finnish", de: "Finnisch" },
  fra: { zh: "法语", en: "French", de: "Französisch" },
  ita: { zh: "意大利语", en: "Italian", de: "Italienisch" },
  nld: { zh: "荷兰语", en: "Dutch", de: "Niederländisch" },
  pol: { zh: "波兰语", en: "Polish", de: "Polnisch" },
  por: { zh: "葡萄牙语", en: "Portuguese", de: "Portugiesisch" },
  rus: { zh: "俄语", en: "Russian", de: "Russisch" },
  spa: { zh: "西班牙语", en: "Spanish", de: "Spanisch" },
  swe: { zh: "瑞典语", en: "Swedish", de: "Schwedisch" },
};

const DEMO_PROMPTS = {
  cmn: [
    { intent: "shipping", text: "我的包裹到哪里了？" },
    { intent: "returns", text: "这双登山鞋可以退货吗？" },
    { intent: "payment", text: "我的背包付款成功了吗？" },
    { intent: "product", text: "Stormpack 防水背包的容量是多少？" },
  ],
  deu: [
    { intent: "shipping", text: "Wo ist meine Sendung gerade?" },
    { intent: "returns", text: "Kann ich diese Wanderschuhe zurückgeben?" },
    { intent: "payment", text: "Ist die Zahlung für meinen Rucksack eingegangen?" },
    { intent: "product", text: "Wie viel passt in den Stormpack-Rucksack?" },
  ],
  eng: [
    { intent: "shipping", text: "Could you check my delivery?" },
    { intent: "returns", text: "Can I return these hiking shoes?" },
    { intent: "payment", text: "Did my backpack payment go through?" },
    { intent: "product", text: "What is the capacity of the Stormpack backpack?" },
  ],
  fin: [
    { intent: "shipping", text: "Missä pakettini on tällä hetkellä?" },
    { intent: "returns", text: "Voinko palauttaa nämä vaelluskengät?" },
    { intent: "payment", text: "Menikö reppuni maksu läpi?" },
    { intent: "product", text: "Mikä on Stormpack-repun tilavuus?" },
  ],
  fra: [
    { intent: "shipping", text: "Où en est la livraison de mon colis ?" },
    { intent: "returns", text: "Puis-je retourner ces chaussures de randonnée ?" },
    { intent: "payment", text: "Le paiement de mon sac à dos a-t-il été accepté ?" },
    { intent: "product", text: "Quelle est la capacité du sac à dos Stormpack ?" },
  ],
  ita: [
    { intent: "shipping", text: "Dov'è il mio pacco in questo momento?" },
    { intent: "returns", text: "Posso restituire queste scarpe da trekking?" },
    { intent: "payment", text: "Il pagamento dello zaino è andato a buon fine?" },
    { intent: "product", text: "Qual è la capacità dello zaino Stormpack?" },
  ],
  nld: [
    { intent: "shipping", text: "Waar is mijn pakket op dit moment?" },
    { intent: "returns", text: "Kan ik deze wandelschoenen retourneren?" },
    { intent: "payment", text: "Is de betaling voor mijn rugzak gelukt?" },
    { intent: "product", text: "Wat is de inhoud van de Stormpack-rugzak?" },
  ],
  pol: [
    { intent: "shipping", text: "Gdzie jest teraz moja przesyłka?" },
    { intent: "returns", text: "Czy mogę zwrócić te buty trekkingowe?" },
    { intent: "payment", text: "Czy płatność za mój plecak została zrealizowana?" },
    { intent: "product", text: "Jaka jest pojemność plecaka Stormpack?" },
  ],
  por: [
    { intent: "shipping", text: "Onde está a minha encomenda neste momento?" },
    { intent: "returns", text: "Posso devolver estas botas de caminhada?" },
    { intent: "payment", text: "O pagamento da minha mochila foi aprovado?" },
    { intent: "product", text: "Qual é a capacidade da mochila Stormpack?" },
  ],
  rus: [
    { intent: "shipping", text: "Где сейчас находится моя посылка?" },
    { intent: "returns", text: "Можно ли вернуть эти походные ботинки?" },
    { intent: "payment", text: "Прошла ли оплата моего рюкзака?" },
    { intent: "product", text: "Какой объем у рюкзака Stormpack?" },
  ],
  spa: [
    { intent: "shipping", text: "¿Dónde está mi paquete ahora?" },
    { intent: "returns", text: "¿Puedo devolver estas botas de senderismo?" },
    { intent: "payment", text: "¿Se ha procesado el pago de mi mochila?" },
    { intent: "product", text: "¿Qué capacidad tiene la mochila Stormpack?" },
  ],
  swe: [
    { intent: "shipping", text: "Var befinner sig mitt paket just nu?" },
    { intent: "returns", text: "Kan jag returnera de här vandringskängorna?" },
    { intent: "payment", text: "Gick betalningen för min ryggsäck igenom?" },
    { intent: "product", text: "Hur stor volym har Stormpack-ryggsäcken?" },
  ],
};

const PRODUCT_ICONS = {
  jacket: '<path d="m24 11-12 7-7 19 10 4 4-9v35h34V32l4 9 10-4-7-19-12-7-7 7h-10z" fill="#506f5a" stroke="#375443" stroke-width="1.2" stroke-linejoin="round"/><path d="m24 11 12 7 12-7M36 18v49M20 32v35m32-35v35M30 11c0 4 2.7 7 6 7s6-3 6-7" stroke="#d7e3d7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
  boots: '<path d="M21 11h13v26l11 9 15 3 4 6v8H10v-8l5-7 6-8z" fill="#795d40" stroke="#5c472f" stroke-width="1.4" stroke-linejoin="round"/><path d="M22 17h11m-11 5h11m-11 5h11m-10 8h10M15 58h45" stroke="#ead8bc" stroke-width="1.5" stroke-linecap="round"/>',
  backpack: '<path d="M25 17c0-7 4-11 11-11s11 4 11 11v5l8 7v36H17V29l8-7z" fill="#6b6751" stroke="#4e4c3b" stroke-width="1.4" stroke-linejoin="round"/><path d="M25 22v-5m22 5v-5M17 34h38M26 38h20v17H26zM24 29v-6m24 6v-6" stroke="#e3dfc8" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M22 44h4m20 0h4" stroke="#e3dfc8" stroke-width="1.4" stroke-linecap="round"/>',
};

const STORAGE_KEY = "nordline-support-demo-v1";
const SESSION_KEY = "nordline-support-active-v1";
const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => [...document.querySelectorAll(selector)];

const state = {
  locale: "zh",
  customerLanguage: localStorage.getItem("nordline-support-customer-language-v1") || "cmn",
  sessions: [],
  activeSessionId: null,
  demoOrder: null,
  orderRequestId: 0,
  attachment: null,
  lastOrderIntent: "shipping",
  requestController: null,
  pendingMessage: null,
  pendingDemoIntent: null,
  pendingInputKind: "text",
  pendingDetectedLanguage: null,
  pendingLanguageConfidence: null,
  toastTimer: null,
  speechTimer: null,
  speechController: null,
  speechState: "idle",
  speechModelLoaded: false,
  speechRequestId: 0,
  mediaRecorder: null,
  microphoneStream: null,
  recordingChunks: [],
};

function copy() { return UI[state.locale] || UI.zh; }

async function requestJson(url, options = {}, timeoutMs = 15000) {
  const controller = new AbortController();
  let timedOut = false;
  const timer = window.setTimeout(() => {
    timedOut = true;
    controller.abort();
  }, timeoutMs);
  const sourceSignal = options.signal;
  const abortFromSource = () => controller.abort();
  if (sourceSignal) {
    if (sourceSignal.aborted) controller.abort();
    else sourceSignal.addEventListener("abort", abortFromSource, { once: true });
  }
  try {
    const response = await fetch(url, { ...options, signal: controller.signal });
    const raw = await response.text();
    let payload = {};
    if (raw) {
      try {
        payload = JSON.parse(raw);
      } catch {
        throw new Error(copy().network_error);
      }
    }
    return { response, payload };
  } catch (error) {
    if (timedOut) {
      const timeoutError = new Error(copy().request_timeout);
      timeoutError.code = "timeout";
      throw timeoutError;
    }
    throw error;
  } finally {
    window.clearTimeout(timer);
    sourceSignal?.removeEventListener("abort", abortFromSource);
  }
}

function userFacingError(error, fallback = copy().network_error) {
  if (error?.code === "timeout") return copy().request_timeout;
  if (error?.name === "AbortError") return copy().cancelled;
  if (error?.name === "TypeError" || error?.message?.includes("Failed to fetch") || error?.message?.includes("NetworkError")) {
    return fallback;
  }
  return error?.message || fallback;
}

function escapeHTML(value) {
  return String(value).replace(/[&<>"']/g, (character) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[character]);
}

function loadSessions() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
    state.sessions = Array.isArray(saved) ? saved.slice(0, 8) : [];
  } catch {
    state.sessions = [];
  }
  const activeId = localStorage.getItem(SESSION_KEY);
  state.activeSessionId = state.sessions.some((session) => session.id === activeId) ? activeId : null;
  if (!state.activeSessionId) newSession(false);
}

function persistSessions() {
  state.sessions = state.sessions.slice(0, 8);
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state.sessions));
  if (state.activeSessionId) localStorage.setItem(SESSION_KEY, state.activeSessionId);
  renderHistory();
}

function makeSession() {
  const now = new Date();
  return {
    id: crypto.randomUUID(),
    title: UI[state.locale].new_chat,
    createdAt: now.toISOString(),
    updatedAt: now.toISOString(),
    messages: [],
  };
}

function getActiveSession() {
  return state.sessions.find((session) => session.id === state.activeSessionId);
}

function newSession(save = true) {
  const session = makeSession();
  state.sessions.unshift(session);
  state.activeSessionId = session.id;
  state.pendingDemoIntent = null;
  state.pendingInputKind = "text";
  state.attachment = null;
  renderAttachmentDraft();
  state.pendingDetectedLanguage = null;
  state.pendingLanguageConfidence = null;
  clearSpeechInputState();
  hideError();
  resetDetails();
  if (save) persistSessions();
  renderConversation();
  loadDemoOrder("shipping");
}

function setLocale(locale) {
  if (!UI[locale]) return;
  state.locale = locale;
  document.documentElement.lang = locale === "zh" ? "zh-CN" : locale;
  document.title = `${copy().brand} · ${copy().title}`;
  $$('[data-copy]').forEach((element) => {
    const key = element.dataset.copy;
    if (copy()[key]) element.textContent = copy()[key];
  });
  $$('[data-copy-placeholder]').forEach((element) => {
    element.placeholder = copy()[element.dataset.copyPlaceholder] || "";
  });
  $$('[data-copy-aria]').forEach((element) => {
    element.setAttribute("aria-label", copy()[element.dataset.copyAria] || "");
  });
  $$('[data-copy-title]').forEach((element) => {
    element.title = copy()[element.dataset.copyTitle] || "";
  });
  $$('[data-copy-content]').forEach((element) => {
    element.textContent = copy()[element.dataset.copyContent] || "";
  });
  renderLanguageOptions();
  renderSuggestions();
  renderAttachmentDraft();
  renderConversation();
  renderHistory();
  const activeSession = getActiveSession();
  if (activeSession?.latestTurn) {
    updateDetails(activeSession.latestTurn);
    if (activeSession.latestTurn.order) renderDemoOrder(activeSession.latestTurn.order);
  } else {
    resetDetails();
  }
  updateStatus(state.requestController ? "processing" : ($("#error-row").hidden ? "ready" : "failed"));
  if (document.body.dataset.service) {
    $("#service-status-label").textContent = document.body.dataset.service === "ready" ? copy().service_online : copy().service_offline;
  }
  if (state.pendingMessage) showError(state.pendingMessage.error, false);
}

function renderLanguageOptions() {
  const select = $("#customer-language");
  select.setAttribute("aria-label", copy().language_label);
  select.replaceChildren();
  Object.entries(LANGUAGE_NAMES).forEach(([code, names]) => {
    const option = document.createElement("option");
    option.value = code;
    option.textContent = `${names.zh} · ${code}`;
    select.append(option);
  });
  select.value = DEMO_PROMPTS[state.customerLanguage] ? state.customerLanguage : "cmn";
}

function showFatal(message) {
  const panel = $("#app-fatal");
  if (!panel) return;
  $("#app-fatal-message").textContent = message || "请刷新页面后重试。";
  panel.hidden = false;
}

function hideFatal() {
  $("#app-fatal")?.setAttribute("hidden", "");
}

function setCustomerLanguage(language) {
  if (!DEMO_PROMPTS[language]) return;
  state.customerLanguage = language;
  localStorage.setItem("nordline-support-customer-language-v1", language);
  if (state.pendingDemoIntent) {
    $("#message-input").value = "";
    updateCharacterCount();
    state.pendingInputKind = "text";
    state.pendingDetectedLanguage = null;
    state.pendingLanguageConfidence = null;
  }
  state.pendingDemoIntent = null;
  clearSpeechInputState();
  renderSuggestions();
}

function renderSuggestions() {
  const container = $("#suggestion-list");
  container.replaceChildren();
  (DEMO_PROMPTS[state.customerLanguage] || DEMO_PROMPTS.cmn).forEach((prompt) => {
    const button = document.createElement("button");
    button.className = "suggestion-button";
    button.type = "button";
    button.textContent = prompt.text;
    button.addEventListener("click", () => {
      state.pendingDemoIntent = prompt.intent;
      state.pendingInputKind = "text";
      state.pendingDetectedLanguage = null;
      state.pendingLanguageConfidence = null;
      clearSpeechInputState();
      $("#message-input").value = prompt.text;
      updateCharacterCount();
      $("#message-input").focus();
    });
    container.append(button);
  });
}

function formatTime(isoDate) {
  const date = new Date(isoDate);
  if (Number.isNaN(date.getTime())) return "";
  return date.toLocaleTimeString(state.locale === "zh" ? "zh-CN" : state.locale, { hour: "2-digit", minute: "2-digit" });
}

function sessionTitle(session) {
  if (!session.messages.length) return copy().new_chat;
  const firstUserMessage = session.messages.find((message) => message.role === "user");
  return firstUserMessage?.text?.slice(0, 30) || copy().new_chat;
}

function renderHistory() {
  const otherSessions = state.sessions.filter((session) => session.id !== state.activeSessionId && session.messages.length);
  $("#history-count").textContent = String(otherSessions.length);
  $("#history-empty").hidden = otherSessions.length > 0;
  $("#compact-history-count").textContent = String(otherSessions.length);
  $("#compact-history-empty").hidden = otherSessions.length > 0;
  [$("#history-list"), $("#compact-history-list")].forEach((list) => {
    list.replaceChildren();
    otherSessions.slice(0, 6).forEach((session) => {
      const button = document.createElement("button");
      button.className = "history-item";
      button.type = "button";
      button.innerHTML = `
      <svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M3 4.5h12v8H8l-3 2v-2H3z" stroke="currentColor" stroke-width="1.15" stroke-linejoin="round"/></svg>
      <span class="history-item-copy"><strong>${escapeHTML(sessionTitle(session))}</strong><span>${escapeHTML(formatTime(session.updatedAt))}</span></span>`;
      button.addEventListener("click", () => {
        state.activeSessionId = session.id;
        state.pendingDemoIntent = null;
        state.pendingInputKind = "text";
        clearSpeechInputState();
        hideError();
        persistSessions();
        renderConversation();
        $("#history-dialog").close();
        if (session.latestTurn?.order) {
          updateDetails(session.latestTurn);
          renderDemoOrder(session.latestTurn.order);
        } else {
          resetDetails();
          loadDemoOrder("shipping");
        }
      });
      list.append(button);
    });
  });
}

function renderConversation() {
  const session = getActiveSession();
  if (!session) return;
  const messages = $("#message-list");
  messages.replaceChildren();
  const hasMessages = session.messages.length > 0;
  $("#welcome-block").hidden = hasMessages;
  const assignees = { lina: "Lina Chen · 欧洲客服", jonas: "Jonas Weber · 售后客服" };
  $("#session-assignee").textContent = assignees[session.assignee] || copy().unassigned_demo;
  $("#assign-session").setAttribute("aria-label", session.assignee ? `更改负责人，当前${assignees[session.assignee]}` : "分配负责人");

  session.messages.forEach((message) => {
    const row = document.createElement("article");
    row.className = `message-row ${message.role}`;
    row.dataset.messageId = message.id;
    const isUser = message.role === "user";
    const label = isUser ? copy().you : copy().assistant;
    const avatar = isUser ? "NL" : "N";
    const displayText = !isUser && message.responses
      ? (message.responses[state.locale] || message.responses.zh)
      : message.text;
    const attachment = isUser && message.inputKind === "audio"
      ? `<span class="message-attachment"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 6v4m3-6v8m3-6v4m3-7v10" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/></svg>${escapeHTML(copy().transcribed)}</span>${message.attachment?.isAudio ? `<span class="message-attachment">${escapeHTML(message.attachment.name)} · ${escapeHTML(formatFileSize(message.attachment.size))}</span>` : ""}`
      : isUser && message.attachment
        ? `<span class="message-attachment">${escapeHTML(copy().attachment_label)} · ${escapeHTML(message.attachment.name)} · ${escapeHTML(formatFileSize(message.attachment.size))}（${escapeHTML(message.attachment.isAudio ? copy().audio_attachment_note : copy().demo_attachment_note)}）</span>`
        : "";
    const copyButton = !isUser
      ? `<div class="message-tools"><button class="copy-button" type="button" data-copy-message="${escapeHTML(message.id)}">${escapeHTML(copy().copy)}</button></div>`
      : "";

    row.innerHTML = `
      <div class="message-avatar" aria-hidden="true">${avatar}</div>
      <div class="message-body">
        <div class="message-meta"><strong>${escapeHTML(label)}</strong><span>${escapeHTML(formatTime(message.createdAt))}</span>${message.intent ? `<span>· ${escapeHTML(copy().category[message.intent] || message.intent)}</span>` : ""}</div>
        <div class="message-bubble">${escapeHTML(displayText)}</div>
        ${attachment}
        ${copyButton}
      </div>`;
    messages.append(row);
  });

  messages.querySelectorAll("[data-copy-message]").forEach((button) => {
    button.addEventListener("click", () => copyReply(button.dataset.copyMessage));
  });
  $("#conversation-scroll").scrollTop = $("#conversation-scroll").scrollHeight;
  renderHistory();
}

function addMessage(message) {
  const session = getActiveSession();
  if (!session) return;
  const storedMessage = { ...message, id: message.id || crypto.randomUUID(), createdAt: message.createdAt || new Date().toISOString() };
  session.messages.push(storedMessage);
  session.updatedAt = new Date().toISOString();
  if (session.messages.filter((item) => item.role === "user").length === 1) {
    session.title = message.text.slice(0, 32) || copy().new_chat;
  }
  persistSessions();
  renderConversation();
  if (session.latestTurn) updateDetails(session.latestTurn);
  return storedMessage;
}

async function streamAssistantMessage(message) {
  const bubble = $(`[data-message-id="${CSS.escape(message.id)}"] .message-bubble`);
  if (!bubble) return;
  const response = message.responses?.[state.locale] || message.text;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reducedMotion || response.length < 55) return;

  bubble.textContent = "";
  const chunkSize = response.length > 240 ? 7 : 5;
  for (let index = 0; index < response.length; index += chunkSize) {
    if (!bubble.isConnected || !state.requestController || state.requestController.signal.aborted) return;
    bubble.textContent = response.slice(0, index + chunkSize);
    $("#conversation-scroll").scrollTop = $("#conversation-scroll").scrollHeight;
    await new Promise((resolve) => setTimeout(resolve, 16));
  }
  bubble.textContent = response;
}

function updateStatus(kind) {
  const detail = $("#detail-state");
  const statusMap = {
    ready: [copy().status_ready, "ready"],
    processing: [copy().status_processing, "processing"],
    failed: [copy().status_failed, "failed"],
  };
  const [label, className] = statusMap[kind] || statusMap.ready;
  detail.textContent = label;
  detail.className = `detail-state ${className}`;
}

function updatePendingMessage(stage = "matching", inputKind = state.pendingInputKind) {
  const pendingMessage = $("#pending-message");
  if (!pendingMessage) return;
  if (stage === "reply") {
    pendingMessage.textContent = copy().busy_reply;
  } else if (inputKind === "audio") {
    pendingMessage.textContent = copy().speech_transcribing;
  } else {
    pendingMessage.textContent = copy().busy;
  }
}

function resetDetails() {
  $("#detected-language").textContent = "—";
  $("#detected-intent").textContent = "—";
  $("#reply-source").textContent = "—";
  $("#details-hint").textContent = copy().right_hint;
  updateStatus("ready");
}

function renderDemoOrder(order) {
  state.demoOrder = order;
  if (!order) return;
  $("#order-section-title").textContent = order.title;
  $(".sample-order-mark").textContent = copy().demo_data;
  $("#order-item").textContent = order.item;
  $("#order-variant").textContent = order.variant;
  $("#order-customer").textContent = order.customer;
  $("#order-number").textContent = order.number;
  $("#order-reference-label").textContent = order.reference_label || "订单号";
  $("#order-amount").textContent = order.amount;
  $("#order-tax-note").textContent = order.tax_note;
  $("#order-destination").textContent = order.destination;
  $("#order-carrier").textContent = order.carrier;
  $("#order-tracking").textContent = order.tracking;
  $("#order-payment").textContent = order.payment;
  $("#customer-card").hidden = order.has_order === false || !order.customer;
  $("#customer-name").textContent = order.customer || "";
  $("#customer-avatar").textContent = order.customer
    .split(/\s+/).filter(Boolean).map((part) => part[0]).join("").slice(0, 2).toUpperCase();
  $("#customer-destination").textContent = order.destination ? `订单收件地 · ${order.destination}` : "";
  $("#shipment-status").textContent = order.delivery_status;
  $("#delivery-estimate").textContent = order.eta;
  $("#shipment-title").textContent = order.shipment_title || copy().shipment_title;
  $("#order-fields").hidden = order.has_order === false;
  $(".shipping-progress").hidden = order.has_timeline === false;
  $(".order-card").hidden = false;
  $("#order-status").hidden = true;
  $("#product-icon").innerHTML = PRODUCT_ICONS[order.product_type] || PRODUCT_ICONS.jacket;

  const timeline = $("#shipping-timeline");
  timeline.replaceChildren();
  order.events.forEach((event) => {
    const item = document.createElement("li");
    item.className = `shipment-event ${event.state}`;
    item.innerHTML = `<span class="shipment-node" aria-hidden="true"></span><span class="shipment-copy"><strong>${escapeHTML(event.title)}</strong><span>${escapeHTML(event.detail)}</span></span>`;
    timeline.append(item);
  });
}

async function loadDemoOrder(intent = "shipping") {
  state.lastOrderIntent = intent;
  const requestId = ++state.orderRequestId;
  $(".order-card").hidden = true;
  $("#customer-card").hidden = true;
  $("#order-status").hidden = false;
  $("#order-status-label").textContent = copy().order_loading;
  $("#order-retry").hidden = true;
  try {
    const { response, payload } = await requestJson(`/api/order?locale=${encodeURIComponent(state.locale)}&intent=${encodeURIComponent(intent)}`, { cache: "no-store" });
    if (!response.ok) throw new Error(payload.error || copy().order_error);
    if (requestId !== state.orderRequestId) return;
    renderDemoOrder(payload.order);
  } catch {
    if (requestId !== state.orderRequestId) return;
    document.body.dataset.service = "offline";
    $("#service-status-label").textContent = copy().service_offline;
    $("#order-item").textContent = copy().order_error;
    $("#customer-card").hidden = true;
    $(".order-card").hidden = true;
    $("#order-status").hidden = false;
    $("#order-status-label").textContent = copy().order_error;
    $("#order-retry").hidden = false;
  }
}

function formatFileSize(size) {
  return size < 1024 ? `${size} B` : `${(size / 1024).toFixed(0)} KB`;
}

function renderAttachmentDraft() {
  const draft = $("#attachment-draft");
  draft.hidden = !state.attachment;
  const note = state.attachment?.isAudio
    ? state.attachment.transcribed ? copy().audio_attachment_note : ""
    : copy().demo_attachment_note;
  $("#attachment-name").textContent = state.attachment
    ? `${state.attachment.name} · ${formatFileSize(state.attachment.size)}${note ? `（${note}）` : ""}`
    : "";
}

function openDialog(dialog) {
  if (dialog && !dialog.open) dialog.showModal();
}

function setAssignment(value) {
  const session = getActiveSession();
  if (!session) return;
  session.assignee = value;
  session.updatedAt = new Date().toISOString();
  persistSessions();
  renderConversation();
  showToast(value ? `${copy().assigned_to} ${$("#assignee").selectedOptions[0].textContent}` : copy().assignment_cleared);
}

function isAudioAttachment(file) {
  return file.type.startsWith("audio/") || /\.(aac|flac|m4a|mp3|ogg|opus|wav|webm)$/i.test(file.name);
}

function handleAttachment(file) {
  if (!file || state.requestController) return;
  const isAudio = isAudioAttachment(file);
  if (file.size > (isAudio ? 16 * 1024 * 1024 : 512 * 1024)) {
    if (isAudio) updateSpeechStatus(copy().speech_large, "error");
    else showToast(copy().attachment_too_large);
    return;
  }
  clearSpeechInputState();
  state.attachment = { name: file.name, size: file.size, type: file.type || "application/octet-stream", isAudio };
  renderAttachmentDraft();
  showToast(`${copy().attachment_added}: ${file.name}`);
  if (isAudio) transcribeRecording(file, state.attachment);
}

function updateDetails(turn) {
  $("#detected-language").textContent = LANGUAGE_NAMES[turn.detected_language]?.[state.locale] || copy().unknown_language;
  $("#detected-intent").textContent = copy().category[turn.intent] || turn.intent_label || "—";
  $("#reply-source").textContent = copy().source_value;
  $("#details-hint").textContent = turn.input_kind === "audio"
    ? `${copy().transcribed} · ${LANGUAGE_NAMES[turn.detected_language]?.[state.locale] || copy().unknown_language}${turn.confidence == null ? "" : ` · ${Math.round(turn.confidence * 100)}%`}`
    : copy().right_hint;
}

function updateCharacterCount() {
  const length = $("#message-input").value.length;
  $("#input-count").textContent = `${length} / 1200`;
}

function showToast(message) {
  const toast = $("#toast");
  toast.textContent = message;
  toast.classList.add("visible");
  clearTimeout(state.toastTimer);
  state.toastTimer = setTimeout(() => toast.classList.remove("visible"), 1600);
}

function clearSpeechInputState() {
  state.speechRequestId += 1;
  clearTimeout(state.speechTimer);
  state.speechTimer = null;
  if (state.mediaRecorder && state.mediaRecorder.state !== "inactive") {
    state.mediaRecorder.stop();
  }
  state.speechController?.abort();
  state.speechController = null;
  state.mediaRecorder = null;
  state.recordingChunks = [];
  state.microphoneStream?.getTracks().forEach((track) => track.stop());
  state.microphoneStream = null;
  state.speechState = "idle";
  const status = $("#speech-input-state");
  status.textContent = "";
  status.hidden = true;
  $("#speech-input").classList.remove("is-listening");
  $("#speech-input").disabled = false;
}

function updateSpeechStatus(message, kind = "") {
  const button = $("#speech-input");
  const status = $("#speech-input-state");
  button.classList.toggle("is-listening", kind === "recording" || kind === "transcribing");
  button.disabled = kind === "transcribing" || kind === "requesting";
  button.dataset.state = kind;
  button.title = kind === "recording" ? copy().speech_recording : copy().voice_demo;
  button.setAttribute("aria-label", button.title);
  status.hidden = false;
  status.dataset.state = kind;
  status.textContent = message;
}

function blobToBase64(blob) {
  return blob.arrayBuffer().then((buffer) => {
    const bytes = new Uint8Array(buffer);
    let binary = "";
    for (let offset = 0; offset < bytes.length; offset += 0x8000) {
      binary += String.fromCharCode(...bytes.subarray(offset, offset + 0x8000));
    }
    return btoa(binary);
  });
}

async function convertRecordingToWav(recording) {
  const AudioContextClass = window.AudioContext || window.webkitAudioContext;
  if (!AudioContextClass) throw new Error(copy().speech_unsupported);
  const audioContext = new AudioContextClass();
  try {
    let decoded;
    try {
      decoded = await audioContext.decodeAudioData(await recording.arrayBuffer());
    } catch {
      throw new Error(copy().speech_decode_failed);
    }
    if (decoded.duration > 25) throw new Error(copy().speech_too_long);
    const targetSampleRate = 16_000;
    const ratio = decoded.sampleRate / targetSampleRate;
    const sampleCount = Math.ceil(decoded.length / ratio);
    const wavBuffer = new ArrayBuffer(44 + sampleCount * 2);
    const view = new DataView(wavBuffer);
    const writeString = (offset, value) => [...value].forEach((character, index) => view.setUint8(offset + index, character.charCodeAt(0)));
    writeString(0, "RIFF");
    view.setUint32(4, 36 + sampleCount * 2, true);
    writeString(8, "WAVE");
    writeString(12, "fmt ");
    view.setUint32(16, 16, true);
    view.setUint16(20, 1, true);
    view.setUint16(22, 1, true);
    view.setUint32(24, targetSampleRate, true);
    view.setUint32(28, targetSampleRate * 2, true);
    view.setUint16(32, 2, true);
    view.setUint16(34, 16, true);
    writeString(36, "data");
    view.setUint32(40, sampleCount * 2, true);

    const channels = Array.from({ length: decoded.numberOfChannels }, (_, index) => decoded.getChannelData(index));
    for (let index = 0; index < sampleCount; index += 1) {
      const sourceIndex = index * ratio;
      const lowerIndex = Math.min(Math.floor(sourceIndex), decoded.length - 1);
      const upperIndex = Math.min(lowerIndex + 1, decoded.length - 1);
      const fraction = sourceIndex - lowerIndex;
      let sample = 0;
      channels.forEach((channel) => {
        sample += channel[lowerIndex] + (channel[upperIndex] - channel[lowerIndex]) * fraction;
      });
      sample = Math.max(-1, Math.min(1, sample / channels.length));
      view.setInt16(44 + index * 2, sample < 0 ? sample * 32768 : sample * 32767, true);
    }
    return new Blob([wavBuffer], { type: "audio/wav" });
  } finally {
    await audioContext.close();
  }
}

async function transcribeRecording(blob, attachment = null) {
  if (!blob.size) {
    updateSpeechStatus(copy().speech_empty, "error");
    return;
  }
  if (blob.size > 16 * 1024 * 1024) {
    updateSpeechStatus(copy().speech_large, "error");
    return;
  }

  state.speechState = "transcribing";
  const requestId = ++state.speechRequestId;
  const language = state.customerLanguage;
  updateSpeechStatus(
    state.speechModelLoaded ? copy().speech_transcribing : copy().speech_model_loading,
    "transcribing",
  );
  const controller = new AbortController();
  state.speechController = controller;
  try {
    const wavRecording = await convertRecordingToWav(blob);
    if (wavRecording.size > 16 * 1024 * 1024) throw new Error(copy().speech_large);
    const { response, payload } = await requestJson("/api/transcribe", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        audio_base64: await blobToBase64(wavRecording),
        mime_type: wavRecording.type,
        language,
      }),
      signal: controller.signal,
    }, 180000);
    if (requestId !== state.speechRequestId) return;
    if (!response.ok) throw new Error(payload.error || copy().speech_failed);
    if (typeof payload.transcript !== "string" || !payload.transcript.trim()) {
      throw new Error(copy().speech_failed);
    }
    state.speechModelLoaded = true;
    document.body.dataset.speechModelLoaded = "true";

    $("#message-input").value = payload.transcript;
    state.pendingDemoIntent = null;
    state.pendingInputKind = "audio";
    state.pendingDetectedLanguage = payload.detected_language;
    state.pendingLanguageConfidence = payload.confidence;
    if (attachment) {
      attachment.transcribed = true;
      renderAttachmentDraft();
    }
    updateCharacterCount();
    updateSpeechStatus(`${copy().speech_complete} · ${LANGUAGE_NAMES[payload.detected_language]?.zh || payload.language_name}`, "complete");
    $("#message-input").focus();
  } catch (error) {
    if (requestId === state.speechRequestId && error.name !== "AbortError") {
      updateSpeechStatus(userFacingError(error, copy().speech_failed), "error");
    }
  } finally {
    if (requestId === state.speechRequestId) {
      state.speechController = null;
      state.speechState = "idle";
      $("#speech-input").disabled = false;
      $("#speech-input").classList.remove("is-listening");
      $("#speech-input").dataset.state = "";
      $("#speech-input").title = copy().voice_demo;
      $("#speech-input").setAttribute("aria-label", copy().voice_demo);
    }
  }
}

async function startSpeechRecording() {
  if (state.requestController || state.speechState === "transcribing" || state.speechState === "requesting_permission") return;
  if (state.speechState === "recording") {
    state.mediaRecorder?.stop();
    return;
  }
  clearSpeechInputState();
  if (state.attachment?.isAudio) {
    state.attachment = null;
    renderAttachmentDraft();
  }
  if (!navigator.mediaDevices?.getUserMedia || typeof MediaRecorder === "undefined") {
    updateSpeechStatus(copy().speech_unsupported, "error");
    return;
  }

  const requestId = ++state.speechRequestId;
  state.speechState = "requesting_permission";
  updateSpeechStatus(copy().speech_requesting, "requesting");
  try {
    let permissionTimer;
    const permissionTimeout = new Promise((_, reject) => {
      permissionTimer = window.setTimeout(() => {
        const timeoutError = new Error(copy().speech_permission_timeout);
        timeoutError.name = "PermissionTimeoutError";
        reject(timeoutError);
      }, 15_000);
    });
    const stream = await Promise.race([
      navigator.mediaDevices.getUserMedia({ audio: true }),
      permissionTimeout,
    ]);
    window.clearTimeout(permissionTimer);
    if (requestId !== state.speechRequestId) {
      stream.getTracks().forEach((track) => track.stop());
      return;
    }
    state.microphoneStream = stream;
    const mimeType = ["audio/webm;codecs=opus", "audio/webm", "audio/ogg;codecs=opus", "audio/mp4"]
      .find((candidate) => MediaRecorder.isTypeSupported(candidate));
    const recorder = mimeType ? new MediaRecorder(stream, { mimeType }) : new MediaRecorder(stream);
    state.mediaRecorder = recorder;
    state.recordingChunks = [];
    state.speechState = "recording";
    recorder.addEventListener("dataavailable", (event) => {
      if (requestId === state.speechRequestId && event.data.size) state.recordingChunks.push(event.data);
    });
    recorder.addEventListener("stop", () => {
      if (requestId !== state.speechRequestId) return;
      clearTimeout(state.speechTimer);
      state.speechTimer = null;
      state.speechState = "idle";
      const recording = new Blob(state.recordingChunks, { type: recorder.mimeType || "audio/webm" });
      state.recordingChunks = [];
      state.mediaRecorder = null;
      state.microphoneStream?.getTracks().forEach((track) => track.stop());
      state.microphoneStream = null;
      transcribeRecording(recording);
    }, { once: true });
    recorder.addEventListener("error", () => {
      if (requestId !== state.speechRequestId) return;
      state.speechState = "idle";
      state.microphoneStream?.getTracks().forEach((track) => track.stop());
      state.microphoneStream = null;
      state.mediaRecorder = null;
      updateSpeechStatus(copy().speech_failed, "error");
    }, { once: true });
    recorder.start(250);
    updateSpeechStatus(copy().speech_recording, "recording");
    state.speechTimer = window.setTimeout(() => {
      if (state.mediaRecorder?.state === "recording") state.mediaRecorder.stop();
    }, 25_000);
  } catch (error) {
    if (requestId !== state.speechRequestId) return;
    clearSpeechInputState();
    const message = error.name === "NotAllowedError"
      ? copy().speech_permission_error
      : error.name === "PermissionTimeoutError"
        ? copy().speech_permission_timeout
        : error.message;
    updateSpeechStatus(message, "error");
  }
}

function showError(message, updateFailedState = true) {
  $("#error-message").textContent = message || copy().network_error;
  $("#error-row").hidden = false;
  if (updateFailedState) updateStatus("failed");
}

function hideError() {
  $("#error-row").hidden = true;
  $("#error-message").textContent = "";
}

async function submitMessage(retry = false) {
  if (state.requestController) return;
  if (state.speechState !== "idle") {
    showToast($("#speech-input-state").textContent || copy().status_processing);
    return;
  }
  const text = retry && state.pendingMessage ? state.pendingMessage.text : $("#message-input").value.trim();
  const inputKind = retry && state.pendingMessage ? state.pendingMessage.inputKind : state.pendingInputKind;
  const customerLanguage = retry && state.pendingMessage ? state.pendingMessage.customerLanguage : state.customerLanguage;
  const demoIntent = retry && state.pendingMessage ? state.pendingMessage.intent : state.pendingDemoIntent;
  const detectedLanguage = retry && state.pendingMessage ? state.pendingMessage.detectedLanguage : state.pendingDetectedLanguage;
  const languageConfidence = retry && state.pendingMessage ? state.pendingMessage.languageConfidence : state.pendingLanguageConfidence;
  const attachment = retry && state.pendingMessage ? state.pendingMessage.attachment : state.attachment;
  if (attachment?.isAudio && !attachment.transcribed) {
    showToast(copy().speech_failed);
    return;
  }
  if (!text) {
    showToast(copy().no_content);
    $("#message-input").focus();
    return;
  }

  hideError();
  const userMessage = { role: "user", text, inputKind: inputKind === "audio" ? "audio" : "text", attachment };
  if (!retry) addMessage(userMessage);
  $("#message-input").value = "";
  updateCharacterCount();
  state.pendingDemoIntent = null;
  state.pendingInputKind = "text";
  state.pendingDetectedLanguage = null;
  state.pendingLanguageConfidence = null;
  state.attachment = null;
  renderAttachmentDraft();
  clearSpeechInputState();
  $("#pending-row").hidden = false;
  updatePendingMessage("matching", inputKind);
  $("#conversation-scroll").setAttribute("aria-busy", "true");
  $("#send-button").disabled = true;
  updateStatus("processing");
  state.requestController = new AbortController();
  state.pendingMessage = {
    text,
    inputKind,
    customerLanguage,
    intent: demoIntent,
    detectedLanguage,
    languageConfidence,
    attachment,
  };

  try {
    const request = {
      locale: state.locale,
      customer_language: customerLanguage,
      input_kind: inputKind === "audio" ? "audio" : "text",
      recognized_language: detectedLanguage,
      language_confidence: languageConfidence,
      demo_intent: demoIntent,
      text,
      session_id: state.activeSessionId,
    };
    const { response, payload } = await requestJson("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(request),
      signal: state.requestController.signal,
    });
    if (!response.ok) throw new Error(payload.error || copy().network_error);

    const turn = payload.turn;
    const activeSession = getActiveSession();
    const lastUserMessage = activeSession?.messages.at(-1);
    if (lastUserMessage?.role === "user") lastUserMessage.intent = turn.intent;
    renderDemoOrder(turn.order);
    document.body.dataset.service = "ready";
    $("#service-status-label").textContent = copy().service_online;
    if (activeSession) activeSession.latestTurn = turn;
    persistSessions();

    updateDetails(turn);
    updatePendingMessage("reply", inputKind);
    const assistantMessage = addMessage({
      role: "assistant",
      text: turn.response,
      intent: turn.intent,
    });
    await streamAssistantMessage(assistantMessage);
    if (state.requestController.signal.aborted) {
      return;
    }
    state.pendingMessage = null;
    hideError();
  } catch (error) {
    if (error.name !== "AbortError") {
      document.body.dataset.service = "offline";
      $("#service-status-label").textContent = copy().service_offline;
      showError(userFacingError(error));
    }
  } finally {
    state.requestController = null;
    $("#pending-row").hidden = true;
    $("#conversation-scroll").setAttribute("aria-busy", "false");
    $("#send-button").disabled = false;
    updateStatus($("#error-row").hidden ? "ready" : "failed");
    $("#conversation-scroll").scrollTop = $("#conversation-scroll").scrollHeight;
  }
}

async function copyReply(messageId) {
  const session = getActiveSession();
  const message = session?.messages.find((item) => item.id === messageId);
  if (!message) return;
  const content = message.responses?.[state.locale] || message.text;
  try {
    await navigator.clipboard.writeText(content);
    showToast(copy().copied);
  } catch {
    showToast(content);
  }
}

function clearCurrentConversation() {
  if (state.requestController) state.requestController.abort();
  const session = getActiveSession();
  if (!session) return;
  session.messages = [];
  delete session.latestTurn;
  session.title = copy().new_chat;
  session.updatedAt = new Date().toISOString();
  state.pendingMessage = null;
  state.pendingDemoIntent = null;
  state.pendingInputKind = "text";
  state.pendingDetectedLanguage = null;
  state.pendingLanguageConfidence = null;
  state.attachment = null;
  renderAttachmentDraft();
  clearSpeechInputState();
  hideError();
  resetDetails();
  persistSessions();
  renderConversation();
  loadDemoOrder("shipping");
}

function clearHistory() {
  if (state.requestController) state.requestController.abort();
  state.sessions = [];
  state.activeSessionId = null;
  localStorage.removeItem(STORAGE_KEY);
  localStorage.removeItem(SESSION_KEY);
  state.pendingMessage = null;
  state.pendingDemoIntent = null;
  state.pendingInputKind = "text";
  state.pendingDetectedLanguage = null;
  state.pendingLanguageConfidence = null;
  state.attachment = null;
  renderAttachmentDraft();
  clearSpeechInputState();
  resetDetails();
  hideError();
  newSession(true);
}

async function loadServiceStatus() {
  $("#service-status-label").textContent = copy().service_connecting;
  try {
    const { response, payload: health } = await requestJson("/api/health", { cache: "no-store" }, 8000);
    if (!response.ok) throw new Error(health.error || "health request failed");
    document.body.dataset.service = health.status === "ready" ? "ready" : "offline";
    state.speechModelLoaded = health.speech_models_loaded === true;
    document.body.dataset.speechModelLoaded = String(state.speechModelLoaded);
    $("#service-status-label").textContent = health.status === "ready" ? copy().service_online : copy().service_offline;
  } catch {
    document.body.dataset.service = "offline";
    $("#service-status-label").textContent = copy().service_offline;
  }
}

$("#chat-form").addEventListener("submit", (event) => {
  event.preventDefault();
  submitMessage();
});

$("#message-input").addEventListener("input", () => {
  state.pendingDemoIntent = null;
  state.pendingInputKind = "text";
  state.pendingDetectedLanguage = null;
  state.pendingLanguageConfidence = null;
  clearSpeechInputState();
  updateCharacterCount();
});
$("#message-input").addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    submitMessage();
  }
});

$("#customer-language").addEventListener("change", (event) => setCustomerLanguage(event.target.value));
$("#speech-input").addEventListener("click", startSpeechRecording);
$("#new-chat").addEventListener("click", () => newSession(true));
$("#compact-new-chat").addEventListener("click", () => newSession(true));
$("#open-history").addEventListener("click", () => openDialog($("#history-dialog")));
$("#assign-session").addEventListener("click", () => {
  const session = getActiveSession();
  $("#assignee").value = session?.assignee || "";
  openDialog($("#assignment-dialog"));
});
$("#assignment-form").addEventListener("submit", (event) => {
  event.preventDefault();
  setAssignment($("#assignee").value);
  $("#assignment-dialog").close();
});
$("#cancel-assignment").addEventListener("click", () => $("#assignment-dialog").close());
$("#choose-attachment").addEventListener("click", () => $("#attachment-input").click());
$("#attachment-input").addEventListener("change", (event) => {
  handleAttachment(event.target.files?.[0]);
  event.target.value = "";
});
$("#remove-attachment").addEventListener("click", () => {
  if (state.attachment?.isAudio) clearSpeechInputState();
  state.attachment = null;
  renderAttachmentDraft();
});
$("#order-retry").addEventListener("click", () => loadDemoOrder(state.lastOrderIntent));
$("#clear-current").addEventListener("click", clearCurrentConversation);
$("#clear-history").addEventListener("click", clearHistory);
$("#retry-button").addEventListener("click", () => submitMessage(true));
$("#cancel-request").addEventListener("click", () => {
  state.requestController?.abort();
  showError(copy().cancelled);
});
$("#app-fatal-reload").addEventListener("click", () => window.location.reload());
window.addEventListener("error", (event) => {
  if (event.error?.name !== "AbortError") showFatal("页面脚本出现异常，请刷新页面后重试。");
});
window.addEventListener("unhandledrejection", (event) => {
  if (event.reason?.name !== "AbortError") showFatal(userFacingError(event.reason, "页面请求出现异常，请刷新页面后重试。"));
});
if (!DEMO_PROMPTS[state.customerLanguage]) state.customerLanguage = "cmn";
setLocale(state.locale);
loadSessions();
renderSuggestions();
renderConversation();
const activeTurn = getActiveSession()?.latestTurn;
if (activeTurn) {
  updateDetails(activeTurn);
  if (activeTurn.order) renderDemoOrder(activeTurn.order);
}
loadDemoOrder(activeTurn?.intent || "shipping");
updateCharacterCount();
loadServiceStatus();

