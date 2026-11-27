"use strict";

const header = document.querySelector(".site-header");
const toggle = header.querySelector(".menu-toggle");
const menu = document.getElementById("site-nav");

function setMenu(open) {
  toggle.setAttribute("aria-expanded", String(open));
  toggle.setAttribute("aria-label", open ? "Stäng meny" : "Öppna meny");
  menu.toggleAttribute("data-open", open);
}

header.setAttribute("data-enhanced", "");
toggle.hidden = false;
toggle.addEventListener("click", () => setMenu(toggle.getAttribute("aria-expanded") !== "true"));
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menu.hasAttribute("data-open")) {
    setMenu(false);
    toggle.focus();
  }
});
document.addEventListener("click", (event) => {
  if (menu.hasAttribute("data-open") && !header.contains(event.target)) {
    setMenu(false);
  }
});
menu.addEventListener("click", (event) => {
  if (event.target.closest("a")) setMenu(false);
});
const compactNav = window.matchMedia(
  "(max-width: 980px), (max-width: 1100px) and (max-height: 520px) and (orientation: landscape)"
);
compactNav.addEventListener("change", () => setMenu(false));
window.matchMedia("(orientation: portrait)").addEventListener("change", () => setMenu(false));

const bookingDialog = document.querySelector("[data-booking-dialog]");
if (typeof bookingDialog?.showModal === "function") {
  const bookingContent = bookingDialog.querySelector("[data-booking-content]");
  const bookingTemplate = bookingDialog.querySelector("[data-booking-template]");
  const bookingStatus = bookingDialog.querySelector("[data-booking-status]");
  const bookingExternal = bookingDialog.querySelector("[data-booking-external]");
  let bookingTrigger;
  let bookingFrame;

  document.addEventListener("click", (event) => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const link = event.target.closest("a[data-open-booking]");
    if (!link || bookingDialog.open) return;

    event.preventDefault();
    bookingTrigger = link;
    bookingExternal.href = link.href;
    bookingStatus.hidden = false;
    bookingDialog.showModal();

    const frame = bookingTemplate.content.firstElementChild.cloneNode(true);
    frame.src = link.href;
    frame.addEventListener("load", () => {
      if (bookingFrame === frame) bookingStatus.hidden = true;
    }, { once: true });
    bookingFrame = frame;
    bookingContent.append(frame);
  });

  bookingDialog.addEventListener("click", (event) => {
    if (event.target === bookingDialog) bookingDialog.close();
  });

  bookingDialog.addEventListener("close", () => {
    bookingFrame?.remove();
    bookingFrame = undefined;
    bookingStatus.hidden = true;
    bookingTrigger?.focus({ preventScroll: true });
    bookingTrigger = undefined;
  });
}

const openingLink = document.querySelector("[data-opening-status]");
const schedule = openingLink?.dataset.openingStatus.split(",").map((range) => range.split("-"));
const weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
const stockholmTime = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Europe/Stockholm",
  weekday: "short",
  hour: "2-digit",
  minute: "2-digit",
  hourCycle: "h23"
});

function updateOpeningHours() {
  const parts = Object.fromEntries(stockholmTime.formatToParts(new Date()).map(({ type, value }) => [type, value]));
  const day = weekdays.indexOf(parts.weekday);
  if (day === -1) return;
  const now = Number(parts.hour) * 60 + Number(parts.minute);
  const [opens, closes] = schedule[day];
  const tomorrowOpens = schedule[(day + 1) % schedule.length][0];
  const minutes = (time) => {
    const [hour, minute] = time.split(".").map(Number);
    return hour * 60 + minute;
  };
  const isOpen = now >= minutes(opens) && now < minutes(closes);
  let message = "Stängt · öppnar i morgon " + tomorrowOpens;

  if (isOpen) message = "Öppet nu · stänger " + closes;
  else if (now < minutes(opens)) message = "Stängt · öppnar " + opens;

  openingLink.classList.toggle("is-open", isOpen);
  openingLink.querySelector("[data-opening-text]").textContent = message;
  document.querySelectorAll("[data-day]").forEach((row) => {
    row.toggleAttribute("data-today", Number(row.dataset.day) === day);
  });
}

if (openingLink) {
  updateOpeningHours();
  window.setInterval(updateOpeningHours, 30_000);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) updateOpeningHours();
  });
}

const scene = document.querySelector("[data-roll-scene]");
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

const strikeyPlay = document.querySelector("[data-strikey-play]");
if (strikeyPlay) {
  const strikey = strikeyPlay.closest(".strikey");
  const status = strikey.querySelector("[data-strikey-status]");
  let reset;

  strikeyPlay.hidden = false;
  strikeyPlay.addEventListener("click", () => {
    if (reset) return;

    strikey.setAttribute("data-dancing", "");
    status.textContent = "Strike!";
    reset = window.setTimeout(() => {
      strikey.removeAttribute("data-dancing");
      status.textContent = "";
      reset = undefined;
    }, 1200);
  });
}

if (scene) {
  const ball = scene.querySelector(".roll-ball");
  let frame = 0;
  let sceneVisible = true;

  function paintBall() {
    frame = 0;
    const { top, width, height } = scene.getBoundingClientRect();
    const progress = Math.min(1, Math.max(0, (window.innerHeight * 0.94 - top) / (window.innerHeight * 0.74)));
    const travel = Math.max(0, (width - ball.offsetWidth) * 0.79);
    const x = (0.5 - progress) * travel;
    const y = (progress - 0.5) * height * 0.21;
    const rotation = -progress * travel * 360 / (Math.PI * Math.max(1, ball.offsetWidth));
    ball.style.transform = "translate3d(" + x + "px, " + y + "px, 0) translate(-50%, -50%) rotate(" + rotation + "deg)";
  }

  function requestBallPaint() {
    if (sceneVisible && !reducedMotion.matches && !frame) {
      frame = window.requestAnimationFrame(paintBall);
    }
  }

  if ("IntersectionObserver" in window) {
    new IntersectionObserver(([entry]) => {
      sceneVisible = entry.isIntersecting;
      requestBallPaint();
    }).observe(scene);
  }
  window.addEventListener("scroll", requestBallPaint, { passive: true });
  window.addEventListener("resize", requestBallPaint);
  reducedMotion.addEventListener("change", () => {
    if (reducedMotion.matches) {
      window.cancelAnimationFrame(frame);
      frame = 0;
      ball.style.removeProperty("transform");
    } else {
      requestBallPaint();
    }
  });
  requestBallPaint();
}

const contact = document.querySelector("[data-contact-form]");
if (contact) {
  contact.hidden = false;
  contact.addEventListener("submit", (event) => {
    event.preventDefault();
    const values = new FormData(contact);
    const message = values.get("message").trim() + "\r\n\r\n" +
      "Från: " + values.get("name").trim() + " (" + values.get("email").trim() + ")";
    const subject = values.get("subject").trim();
    window.location.href = contact.getAttribute("action") +
      "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(message);
  });
}
