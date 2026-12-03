/*
 * Zenia enquiry shortcuts — shared by every page.
 *  - Floating WhatsApp button
 *  - "Ask on WhatsApp" link on each collection card
 *  - Sticky "other enquiries" bar that leads to the contact form
 *  - Quick enquiry form on the home page (sends to the same Google Sheet)
 *
 * To change the WhatsApp number, edit WHATSAPP_NUMBER below (country code, digits only).
 */
(function () {
  var WHATSAPP_NUMBER = "917718912170";
  var SHEET_URL =
    "https://script.google.com/macros/s/AKfycbzlwuEGiZjYYn1uz7R4KiOvHKP6RAoPIiz69l3cFl6Zb2t5ncwqrJhYPzAbNlGV8bj4/exec";

  var path = window.location.pathname;
  var isHindi = path.indexOf("-hi") !== -1;
  var isContact = path.indexOf("contact") !== -1;
  var contactPage = isHindi ? "contact-hi.html" : "contact.html";

  var T = isHindi
    ? {
        waGeneral: "नमस्ते Zenia, मुझे आपके नाइटवियर के बारे में जानना है।",
        waProduct: function (p) { return "नमस्ते Zenia, मुझे आपके " + p + " के बारे में जानना है।"; },
        waLabel: "WhatsApp पर बात करें",
        askWa: "WhatsApp पर पूछें",
        barText: "थोक ऑर्डर, स्टॉकिस्ट या अन्य पूछताछ?",
        barShort: "अन्य पूछताछ?",
        barCta: "संपर्क फ़ॉर्म भरें",
        barCtaShort: "संपर्क फ़ॉर्म",
        close: "बंद करें",
        qeLabel: "जल्दी पूछें",
        qeTitle: "कोई सवाल? <em>हमसे पूछें।</em>",
        qeSub: "अपना नाम और नंबर छोड़ें — हम आपको कॉल या WhatsApp करेंगे।",
        name: "आपका नाम",
        phone: "फ़ोन / WhatsApp नंबर",
        city: "शहर",
        type: "मैं हूँ…",
        types: ["ग्राहक", "स्टोर मालिक / रिटेलर", "अन्य"],
        send: "भेजें →",
        or: "या",
        waNow: "अभी WhatsApp करें",
        privacy: 'भेजकर आप हमारी <a href="privacy.html">गोपनीयता नीति</a> से सहमत होते हैं।',
        thanks: "धन्यवाद! हम जल्द ही आपसे संपर्क करेंगे।",
        fail: "कुछ गलत हो गया। कृपया WhatsApp पर संदेश भेजें।",
        sending: "भेज रहे हैं…",
      }
    : {
        waGeneral: "Hi Zenia, I'd like to know more about your nightwear.",
        waProduct: function (p) { return "Hi Zenia, I'd like to know more about your " + p + "."; },
        waLabel: "Chat with us on WhatsApp",
        askWa: "Ask on WhatsApp",
        barText: "Bulk orders, stocking Zenia or other enquiries?",
        barShort: "Bulk orders or other enquiries?",
        barCta: "Fill the contact form",
        barCtaShort: "Contact form",
        close: "Close",
        qeLabel: "Quick enquiry",
        qeTitle: "Have a question? <em>Just ask.</em>",
        qeSub: "Leave your name and number — we'll call or WhatsApp you back.",
        name: "Your name",
        phone: "Phone / WhatsApp number",
        city: "City",
        type: "I am a…",
        types: ["Customer", "Store owner / Retailer", "Other"],
        send: "Send →",
        or: "or",
        waNow: "WhatsApp us now",
        privacy: 'By sending, you agree to our <a href="privacy.html">Privacy Policy</a>.',
        thanks: "Thank you! We'll get in touch with you soon.",
        fail: "Something went wrong. Please message us on WhatsApp instead.",
        sending: "Sending…",
      };

  function waLink(text) {
    return "https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(text);
  }

  var WA_ICON =
    '<svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor"><path d="M16.04 3C9.4 3 4 8.36 4 14.97c0 2.11.56 4.17 1.62 5.99L4 29l8.26-1.6a12.1 12.1 0 0 0 3.78.6C22.68 28 28 22.64 28 16.03 28 9.42 22.68 3 16.04 3Zm0 22.6c-1.3 0-2.58-.23-3.78-.68l-.27-.1-4.9.95.98-4.73-.18-.29a9.6 9.6 0 0 1-1.5-5.15c0-5.36 4.38-9.72 9.66-9.72 5.3 0 9.6 4.83 9.6 10.15 0 5.31-4.31 9.57-9.61 9.57Zm5.29-7.2c-.29-.15-1.71-.84-1.98-.94-.27-.1-.46-.14-.65.15-.2.29-.75.94-.92 1.13-.17.2-.34.22-.63.07-.29-.15-1.22-.45-2.32-1.43-.86-.76-1.44-1.7-1.6-1.99-.17-.29-.02-.44.13-.59.13-.13.29-.34.44-.51.14-.17.19-.29.29-.49.1-.2.05-.37-.03-.51-.07-.15-.65-1.56-.89-2.14-.23-.56-.47-.48-.65-.49h-.55c-.2 0-.51.07-.78.37-.27.29-1.02 1-1.02 2.43 0 1.43 1.05 2.82 1.19 3.01.15.2 2.06 3.14 4.99 4.4.7.3 1.24.48 1.67.62.7.22 1.34.19 1.84.12.56-.08 1.71-.7 1.96-1.38.24-.68.24-1.26.17-1.38-.07-.12-.27-.2-.56-.34Z"/></svg>';

  function el(html) {
    var d = document.createElement("div");
    d.innerHTML = html.trim();
    return d.firstChild;
  }

  /* 1. Floating WhatsApp button */
  var fab = el(
    '<a class="zn-wa-fab" target="_blank" rel="noopener" href="' + waLink(T.waGeneral) +
      '" aria-label="' + T.waLabel + '">' + WA_ICON + "</a>"
  );
  document.body.appendChild(fab);

  /* 2. "Ask on WhatsApp" on each collection card */
  document.querySelectorAll(".product-card .product-body").forEach(function (body) {
    var nameEl = body.querySelector(".product-name");
    if (!nameEl) return;
    var name = nameEl.textContent.replace(/\s+/g, " ").trim();
    body.appendChild(
      el('<a class="zn-wa-ask" target="_blank" rel="noopener" aria-label="' + T.askWa + '" href="' + waLink(T.waProduct(name)) + '">' +
        WA_ICON + '<span class="zn-wa-long">' + T.askWa + '</span><span class="zn-wa-short" aria-hidden="true">WhatsApp</span></a>')
    );
  });

  /* 3. Sticky "other enquiries" bar */
  var dismissed = false;
  try { dismissed = sessionStorage.getItem("zn_bar_closed") === "1"; } catch (e) {}
  if (!dismissed) {
    var barHref = isContact ? "#contactForm" : contactPage + "#contactForm";
    var bar = el(
      '<div class="zn-bar" role="region" aria-label="' + T.barCta + '">' +
        '<p class="zn-bar-text"><span class="zn-long">' + T.barText + '</span><span class="zn-short">' + T.barShort + "</span></p>" +
        '<a class="zn-bar-cta" href="' + barHref + '"><span class="zn-long">' + T.barCta + '</span><span class="zn-short">' + T.barCtaShort + "</span> →</a>" +
        '<button class="zn-bar-close" type="button" aria-label="' + T.close + '">×</button>' +
      "</div>"
    );
    document.body.appendChild(bar);
    document.body.classList.add("zn-has-bar");
    bar.querySelector(".zn-bar-close").addEventListener("click", function () {
      bar.remove();
      document.body.classList.remove("zn-has-bar");
      try { sessionStorage.setItem("zn_bar_closed", "1"); } catch (e) {}
    });

    // On the contact page, hide the bar while the form itself is on screen
    var form = document.getElementById("contactForm");
    if (isContact && form && "IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        bar.classList.toggle("zn-bar-hidden", entries[0].isIntersecting);
      }, { threshold: 0.15 }).observe(form);
    }
  }

  /* 4. Quick enquiry form on the home page */
  var slot = document.getElementById("quick-enquiry");
  if (slot) {
    slot.innerHTML =
      '<section class="zn-qe" id="enquire"><div class="container"><div class="zn-qe-inner animate-in">' +
        '<div class="zn-qe-copy">' +
          '<p class="section-label">' + T.qeLabel + "</p>" +
          '<h2 class="section-headline serif">' + T.qeTitle + "</h2>" +
          '<p class="body-text">' + T.qeSub + "</p>" +
        "</div>" +
        '<form class="zn-qe-form" novalidate>' +
          '<input name="first_name" type="text" autocomplete="name" placeholder="' + T.name + '" aria-label="' + T.name + '" required>' +
          '<input name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="' + T.phone + '" aria-label="' + T.phone + '" pattern="[0-9+ -]{10,15}" required>' +
          '<input name="city" type="text" autocomplete="address-level2" placeholder="' + T.city + '" aria-label="' + T.city + '">' +
          '<select name="inquiry_type" aria-label="' + T.type + '" required>' +
            '<option value="" disabled selected>' + T.type + "</option>" +
            T.types.map(function (t) { return "<option>" + t + "</option>"; }).join("") +
          "</select>" +
          '<button type="submit" class="zn-qe-send">' + T.send + "</button>" +
          '<p class="zn-qe-or">' + T.or + ' <a target="_blank" rel="noopener" href="' + waLink(T.waGeneral) + '">' + T.waNow + "</a></p>" +
          '<p class="zn-privacy">' + T.privacy + "</p>" +
        "</form>" +
      "</div></div></section>";

    var qf = slot.querySelector("form");
    qf.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!qf.checkValidity()) { qf.reportValidity(); return; }
      var btn = qf.querySelector(".zn-qe-send");
      var data = Object.fromEntries(new FormData(qf).entries());
      data.last_name = "";
      data.email = "";
      data.message = "Quick enquiry from home page" + (isHindi ? " (Hindi)" : "");
      btn.disabled = true;
      btn.textContent = T.sending;
      fetch(SHEET_URL, { method: "POST", body: JSON.stringify(data) })
        .then(function () { notify(T.thanks); qf.reset(); track("quick_enquiry_submit"); })
        .catch(function () { notify(T.fail); })
        .then(function () { btn.disabled = false; btn.textContent = T.send; });
    });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries, ob) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add("visible", "in-view"); ob.unobserve(en.target); }
        });
      }, { threshold: 0.1 }).observe(slot.querySelector(".animate-in"));
    }
  }

  /* Count enquiry actions in Microsoft Clarity (Dashboard → Smart events / filters) */
  function track(name) { try { if (window.clarity) window.clarity("event", name); } catch (e) {} }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a");
    if (!a) return;
    if (a.classList.contains("zn-wa-fab")) track("whatsapp_floating_button");
    else if (a.classList.contains("zn-wa-ask")) track("whatsapp_product_button");
    else if (a.href && a.href.indexOf("wa.me") !== -1) track("whatsapp_other_link");
    else if (a.classList.contains("zn-bar-cta")) track("sticky_bar_contact_click");
    else if (a.href && a.href.indexOf("g.page") !== -1) track("google_review_click");
  });
  var cf = document.getElementById("contactForm");
  if (cf) cf.addEventListener("submit", function () { if (cf.checkValidity()) track("contact_form_submit"); });

  /* Keep the footer copyright year current */
  document.querySelectorAll(".zn-year").forEach(function (y) { y.textContent = new Date().getFullYear(); });

  function notify(msg) {
    var n = document.getElementById("notify");
    if (!n) { alert(msg); return; }
    n.textContent = msg;
    n.classList.add("show");
    setTimeout(function () { n.classList.remove("show"); }, 5000);
  }
})();
